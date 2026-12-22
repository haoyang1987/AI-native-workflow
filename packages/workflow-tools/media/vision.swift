import Foundation
import AVFoundation
import AppKit
import Vision

struct Reading: Codable {
    let seconds: Double
    let path: String
    let texts: [String]
    let confidences: [Float]
}
do {
    let args = CommandLine.arguments
    guard args.count >= 4 else { throw NSError(domain: "usage: vision video output-dir time[:ocr] ...", code: 1) }
    let generator = AVAssetImageGenerator(asset: AVURLAsset(url: URL(fileURLWithPath: args[1])))
    generator.appliesPreferredTrackTransform = true
    generator.requestedTimeToleranceBefore = .zero
    generator.requestedTimeToleranceAfter = .zero
    var readings: [Reading] = []
    for (index, sample) in args.dropFirst(3).enumerated() {
        let parts = sample.split(separator: ":")
        guard let seconds = Double(parts[0]) else { throw NSError(domain: "Invalid timestamp", code: 2) }
        let time = CMTime(seconds: seconds, preferredTimescale: 60000)
        let frame = try generator.copyCGImage(at: time, actualTime: nil)
        var candidates: [VNRecognizedText] = []
        if parts.count >= 2 {
            let request = VNRecognizeTextRequest()
            request.recognitionLevel = .accurate
            request.recognitionLanguages = parts[1] == "en" ? ["en-US"] : ["zh-Hans", "en-US"]
            request.usesLanguageCorrection = false
            if parts.count == 3, let center = Double(parts[2]) {
                // Vision coordinates start at the lower left. Center is the authored
                // subtitle baseline in top-origin normalized coordinates.
                request.regionOfInterest = CGRect(x: 0.03, y: max(0, 1-center-0.09), width: 0.94, height: 0.18)
            }
            try VNImageRequestHandler(cgImage: frame).perform([request])
            candidates = (request.results ?? []).compactMap { $0.topCandidates(1).first }
        }
        let url = URL(fileURLWithPath: args[2]).appendingPathComponent("frame-\(index).jpg")
        let data = NSBitmapImageRep(cgImage: frame).representation(using: .jpeg, properties: [.compressionFactor: 0.9])
        guard let data = data else { throw NSError(domain: "JPEG encoder failed", code: 3) }
        try data.write(to: url)
        readings.append(Reading(seconds: seconds, path: url.path, texts: candidates.map(\.string), confidences: candidates.map(\.confidence)))
    }
    FileHandle.standardOutput.write(try JSONEncoder().encode(readings))
} catch {
    FileHandle.standardError.write(Data("\(error)\n".utf8))
    exit(1)
}
