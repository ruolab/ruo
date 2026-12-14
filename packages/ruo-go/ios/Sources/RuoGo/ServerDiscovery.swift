import Darwin
import Foundation

/// A Ruo dev server answering on the local network.
struct DiscoveredServer: Identifiable, Equatable, Sendable {
    let host: String
    let port: Int
    let name: String

    var id: String { "\(host):\(port)" }
    var address: String { "ruo://\(host):\(port)" }
}

/// Finds Ruo servers on the local network: a UDP broadcast, answered by
/// each `ruo start` server with its name and HTTP port.
enum RuoDiscovery {
    /// Must match `DISCOVERY_PORT` in `ruo_web.discovery`.
    static let port: UInt16 = 42800
    static let query = "ruo?"

    private struct Answer: Decodable {
        let name: String
        let port: Int
    }

    /// Broadcasts a query and collects the answers that arrive within
    /// *timeout* seconds.
    static func servers(timeout: TimeInterval = 1.5) -> [DiscoveredServer] {
        let fd = socket(AF_INET, SOCK_DGRAM, 0)
        guard fd >= 0 else { return [] }
        defer { close(fd) }

        var yes: Int32 = 1
        setsockopt(fd, SOL_SOCKET, SO_BROADCAST, &yes, socklen_t(MemoryLayout<Int32>.size))
        // The receive timeout bounds each wait; the deadline bounds the loop.
        var wait = timeval(tv_sec: 0, tv_usec: 250_000)
        setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &wait, socklen_t(MemoryLayout<timeval>.size))

        var target = sockaddr_in()
        target.sin_len = UInt8(MemoryLayout<sockaddr_in>.size)
        target.sin_family = sa_family_t(AF_INET)
        target.sin_port = port.bigEndian
        // 255.255.255.255 is all ones in network order.
        target.sin_addr.s_addr = UInt32.max

        let sent = query.withCString { text in
            withUnsafePointer(to: target) { pointer in
                pointer.withMemoryRebound(to: sockaddr.self, capacity: 1) { sockaddrPointer in
                    sendto(
                        fd, text, strlen(text), 0,
                        sockaddrPointer, socklen_t(MemoryLayout<sockaddr_in>.size)
                    )
                }
            }
        }
        guard sent > 0 else { return [] }

        var servers: [DiscoveredServer] = []
        var seen = Set<String>()
        let deadline = Date().addingTimeInterval(timeout)
        var buffer = [UInt8](repeating: 0, count: 1024)

        while Date() < deadline {
            var from = sockaddr_in()
            var fromLength = socklen_t(MemoryLayout<sockaddr_in>.size)
            let count = withUnsafeMutablePointer(to: &from) { pointer in
                pointer.withMemoryRebound(to: sockaddr.self, capacity: 1) { sockaddrPointer in
                    recvfrom(fd, &buffer, buffer.count, 0, sockaddrPointer, &fromLength)
                }
            }
            guard count > 0 else { continue }
            guard let answer = try? JSONDecoder().decode(Answer.self, from: Data(buffer[0..<Int(count)]))
            else { continue }

            var networkAddress = from.sin_addr
            var nameBuffer = [CChar](repeating: 0, count: Int(INET_ADDRSTRLEN))
            guard inet_ntop(AF_INET, &networkAddress, &nameBuffer, socklen_t(INET_ADDRSTRLEN)) != nil
            else { continue }
            let host = nameBuffer.withUnsafeBufferPointer { pointer in
                String(cString: pointer.baseAddress!)
            }
            guard seen.insert("\(host):\(answer.port)").inserted else { continue }
            servers.append(DiscoveredServer(host: host, port: answer.port, name: answer.name))
        }
        return servers
    }
}

/// The discovery state of the home screen.
@MainActor
final class ServerDiscovery: ObservableObject {
    @Published private(set) var servers: [DiscoveredServer] = []
    @Published private(set) var searching = false

    func search() async {
        guard !searching else { return }
        searching = true
        servers = await Task.detached(priority: .userInitiated) {
            RuoDiscovery.servers()
        }.value
        searching = false
    }
}
