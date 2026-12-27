package io.github.spigotmaster.witchesandwizards;
import android.app.Activity;
import android.content.Intent;
import android.graphics.Rect;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewTreeObserver;
import android.view.WindowManager;
import android.webkit.*;
import java.io.*;
import java.util.*;
/** Shows the start page and the game, which are stored inside the app. The start page looks for updates online. */
public class MainActivity extends Activity {
  static final String HOST = "appassets.androidplatform.net", HOME = "https://" + HOST + "/index.html",
    DOWNLOADS = "https://github.com/Jessle101/witches-and-wizards/releases", SITE = "https://www.mystix.games";
  WebView web;
  @Override protected void onCreate(Bundle saved) {
    super.onCreate(saved);
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    open(saved);
  }
  void open(Bundle saved) {
    web = new WebView(this);
    web.setBackgroundColor(0xff17101f);
    web.setOverScrollMode(View.OVER_SCROLL_NEVER);
    web.setVerticalScrollBarEnabled(false);
    web.setHorizontalScrollBarEnabled(false);
    web.setHapticFeedbackEnabled(false);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(false);
    s.setAllowContentAccess(false);
    s.setSupportZoom(false);
    s.setTextZoom(100);
    web.setWebChromeClient(new WebChromeClient());
    web.setWebViewClient(new WebViewClient() {
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        return HOST.equals(r.getUrl().getHost()) ? serve(r.getUrl().getPath()) : null; // null = the real internet
      }
      @Override public boolean shouldOverrideUrlLoading(WebView v, String url) {
        if (url.startsWith(DOWNLOADS) || url.equals(SITE) || url.startsWith(SITE + "/")) try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); } catch (RuntimeException e) { /* no browser */ }
        return !url.startsWith("https://" + HOST + "/");
      }
    });
    setContentView(web);
    fitAboveKeyboard();
    web.loadUrl(HOME);
    hideBars();
  }
  // A full screen app doesn't shrink for the keyboard by itself, so the login boxes could end up behind it
  void fitAboveKeyboard() {
    final View root = getWindow().getDecorView();
    root.getViewTreeObserver().addOnGlobalLayoutListener(new ViewTreeObserver.OnGlobalLayoutListener() {
      @Override public void onGlobalLayout() {
        Rect seen = new Rect();
        root.getWindowVisibleDisplayFrame(seen);
        int full = root.getHeight(), h = full - seen.bottom > full / 5 ? seen.bottom : ViewGroup.LayoutParams.MATCH_PARENT;
        ViewGroup.LayoutParams p = web.getLayoutParams();
        if (p.height != h) { p.height = h; web.setLayoutParams(p); }
      }
    });
  }
  WebResourceResponse serve(String path) {
    try {
      if (path != null && !path.contains("..")) {
        String p = path.length() < 2 ? "index.html" : path.substring(1);
        InputStream in = getAssets().open(p);
        boolean font = p.endsWith(".woff2");
        Map<String, String> h = new HashMap<String, String>();
        h.put("Cache-Control", "no-cache");
        return new WebResourceResponse(font ? "font/woff2" : p.endsWith(".html") ? "text/html" : p.endsWith(".css") ? "text/css" : "image/png", font ? null : "utf-8", 200, "OK", h, in);
      }
    } catch (IOException e) { /* not in the app */ }
    return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new ByteArrayInputStream(new byte[0]));
  }
  void hideBars() {
    getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
      | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
  }
  @Override public void onWindowFocusChanged(boolean on) { super.onWindowFocusChanged(on); if (on) hideBars(); }
  @Override protected void onPause() { web.onPause(); super.onPause(); }
  @Override protected void onResume() { super.onResume(); web.onResume(); }
  // Back leaves the game waiting in the background instead of closing it in the middle of a fight
  @Override public void onBackPressed() { moveTaskToBack(true); }
  @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
}
