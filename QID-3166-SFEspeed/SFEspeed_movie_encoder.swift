import Foundation
import ImageIO

func fail(_ message: String) -> Never {
    fputs("SFEspeed animation encoder: \(message)\n", stderr)
    exit(1)
}

let args = CommandLine.arguments
guard args.count == 4 else {
    fail("usage: swift SFEspeed_movie_encoder.swift FRAME_DIR OUTPUT.gif FPS")
}

let frameDirectory = URL(fileURLWithPath: args[1], isDirectory: true)
let outputURL = URL(fileURLWithPath: args[2])
guard let fps = Double(args[3]), fps > 0 else { fail("invalid frame rate") }
let frames = try FileManager.default.contentsOfDirectory(
    at: frameDirectory,
    includingPropertiesForKeys: nil
).filter { $0.pathExtension.lowercased() == "png" }
 .sorted { $0.lastPathComponent < $1.lastPathComponent }
guard !frames.isEmpty else { fail("no PNG frames found") }

if FileManager.default.fileExists(atPath: outputURL.path) {
    try FileManager.default.removeItem(at: outputURL)
}
guard let destination = CGImageDestinationCreateWithURL(
    outputURL as CFURL,
    "com.compuserve.gif" as CFString,
    frames.count,
    nil
) else {
    fail("cannot create GIF destination")
}

let loopProperties: [CFString: Any] = [
    kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFLoopCount: 0]
]
CGImageDestinationSetProperties(destination, loopProperties as CFDictionary)
let delay = 1.0 / fps

for frameURL in frames {
    guard let source = CGImageSourceCreateWithURL(frameURL as CFURL, nil),
          let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else {
        fail("cannot read \(frameURL.lastPathComponent)")
    }
    let frameProperties: [CFString: Any] = [
        kCGImagePropertyGIFDictionary: [
            kCGImagePropertyGIFDelayTime: delay,
            kCGImagePropertyGIFUnclampedDelayTime: delay
        ]
    ]
    CGImageDestinationAddImage(destination, image, frameProperties as CFDictionary)
}

guard CGImageDestinationFinalize(destination) else { fail("GIF encoding failed") }
print("Wrote looping transparent GIF with \(frames.count) frames at \(fps) fps")
