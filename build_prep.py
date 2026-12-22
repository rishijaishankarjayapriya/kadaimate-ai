#!/usr/bin/env python3
"""KadaiMate Play prep builder: www copy, Capacitor Android scaffold, store assets. Zero cost, local only."""
import os, re, shutil, json
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser("~/workspace/kadaimate-play")
SRC = os.path.expanduser("~/workspace/tech-career-studio/kadaimate")
RISHU_ANDROID = os.path.expanduser("~/workspace/github-portfolio/rishu/android")
APP_ID = "com.rishijaishankarjayapriya.kadaimate"
GREEN=(7,39,28); GREEN2=(11,77,52); GOLD=(242,198,109); CREAM=(255,248,231); WHITE=(255,255,255)

def font(sz,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()

# --- www ---
www=os.path.join(ROOT,"www"); os.makedirs(www,exist_ok=True)
html=open(os.path.join(SRC,"index.html"),encoding="utf-8").read()
# Play small-thing fixes in the packaged copy only (live web source untouched):
# 1) privacy link (Play requires reachable privacy policy), unobtrusive, above bottom nav
if "privacy.html" not in html:
    link='<a href="privacy.html" style="position:fixed;left:10px;bottom:calc(76px + env(safe-area-inset-bottom));z-index:60;font-size:11px;color:#0b4d34;background:rgba(255,248,231,.92);padding:4px 8px;border-radius:999px;text-decoration:none">Privacy</a>'
    html=html.rsplit("</body>",1)[0]+link+"</body></html>"
# 2) service worker must not fight Capacitor asset serving: unregister in native shell
html=html.rsplit("</body>",1)[0]+'<script>if(window.Capacitor&&navigator.serviceWorker){navigator.serviceWorker.getRegistrations().then(rs=>rs.forEach(r=>r.unregister()))}</script></body></html>'
open(os.path.join(www,"index.html"),"w",encoding="utf-8").write(html)
for f in ["manifest.webmanifest","icon.svg"]:
    shutil.copy(os.path.join(SRC,f),os.path.join(www,f))
# manifest: PNG icons for Play/PWA install quality
man=json.load(open(os.path.join(www,"manifest.webmanifest")))
man["icons"]=[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},
              {"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},
              {"src":"icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]
json.dump(man,open(os.path.join(www,"manifest.webmanifest"),"w"),indent=1)

# --- icon drawing (original: cart + K monogram, no emoji font dependency) ---
def draw_icon(size,maskable=False):
    im=Image.new("RGB",(size,size),GREEN); d=ImageDraw.Draw(im)
    pad=int(size*(0.16 if maskable else 0.05))
    d.rounded_rectangle([pad,pad,size-pad,size-pad],radius=int(size*0.18),outline=GOLD,width=max(4,int(size*0.025)))
    # cart basket
    cx,cy=size//2,int(size*0.46); w,h=int(size*0.42),int(size*0.26)
    d.polygon([(cx-w//2,cy-h//2),(cx+w//2,cy-h//2),(cx+int(w*0.36),cy+h//2),(cx-int(w*0.36),cy+h//2)],fill=GOLD)
    for i in range(-1,2):
        d.line([cx+i*int(w*0.18),cy-h//2+6,cx+i*int(w*0.13),cy+h//2-6],fill=GREEN,width=max(3,int(size*0.012)))
    d.line([cx-w//2-int(size*0.07),cy-h//2-int(size*0.05),cx-w//2,cy-h//2],fill=CREAM,width=max(4,int(size*0.02)))
    for dx in (-int(w*0.28),int(w*0.28)):
        r=int(size*0.045); d.ellipse([cx+dx-r,cy+h//2+int(size*0.05)-r,cx+dx+r,cy+h//2+int(size*0.05)+r],fill=CREAM)
    f=font(int(size*0.20)); t="K"
    bb=d.textbbox((0,0),t,font=f); d.text(((size-(bb[2]-bb[0]))/2-bb[0],int(size*0.70)-bb[1]),t,font=f,fill=CREAM)
    return im

assets=os.path.join(ROOT,"store-assets"); os.makedirs(assets,exist_ok=True)
draw_icon(512).save(os.path.join(assets,"icon-512.png"))
draw_icon(512,True).save(os.path.join(assets,"icon-maskable-512.png"))
draw_icon(192).save(os.path.join(www,"icon-192.png"))
draw_icon(512).save(os.path.join(www,"icon-512.png"))
draw_icon(512,True).save(os.path.join(www,"icon-maskable-512.png"))

# feature graphic 1024x500
fg=Image.new("RGB",(1024,500),GREEN); d=ImageDraw.Draw(fg)
for x in range(1024):
    d.line([(x,0),(x,500)],fill=(7+int(10*x/1024),39+int(38*x/1024),28+int(24*x/1024)))
fg.paste(draw_icon(300),(60,100))
d.text((400,120),"KadaiMate AI",font=font(72),fill=CREAM)
d.text((402,215),"Unga kadai. Smart kadai.",font=font(40,False),fill=GOLD)
d.text((402,290),"WhatsApp orders · POS bill · Udhaar",font=font(32,False),fill=WHITE)
d.text((402,340),"AI forecast · Stock alert · Daily profit",font=font(32,False),fill=WHITE)
fg.save(os.path.join(assets,"feature-graphic-1024x500.png"))

# phone screenshot previews 1080x1920 (mockups - replace with real device captures before production)
screens=[("Innaiki unga\nkadaikku enna venum?",["WhatsApp Order","Counter Bill","Udhaar Ledger","AI Brain"],["Today sales ₹4,850","Udhaar ₹12,300","Low stock 3 items"]),
("Voice order →\nauto bill",["2 kg arisi","1 litre paal","500g paruppu"],["Bill total ₹286","UPI / Cash / Udhaar","WhatsApp bill share"]),
("Udhaar ledger\nclear-aa",["Meena ₹450","Selvi ₹1,200","Ravi ₹300"],["Polite reminder","Partial payment","Overdue alert"]),
("AI Brain\nforecast & profit",["7-day demand","Smart reorder","Expiry radar"],["Daily profit summary","Offer suggestions","Health score"])]
for i,(title,cards,rows) in enumerate(screens,1):
    im=Image.new("RGB",(1080,1920),GREEN); d=ImageDraw.Draw(im)
    d.rounded_rectangle([60,60,1020,1860],radius=60,fill=(250,247,238))
    im.paste(draw_icon(140),(90,110))
    d.text((260,140),"KadaiMate AI",font=font(52),fill=GREEN)
    d.text((262,205),"Tech Career Studio · Salem",font=font(30,False),fill=(90,90,90))
    y=340
    for line in title.split("\n"):
        d.text((90,y),line,font=font(76),fill=GREEN); y+=95
    y+=30
    for c in cards:
        d.rounded_rectangle([90,y,990,y+150],radius=36,fill=WHITE,outline=(220,215,195),width=3)
        d.ellipse([130,y+45,190,y+105],fill=GOLD)
        d.text((230,y+48),c,font=font(46),fill=GREEN); y+=180
    y+=20
    for r in rows:
        d.text((110,y),"✓  "+r,font=font(40,False),fill=GREEN2); y+=70
    d.rounded_rectangle([90,1720,990,1810],radius=45,fill=GREEN)
    d.text((300,1742),"Demo unlimited · Live by approval",font=font(34),fill=CREAM)
    im.save(os.path.join(assets,f"screenshot-{i}-1080x1920.png"))

# --- Android scaffold adapted from Rishu template (text + regenerated binaries) ---
android=os.path.join(ROOT,"android")
if os.path.exists(android): shutil.rmtree(android)
shutil.copytree(RISHU_ANDROID,android,ignore=shutil.ignore_patterns(
    "public","*.png","RishuBillingPlugin.java","assets-src","capacitor-cordova-android-plugins"))
# remove stale generated assets; cap sync regenerates
for p in ["app/src/main/assets"]:
    shutil.rmtree(os.path.join(android,p),ignore_errors=True)
os.makedirs(os.path.join(android,"capacitor-cordova-android-plugins"),exist_ok=True)
open(os.path.join(android,"capacitor-cordova-android-plugins","build.gradle"),"w").write(
    "// Regenerated by `npx cap sync android`. Placeholder so settings.gradle resolves before first sync.\n")
# rename java package
old_pkg=os.path.join(android,"app/src/main/java/com/rishijaishankarjayapriya/rishu")
new_pkg=os.path.join(android,"app/src/main/java/com/rishijaishankarjayapriya/kadaimate")
os.makedirs(os.path.dirname(new_pkg),exist_ok=True)
if os.path.exists(old_pkg): shutil.move(old_pkg,new_pkg)
repl=[("com.rishijaishankarjayapriya.rishu",APP_ID),("RishuBillingPlugin",""),
      ('versionName "1.0.0-rc.1"','versionName "1.0.0"'),
      ]
for base,_,files in os.walk(android):
    for fn in files:
        p=os.path.join(base,fn)
        if os.path.splitext(fn)[1] in (".gradle",".xml",".java",".properties",".json",".md",".example") or fn in ("gradlew",):
            try: t=open(p,encoding="utf-8").read()
            except Exception: continue
            o=t
            for a,b in repl: t=t.replace(a,b)
            t='\n'.join(l for l in t.split('\n') if 'billingclient' not in l and 'Play Billing' not in l)
            if t!=o: open(p,"w",encoding="utf-8").write(t)
# strings + manifest permissions (camera barcode, mic voice, coarse location delivery)
sp=os.path.join(android,"app/src/main/res/values/strings.xml")
open(sp,"w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <string name="app_name">KadaiMate AI</string>\n    <string name="title_activity_main">KadaiMate AI</string>\n    <string name="package_name">%s</string>\n    <string name="custom_url_scheme">%s</string>\n</resources>\n'%(APP_ID,APP_ID))
mp=os.path.join(android,"app/src/main/AndroidManifest.xml"); m=open(mp).read()
m=m.replace('<uses-feature android:name="android.hardware.microphone" android:required="false" />',
 '<uses-feature android:name="android.hardware.microphone" android:required="false" />\n    <uses-feature android:name="android.hardware.camera" android:required="false" />\n    <uses-feature android:name="android.hardware.location" android:required="false" />')
m=m.replace('<uses-permission android:name="android.permission.RECORD_AUDIO" />',
 '<uses-permission android:name="android.permission.RECORD_AUDIO" />\n    <uses-permission android:name="android.permission.CAMERA" />\n    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />')
open(mp,"w").write(m)
# launcher icons all densities + splash
dens={"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}
for dn,sz in dens.items():
    ddir=os.path.join(android,f"app/src/main/res/mipmap-{dn}"); os.makedirs(ddir,exist_ok=True)
    draw_icon(sz).save(os.path.join(ddir,"ic_launcher.png"))
    draw_icon(sz).save(os.path.join(ddir,"ic_launcher_round.png"))
    draw_icon(int(sz*2.25),True).resize((int(sz*2.25),int(sz*2.25))).save(os.path.join(ddir,"ic_launcher_foreground.png"))
for dn,sz in [("mdpi",320),("hdpi",480),("xhdpi",720),("xxhdpi",960),("xxxhdpi",1280)]:
    for orient in ("port","land"):
        ddir=os.path.join(android,f"app/src/main/res/drawable-{orient}-{dn}"); os.makedirs(ddir,exist_ok=True)
        w,h=(sz,int(sz*1.78)) if orient=="port" else (int(sz*1.78),sz)
        im=Image.new("RGB",(w,h),GREEN); ic=draw_icon(min(w,h)//2)
        im.paste(ic,((w-ic.width)//2,(h-ic.height)//2)); im.save(os.path.join(ddir,"splash.png"))
shutil.copy(os.path.join(assets,"icon-512.png"),os.path.join(android,"app/src/main/res/drawable/splash.png")) \
    if os.path.isdir(os.path.join(android,"app/src/main/res/drawable")) else None
print("prep built:",ROOT)
for base,_,files in os.walk(ROOT):
    for f in sorted(files): print(os.path.relpath(os.path.join(base,f),ROOT))

# clean MainActivity (no plugins) + android README
open(os.path.join(new_pkg,"MainActivity.java"),"w").write(
 "package "+APP_ID+";\n\nimport com.getcapacitor.BridgeActivity;\n\npublic class MainActivity extends BridgeActivity {}\n")
open(os.path.join(android,"README.md"),"w").write(
 "# KadaiMate AI on Android (Capacitor)\n\nCapacitor 8.7.1 shell around `../www/`. SDK 36, minSdk 24, versionCode 1, versionName 1.0.0.\nappId `"+APP_ID+"`. Build: `../docs/ANDROID_RELEASE.md`.\nDo not upload to Play until signed AAB + closed-testing testers ready.\n")
