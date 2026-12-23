// KadaiMate full static audit — zero deps. Run: node tests/audit.mjs
import {readFileSync,existsSync,statSync} from 'node:fs';
import {dirname,join} from 'node:path';import {fileURLToPath} from 'node:url';
const root=join(dirname(fileURLToPath(import.meta.url)),'..');
const html=readFileSync(join(root,'www/index.html'),'utf8');
let pass=0,fail=0;const lines=[];
const check=(name,ok,note='')=>{ok?pass++:fail++;lines.push(`${ok?'PASS':'FAIL'}  ${name}${note?' — '+note:''}`)};
// JS syntax of every inline script
const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
scripts.forEach((s,i)=>{try{new Function(s);check(`script ${i+1} syntax`,true)}catch(e){check(`script ${i+1} syntax`,false,e.message)}});
// structure / small things
check('title present',/<title>[^<]+<\/title>/.test(html));
check('viewport fit cover',/viewport-fit=cover/.test(html));
check('lang attribute',/lang="en"/.test(html));
const ids=[...html.matchAll(/ id="([^"]+)"/g)].map(m=>m[1]);
check('no duplicate ids',new Set(ids).size===ids.length,`${ids.length} ids`);
check('splash failsafe hide',/splash/.test(html)&&/hide/.test(html));
check('bottom nav',/bottomNav/.test(html));
check('home dashboard first',/What does your shop need today\?/.test(html)); // pure-English heading (Tanglish removed per Rishi rule)
for(const m of ['WhatsApp Order','Counter Bill','Udhaar','AI Brain','Stock','Sales','Delivery','Pro Tools','POS','GST','barcode','Tally'])
  check(`module: ${m}`,html.toLowerCase().includes(m.toLowerCase()));
check('bill total big/clear marker',/Bill total/.test(html)&&/Cart total/.test(html));
check('checkout totals on buttons',html.includes('pay-amt')&&html.includes('inr(o.total)')&&html.includes('inr(total)'));
check('demo unlimited label',/Demo unlimited|demo/i.test(html));
check('owner approval / license',/license/i.test(html)&&/Approve/.test(html));
check('privacy link in app',/privacy\.html/.test(html));
check('privacy page exists',existsSync(join(root,'www/privacy.html')));
check('no fake payment claim',!/payment successful|money received/i.test(html));
check('honest demo labels',/demo data|Demo/i.test(html));
check('aria labels present',(html.match(/aria-label/g)||[]).length>=10,`${(html.match(/aria-label/g)||[]).length}`);
check('localStorage persistence',/localStorage/.test(html));
// Demo/sample data removed (Rishi: never demo) — app starts empty, user adds own data.
check('no reset demo data',!/Reset demo/.test(html));
check('empty default state',/function emptyState\(\)/.test(html)&&/products:\[\],customers:\[\],orders:\[\],udhaar:\[\]/.test(html));
check('sample purge on load',/TCS-SAMPLE-PURGE-V2/.test(html)&&/tcs_sample_purge_v2/.test(html));
// manifest + icons
const man=JSON.parse(readFileSync(join(root,'www/manifest.webmanifest'),'utf8'));
check('manifest name/short_name',!!man.name&&!!man.short_name);
check('manifest standalone',man.display==='standalone');
for(const ic of man.icons)check(`manifest icon ${ic.src}`,existsSync(join(root,'www',ic.src)));
// android scaffold
const man2=readFileSync(join(root,'android/app/src/main/AndroidManifest.xml'),'utf8');
for(const p of ['INTERNET','RECORD_AUDIO','CAMERA','ACCESS_COARSE_LOCATION'])
  check(`permission ${p}`,man2.includes(p));
check('no fine location / contacts / sms',!/FINE_LOCATION|READ_CONTACTS|SEND_SMS/.test(man2));
check('allowBackup false',/allowBackup="false"/.test(man2));
check('cleartext off',/usesCleartextTraffic="false"/.test(man2));
const gradle=readFileSync(join(root,'android/app/build.gradle'),'utf8');
check('applicationId',gradle.includes('com.rishijaishankarjayapriya.kadaimate'));
check('signing fail-fast',/Release signing not configured/.test(gradle));
check('no billing dep (no fake IAP)',!/billingclient/.test(gradle));
const vars=readFileSync(join(root,'android/variables.gradle'),'utf8');
check('targetSdk 36',/targetSdkVersion = 36/.test(vars));
check('MainActivity clean',!/registerPlugin\(\.class\)/.test(readFileSync(join(root,'android/app/src/main/java/com/rishijaishankarjayapriya/kadaimate/MainActivity.java'),'utf8')));
// store assets sizes (PNG IHDR)
const pngSize=p=>{const b=readFileSync(p);return[b.readUInt32BE(16),b.readUInt32BE(20)]};
const eq=(p,w,h)=>{const[a,b]=pngSize(join(root,p));return a===w&&b===h};
check('icon 512x512',eq('store-assets/icon-512.png',512,512));
check('feature 1024x500',eq('store-assets/feature-graphic-1024x500.png',1024,500));
for(let i=1;i<=4;i++)check(`screenshot ${i} 1080x1920`,eq(`store-assets/screenshot-${i}-1080x1920.png`,1080,1920));
check('app size sane (<2MB html)',statSync(join(root,'www/index.html')).size<2_000_000,`${statSync(join(root,'www/index.html')).size} bytes`);
console.log(lines.join('\n'));console.log(`\n${pass} pass, ${fail} fail`);
process.exit(fail?1:0);
