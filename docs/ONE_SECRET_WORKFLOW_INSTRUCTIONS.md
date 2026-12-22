# KadaiMate one-secret workflow — parent/browser instructions

Prepared 2026-12-22. Local files ready; generic subagent cannot use live
browser, parent must do GitHub + Play steps via browser task. GitHub
connector cannot create repos / write `.github/workflows/*` (403 workflows
permission, verified on Rishu) — use GitHub web UI.

## State verified 2026-12-22

- Live source `~/workspace/tech-career-studio/kadaimate/index.html`
  (191,275 bytes, md5 88bdfce12e8f99446f64d488e389f252) is byte-identical
  to https://rishijaishankarjayapriya.github.io/tech-career-studio/kadaimate/
- `python3 sync_www.py` synced `www/` from live source. Packaged
  `www/index.html` = 191,666 bytes, md5 d9f6f81fa3581467dc12bfc096d65564.
  Only differences vs live: injected Privacy link + service-worker
  unregister guard (verified identical after stripping both).
  Includes latest ₹10/1-day trial + auto-payment access (21× "₹10").
- `npx cap sync android` done; android assets public/index.html md5 matches www.
- Tests rerun on packaged www: `node tests/audit.mjs` 60 pass / 0 fail;
  10k harness (KM_HTML=www/index.html) 14,377 pass / 0 fail
  (report: ~/workspace/kadaimate-rishu-10k-tests/km_play_rerun_20261222.json).
- Workflow YAML parses; only secret referenced: `ANDROID_KEYSTORE_PASSWORD`.
- PNG materialization from `android/assets-src/*.png.b64` simulated locally:
  all md5s match store-assets; launcher mipmaps + splash regenerate via Pillow.
- OpenSSL encrypt/decrypt round-trip simulated: identical, wrong password
  rejected. keytool not installed locally; keytool commands are identical to
  the proven Rishu run (alias changed only).
- Secret scan clean; no keystore/jks in repo folder. Old local
  `~/workspace/.signing/kadaimate-upload.keystore` is NOT used by this flow —
  never upload an AAB signed with it (key mismatch).

## Files prepared (repo root = ~/workspace/kadaimate-play/)

- `.github/workflows/android-release.yml` — one-secret workflow.
- `sync_www.py` — repeatable live→www sync (privacy injection preserved).
- `android/assets-src/*.png.b64` — icon/maskable/feature/4 screenshots as
  base64 text so a text-only push still builds (workflow materializes PNGs,
  regenerates mipmaps/splash, wrapper jar via setup-gradle 8.14.3).
- 107 files total, 67 text files (~1.2 MB); binaries (PNG, gradle-wrapper.jar)
  need not be pushed — workflow regenerates them. node_modules excluded.

## Workflow behaviour

- Only secret: `ANDROID_KEYSTORE_PASSWORD`. Alias fixed: `kadaimate-upload`.
  Key password = same secret. Rishi must choose a NEW password (different
  from Rishu's), 16+ chars letters+numbers+symbols, save it, never
  change/delete after first successful run.
- First run from `main` (workflow_dispatch): audit + cap sync, generates
  RSA-4096 keystore (validity 10000, dname CN=Rishi Jaishankar Jayapriya,
  O=Tech Career Studio, L=Salem, ST=Tamil Nadu, C=IN), encrypts
  AES-256-CBC+PBKDF2 200k, commits ONLY
  `android/keystore/kadaimate-upload.keystore.enc` "[skip ci]", builds AAB.
- Later runs decrypt `.enc`, verify alias, same key. Tag run before `.enc`
  exists fails with clear instruction. Secret missing/<12 chars fails fast.
- Artifact `kadaimate-release-aab` (30 days). Tag `v*` also attaches AAB to
  GitHub Release (public download for parent to grant to Play upload task,
  same trick as Rishu v1.1.0).
- versionCode 1 / versionName 1.0.0, SDK 36/min 24,
  package com.rishijaishankarjayapriya.kadaimate.

## Exact next browser steps (parent)

1. GitHub web UI (signed in rishijaishankarjayapriya): create PUBLIC repo
   `kadaimate-ai` (suggested name; confirm free) — no README/gitignore/license
   init conflicts if pushing files manually; simplest: create empty repo,
   then upload/push the 67 text files from ~/workspace/kadaimate-play/
   (exclude node_modules/, *.png, gradle-wrapper.jar). www/index.html is
   191 KB text — contents-API/web upload must handle it; if a file is
   rejected for size, split is NOT safe — use git push via browser-approved
   route instead.
   `.github/workflows/android-release.yml` must be created via web UI
   (Add file → Create new file → path `.github/workflows/android-release.yml`,
   paste local file byte-for-byte, commit to main).
2. Repo → Settings → Secrets and variables → Actions → New repository secret:
   Name `ANDROID_KEYSTORE_PASSWORD`; Rishi personally enters a NEW strong
   value via takeover (never in chat). Show him the page, prefill name only.
3. Actions → "Android release AAB (KadaiMate)" → Run workflow → branch main.
   Wait; verify: audit 60 pass step green, encrypted-keystore commit appears,
   artifact `kadaimate-release-aab` exists. On failure read logs, fix root
   cause, rerun — do not change the secret.
4. Tag release for downloadable AAB: create tag `v1.0.0` on main (Releases →
   Draft new release → tag v1.0.0 → publish) OR rerun workflow on tag;
   softprops attaches app-release.aab. Parent downloads, sha256-verifies,
   grants file to Play browser task (artifact zip alone is not grantable).
5. Play Console (rishuapp.official@gmail.com, developer 8756344299992417375,
   KadaiMate AI app 4974819617718984305, package
   com.rishijaishankarjayapriya.kadaimate): complete setup from
   docs/PLAY_CONSOLE_ANSWERS.md + docs/PLAY_STORE_LISTING.md (read originals
   first; privacy URL https://rishijaishankarjayapriya.github.io/tech-career-studio/kadaimate/privacy.html
   — verify live 200 before submit), store listing with store-assets
   icon/feature/4 screenshots (label AI-created/edited; screenshots are
   preview mockups — replace with real captures before production),
   closed testing Alpha track, upload AAB, send for review. No production:
   12 testers opted in × 14 days first.
6. Tell Rishi clearly only when AAB actually uploaded + review status;
   remind: secret save pannu, change/delete pannadha.
