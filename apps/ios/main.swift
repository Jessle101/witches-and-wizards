import UIKit
import WebKit

/// Shows the start page and the game, which are stored inside the app, at waw://game/. Never change that address: saves live there.
let home = URL(string: "waw://game/index.html")!
let downloads = "https://github.com/Jessle101/witches-and-wizards/releases"
let site = "https://www.mystix.games"
let night = UIColor(red: 0x17 / 255, green: 0x10 / 255, blue: 0x1f / 255, alpha: 1)

final class Files: NSObject, WKURLSchemeHandler {
  let types = ["html": "text/html; charset=utf-8", "css": "text/css; charset=utf-8", "woff2": "font/woff2"]
  func webView(_ web: WKWebView, start task: WKURLSchemeTask) {
    let url = task.request.url!, path = url.path
    let file = Bundle.main.resourceURL!.appendingPathComponent("www" + path)
    guard url.host == "game", !path.contains(".."), let type = types[file.pathExtension], let data = try? Data(contentsOf: file) else {
      return task.didFailWithError(URLError(.fileDoesNotExist))
    }
    let head = ["Content-Type": type, "Content-Length": String(data.count), "Cache-Control": "no-cache"]
    task.didReceive(HTTPURLResponse(url: url, statusCode: 200, httpVersion: "HTTP/1.1", headerFields: head)!)
    task.didReceive(data)
    task.didFinish()
  }
  func webView(_ web: WKWebView, stop task: WKURLSchemeTask) {}
}

final class Game: UIViewController, WKNavigationDelegate {
  var web: WKWebView!
  override var prefersStatusBarHidden: Bool { true }
  override var prefersHomeIndicatorAutoHidden: Bool { true }
  override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { .all }
  override func viewDidLoad() {
    super.viewDidLoad()
    let c = WKWebViewConfiguration()
    c.setURLSchemeHandler(Files(), forURLScheme: "waw")
    c.allowsInlineMediaPlayback = true
    c.mediaTypesRequiringUserActionForPlayback = []
    web = WKWebView(frame: view.bounds, configuration: c)
    web.autoresizingMask = [.flexibleWidth, .flexibleHeight]
    web.navigationDelegate = self
    web.isOpaque = false
    web.backgroundColor = night
    view.backgroundColor = night
    web.scrollView.contentInsetAdjustmentBehavior = .never
    web.scrollView.bounces = false
    web.allowsLinkPreview = false
    view.addSubview(web)
    web.load(URLRequest(url: home))
    // The page can stay pushed up after the keyboard closes
    NotificationCenter.default.addObserver(forName: UIResponder.keyboardDidHideNotification, object: nil, queue: .main) { [weak self] _ in
      self?.web.scrollView.setContentOffset(.zero, animated: true)
    }
  }
  func webView(_ web: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
    let url = action.request.url
    if let url, url.absoluteString.hasPrefix(downloads) || url.absoluteString == site || url.absoluteString.hasPrefix(site + "/") { UIApplication.shared.open(url) }
    decisionHandler(url?.scheme == "waw" || url?.scheme == "about" || (action.targetFrame?.isMainFrame == false && ["mystix.games", "challenges.cloudflare.com"].contains(url?.host ?? "")) ? .allow : .cancel)
  }
  // iOS can stop the page when memory runs out
  func webViewWebContentProcessDidTerminate(_ web: WKWebView) { web.load(URLRequest(url: home)) }
}

final class App: UIResponder, UIApplicationDelegate {
  var window: UIWindow?
  func application(_ app: UIApplication, didFinishLaunchingWithOptions options: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    app.isIdleTimerDisabled = true
    window = UIWindow(frame: UIScreen.main.bounds)
    window!.rootViewController = Game()
    window!.makeKeyAndVisible()
    return true
  }
}

UIApplicationMain(CommandLine.argc, CommandLine.unsafeArgv, nil, NSStringFromClass(App.self))
