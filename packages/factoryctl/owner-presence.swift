import Foundation
import LocalAuthentication

// This helper neither stores credentials nor issues tokens. macOS owns the UI.
guard CommandLine.arguments.count == 2 else { exit(2) }
let batch = CommandLine.arguments[1]
let context = LAContext()
context.touchIDAuthenticationAllowableReuseDuration = 0
var reason: NSError?
guard context.canEvaluatePolicy(.deviceOwnerAuthentication, error: &reason) else {
    fputs("Device-owner authentication is unavailable.\n", stderr)
    exit(1)
}
if batch == "--check-availability" { exit(0) }
guard batch.range(of: "^[0-9a-f]{32}$", options: .regularExpression) != nil else { exit(2) }

let completed = DispatchSemaphore(value: 0)
var accepted = false
context.evaluatePolicy(.deviceOwnerAuthentication,
    localizedReason: "Authorize a one-time staging review token for batch \(batch).") { success, _ in
    accepted = success
    completed.signal()
}
if completed.wait(timeout: .now() + 120) == .timedOut {
    context.invalidate()
    exit(1)
}
exit(accepted ? 0 : 1)
