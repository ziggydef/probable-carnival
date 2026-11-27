package app.fileforge;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebView;
import android.webkit.WebChromeClient;
import android.webkit.WebViewClient;
import android.webkit.JavascriptInterface;
import android.content.ContentValues;
import android.provider.MediaStore;
import android.os.Environment;
import android.util.Base64;
import java.io.OutputStream;
public class MainActivity extends Activity {
 public void onCreate(Bundle b){super.onCreate(b);WebView w=new WebView(this);w.getSettings().setJavaScriptEnabled(true);w.getSettings().setDomStorageEnabled(true);w.addJavascriptInterface(new Saver(),"AndroidFileSaver");w.setWebChromeClient(new WebChromeClient());w.setWebViewClient(new WebViewClient());setContentView(w);w.loadUrl("file:///android_asset/index.html");}
 class Saver {
  @JavascriptInterface public void save(String name,String encoded){
   try {name=name.replaceAll("[\\\\/:*?\\\"<>|]","_");ContentValues v=new ContentValues();v.put(MediaStore.Downloads.DISPLAY_NAME,name);v.put(MediaStore.Downloads.MIME_TYPE,"application/octet-stream");v.put(MediaStore.Downloads.RELATIVE_PATH,Environment.DIRECTORY_DOWNLOADS);android.net.Uri uri=getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI,v);if(uri==null)return;byte[] data=Base64.decode(encoded,Base64.DEFAULT);try(OutputStream out=getContentResolver().openOutputStream(uri)){if(out!=null)out.write(data);}runOnUiThread(()->android.widget.Toast.makeText(MainActivity.this,"Сохранено в Downloads",android.widget.Toast.LENGTH_LONG).show());}
   catch(Exception e){runOnUiThread(()->android.widget.Toast.makeText(MainActivity.this,"Ошибка сохранения",android.widget.Toast.LENGTH_LONG).show());}
  }
 }
}