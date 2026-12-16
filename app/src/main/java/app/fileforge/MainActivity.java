package app.fileforge;
import android.app.Activity;
import android.os.Bundle;
import android.content.Intent;
import android.net.Uri;
import android.webkit.WebChromeClient;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
public class MainActivity extends Activity {
 @Override public void onCreate(Bundle b){
  super.onCreate(b);
  getWindow().getDecorView().setSystemUiVisibility(5894|1024|512|4096);
  WebView w=new WebView(this); WebSettings s=w.getSettings();
  s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setAllowFileAccess(true);
  w.setBackgroundColor(0xff080b10);w.setWebChromeClient(new WebChromeClient());
  w.setWebViewClient(new WebViewClient(){
   private boolean openExternal(String value){
    if(value==null)return false;
    Uri uri=Uri.parse(value);
    String scheme=uri.getScheme();
    if("https".equalsIgnoreCase(scheme)||"http".equalsIgnoreCase(scheme)||"tg".equalsIgnoreCase(scheme)){
     try{startActivity(new Intent(Intent.ACTION_VIEW,uri));}catch(Exception ignored){}
     return true;
    }
    return false;
   }
   @Override public boolean shouldOverrideUrlLoading(WebView view,String url){return openExternal(url);}
   @Override public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest request){return openExternal(request.getUrl().toString());}
  });
  setContentView(w);w.loadUrl("file:///android_asset/index.html");
 }
 @Override public void onBackPressed(){super.onBackPressed();}
}
