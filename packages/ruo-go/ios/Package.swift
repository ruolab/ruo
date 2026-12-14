// swift-tools-version: 6.0

import PackageDescription

let package = Package(
    name: "RuoGo",
    platforms: [
        .iOS(.v17),
        .macOS(.v14),
    ],
    products: [
        // An xtool project should contain exactly one library product,
        // representing the main app.
        .library(
            name: "RuoGo",
            targets: ["RuoGo"]
        ),
    ],
    targets: [
        // CPython for iOS, fetched by scripts/fetch-python.sh (not committed).
        .binaryTarget(
            name: "Python",
            path: "vendor/Python.xcframework"
        ),
        .target(
            name: "RuoGo",
            dependencies: ["Python"]
        ),
    ]
)
