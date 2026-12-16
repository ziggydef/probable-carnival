package app.fileforge;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebChromeClient;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebSettings;
public class MainActivity extends Activity {
 @Override public void onCreate(Bundle b){
  super.onCreate(b);
  getWindow().getDecorView().setSystemUiVisibility(5894|1024|512|4096);
  WebView w=new WebView(this); WebSettings s=w.getSettings();
  s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setAllowFileAccess(true);
  w.setBackgroundColor(0xff080b10);w.setWebChromeClient(new WebChromeClient());w.setWebViewClient(new WebViewClient());
  setContentView(w);w.loadUrl("file:///android_asset/index.html");
 }
 @Override public void onBackPressed(){super.onBackPressed();}
}