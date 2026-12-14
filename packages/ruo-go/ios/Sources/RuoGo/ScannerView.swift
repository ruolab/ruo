import AVFoundation
import SwiftUI
import UIKit

/// The camera sheet that scans a Ruo QR code.
///
/// A code that parses as a Ruo address is handed to `open`; anything else
/// keeps the camera running and buzzes.
struct ScannerSheet: View {
    let open: (String) -> Void

    @Environment(\.dismiss) private var dismiss
    @State private var status = AVCaptureDevice.authorizationStatus(for: .video)
    @State private var torch = false
    @State private var lastCode: String?

    /// The simulator has no camera: say so instead of showing black.
    private let cameraAvailable = AVCaptureDevice.default(for: .video) != nil

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()

            if status == .authorized, cameraAvailable {
                camera
            } else {
                fallback
            }
        }
        .overlay(alignment: .top) { topBar }
        .preferredColorScheme(.dark)
        .task { await requestAccess() }
    }

    private var camera: some View {
        ZStack {
            QRScanner(torch: $torch, onCode: handle)
                .ignoresSafeArea()

            GeometryReader { proxy in
                let side = min(proxy.size.width, proxy.size.height) * 0.62
                let hole = CGRect(
                    x: (proxy.size.width - side) / 2,
                    y: (proxy.size.height - side) / 2,
                    width: side,
                    height: side
                )
                ZStack {
                    Path { path in
                        path.addRect(CGRect(origin: .zero, size: proxy.size))
                        path.addRoundedRect(
                            in: hole,
                            cornerSize: CGSize(width: 28, height: 28)
                        )
                    }
                    .fill(Color.black.opacity(0.5), style: FillStyle(eoFill: true))

                    RoundedRectangle(cornerRadius: 28, style: .continuous)
                        .strokeBorder(.white.opacity(0.85), lineWidth: 2)
                        .frame(width: side, height: side)
                        .position(x: hole.midX, y: hole.midY)
                }
                .ignoresSafeArea()
            }
            .allowsHitTesting(false)

            VStack(spacing: 8) {
                Spacer()
                RuoMark(size: 28)
                Text("Scan a Ruo QR code")
                    .font(.headline)
                Text("Open ruo start on your computer and point the camera at its QR code.")
                    .font(.footnote)
                    .foregroundStyle(.white.opacity(0.7))
                    .multilineTextAlignment(.center)
            }
            .foregroundStyle(.white)
            .padding(.horizontal, 40)
            .padding(.bottom, 36)
            .allowsHitTesting(false)
        }
    }

    @ViewBuilder
    private var fallback: some View {
        if status == .notDetermined {
            ProgressView()
                .tint(.white)
        } else if !cameraAvailable {
            ContentUnavailableView {
                Label("No Camera", systemImage: "camera.fill")
            } description: {
                Text("This device has no camera. Enter the ruo:// address on the home screen instead.")
            }
        } else {
            ContentUnavailableView {
                Label("Camera Access Needed", systemImage: "camera.fill")
            } description: {
                Text("Ruo Go scans the QR code printed by ruo start. Allow camera access in Settings, or enter the address on the home screen.")
            } actions: {
                Button("Open Settings") {
                    if let url = URL(string: UIApplication.openSettingsURLString) {
                        UIApplication.shared.open(url)
                    }
                }
                .buttonStyle(.borderedProminent)
                .tint(RuoTheme.brand)
            }
        }
    }

    private var topBar: some View {
        HStack {
            Button {
                dismiss()
            } label: {
                Image(systemName: "xmark")
                    .font(.subheadline.weight(.bold))
                    .frame(width: 34, height: 34)
                    .background(.ultraThinMaterial, in: Circle())
            }
            .accessibilityLabel("Close")

            Spacer()

            if status == .authorized, cameraAvailable {
                Button {
                    torch.toggle()
                } label: {
                    Image(systemName: torch ? "flashlight.on.fill" : "flashlight.off.fill")
                        .font(.subheadline.weight(.semibold))
                        .frame(width: 34, height: 34)
                        .background(.ultraThinMaterial, in: Circle())
                }
                .accessibilityLabel(torch ? "Turn off the flashlight" : "Turn on the flashlight")
            }
        }
        .foregroundStyle(.white)
        .padding(.horizontal, 16)
        .padding(.top, 6)
    }

    private func requestAccess() async {
        guard status == .notDetermined else { return }
        let granted = await AVCaptureDevice.requestAccess(for: .video)
        status = granted ? .authorized : .denied
    }

    private func handle(_ code: String) {
        guard code != lastCode else { return }
        lastCode = code
        guard ruoWebURL(from: code) != nil else {
            // Not a Ruo address: buzz, and accept the same code again later.
            Haptics.error()
            Task {
                try? await Task.sleep(for: .seconds(2))
                if lastCode == code { lastCode = nil }
            }
            return
        }
        Haptics.success()
        open(code)
        dismiss()
    }
}

/// The camera preview and QR detection behind `ScannerSheet`.
struct QRScanner: UIViewControllerRepresentable {
    @Binding var torch: Bool
    let onCode: (String) -> Void

    func makeUIViewController(context: Context) -> ScannerViewController {
        let controller = ScannerViewController()
        controller.onCode = onCode
        return controller
    }

    func updateUIViewController(_ controller: ScannerViewController, context: Context) {
        controller.onCode = onCode
        controller.setTorch(torch)
    }
}

final class ScannerViewController: UIViewController, AVCaptureMetadataOutputObjectsDelegate {
    var onCode: ((String) -> Void)?

    private let session = AVCaptureSession()
    private var preview: AVCaptureVideoPreviewLayer?
    private var device: AVCaptureDevice?

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .black
        configure()
    }

    override func viewDidLayoutSubviews() {
        super.viewDidLayoutSubviews()
        preview?.frame = view.bounds
    }

    override func viewWillDisappear(_ animated: Bool) {
        super.viewWillDisappear(animated)
        nonisolated(unsafe) let session = session
        DispatchQueue.global(qos: .userInitiated).async {
            session.stopRunning()
        }
    }

    func setTorch(_ on: Bool) {
        guard let device, device.hasTorch else { return }
        let mode: AVCaptureDevice.TorchMode = on ? .on : .off
        guard device.torchMode != mode else { return }
        do {
            try device.lockForConfiguration()
            device.torchMode = mode
            device.unlockForConfiguration()
        } catch {}
    }

    private func configure() {
        guard let device = AVCaptureDevice.default(for: .video),
            let input = try? AVCaptureDeviceInput(device: device),
            session.canAddInput(input)
        else { return }
        self.device = device
        session.addInput(input)

        let output = AVCaptureMetadataOutput()
        guard session.canAddOutput(output) else { return }
        session.addOutput(output)
        output.setMetadataObjectsDelegate(self, queue: .main)
        if output.availableMetadataObjectTypes.contains(.qr) {
            output.metadataObjectTypes = [.qr]
        }

        let preview = AVCaptureVideoPreviewLayer(session: session)
        preview.videoGravity = .resizeAspectFill
        preview.frame = view.bounds
        view.layer.addSublayer(preview)
        self.preview = preview

        nonisolated(unsafe) let session = session
        DispatchQueue.global(qos: .userInitiated).async {
            session.startRunning()
        }
    }

    nonisolated func metadataOutput(
        _ output: AVCaptureMetadataOutput,
        didOutput metadataObjects: [AVMetadataObject],
        from connection: AVCaptureConnection
    ) {
        guard let object = metadataObjects.first as? AVMetadataMachineReadableCodeObject,
            let code = object.stringValue
        else { return }
        MainActor.assumeIsolated {
            onCode?(code)
        }
    }
}
