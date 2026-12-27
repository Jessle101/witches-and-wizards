import AppKit
let a = CommandLine.arguments, n = 1024
let logo = NSImage(contentsOfFile: a[1])!
let c = CGContext(data: nil, width: n, height: n, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
c.setFillColor(red: 0x17 / 255, green: 0x10 / 255, blue: 0x1f / 255, alpha: 1)
c.fill(CGRect(x: 0, y: 0, width: n, height: n))
c.interpolationQuality = .high
c.draw(logo.cgImage(forProposedRect: nil, context: nil, hints: nil)!, in: CGRect(x: 0, y: 0, width: n, height: n))
try! NSBitmapImageRep(cgImage: c.makeImage()!).representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
