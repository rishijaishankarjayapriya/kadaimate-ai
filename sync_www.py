#!/usr/bin/env python3
"""Sync packaged www/ from latest live KadaiMate source, carefully.

Live source of truth: ~/workspace/tech-career-studio/kadaimate/
(verified byte-identical to https://rishijaishankarjayapriya.github.io/tech-career-studio/kadaimate/)

Packaged-copy-only changes (live web source untouched):
1) Privacy link injected above bottom nav (Play requires reachable privacy policy;
   live index.html has no privacy.html link).
2) Service-worker unregister guard in native shell (SW must not fight
   Capacitor asset serving). sw.js itself is NOT packaged.
3) manifest icons rewritten to packaged PNG icons (192/512/maskable).
Icons (PNG/SVG) and privacy.html are copied/kept as-is.
"""
import json
import os
import shutil
import sys

ROOT = os.path.expanduser("~/workspace/kadaimate-play")
SRC = os.path.expanduser("~/workspace/tech-career-studio/kadaimate")
WWW = os.path.join(ROOT, "www")

PRIVACY_LINK = (
    '<a href="privacy.html" style="position:fixed;left:10px;'
    'bottom:calc(76px + env(safe-area-inset-bottom));z-index:60;'
    'font-size:11px;color:#0b4d34;background:rgba(255,248,231,.92);'
    'padding:4px 8px;border-radius:999px;text-decoration:none">Privacy</a>'
)
SW_GUARD = (
    "<script>if(window.Capacitor&&navigator.serviceWorker){"
    "navigator.serviceWorker.getRegistrations().then(rs=>rs.forEach(r=>r.unregister()))}"
    "</script>"
)


def inject_before_body_end(html: str, snippet: str) -> str:
    if "</body>" not in html:
        sys.exit("ERROR: no </body> in live index.html; refusing to sync")
    head, tail = html.rsplit("</body>", 1)
    return head + snippet + "</body>" + tail


def main() -> None:
    os.makedirs(WWW, exist_ok=True)
    html = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
    if "privacy.html" not in html:
        html = inject_before_body_end(html, PRIVACY_LINK)
    if "getRegistrations" not in html:
        html = inject_before_body_end(html, SW_GUARD)
    with open(os.path.join(WWW, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    for name in ("privacy.html", "icon.svg"):
        shutil.copy(os.path.join(SRC, name), os.path.join(WWW, name))

    man = json.load(open(os.path.join(SRC, "manifest.webmanifest"), encoding="utf-8"))
    man["icons"] = [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ]
    with open(os.path.join(WWW, "manifest.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(man, f, indent=1)

    for icon in ("icon-192.png", "icon-512.png", "icon-maskable-512.png"):
        if not os.path.exists(os.path.join(WWW, icon)):
            sys.exit(f"ERROR: packaged icon missing: www/{icon} (regenerate via build_prep.py)")
    print(f"synced www/index.html ({len(html.encode('utf-8'))} bytes) from live source")


if __name__ == "__main__":
    main()
