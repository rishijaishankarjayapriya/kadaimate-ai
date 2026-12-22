# KadaiMate AI — signed AAB path (zero cost)

**Do NOT upload to Play until:** signed AAB built + 12+ closed-testing testers
recruited + privacy URL live + real screenshots. Developer account already
exists (same account as Rishu — no second USD 25 fee).

## One-secret signing (same pattern as Rishu, 2026-12-22)
Only repo secret: `ANDROID_KEYSTORE_PASSWORD` — Rishi chooses a NEW strong
password (different from Rishu's), saves it, never changes/deletes it after
the first successful run. First Actions run generates the upload keystore
(alias `kadaimate-upload`), commits only the AES-256/PBKDF2-encrypted
`android/keystore/kadaimate-upload.keystore.enc`, later runs decrypt it.
Enable Play App Signing on first upload. Full steps:
docs/ONE_SECRET_WORKFLOW_INSTRUCTIONS.md

## Build in GitHub Actions (free)
1. Put this folder in a GitHub repo (workflow file `.github/workflows/android-release.yml` included).
   Note: Muse GitHub App lacks workflows permission — add the workflow file via GitHub web UI if push rejects it.
2. Repo → Settings → Secrets → Actions, add ONE secret:
   `ANDROID_KEYSTORE_PASSWORD` (Rishi enters value personally, never in chat).
3. Actions → “Android release AAB (KadaiMate)” → Run workflow.
   It runs `node tests/audit.mjs`, `npx cap sync android`, `./gradlew bundleRelease`.
4. Download artifact `kadaimate-release-aab` → `app-release.aab`.
   Release build **fails fast** if signing secrets are missing (no silent unsigned AAB).

## Local alternative (free)
Node 22 + JDK 21 + Android SDK 36, then:
```bash
npm install && npx cap sync android
cd android && ./gradlew bundleRelease   # signing via env vars or android/keystore.properties
```
AAB output: `android/app/build/outputs/bundle/release/app-release.aab`

## Versioning
versionCode 1 / versionName 1.0.0 in `android/app/build.gradle`.
Every Play upload: bump versionCode +1. Rebuild `www/` first with
`python3 sync_www.py` after any live-app change, re-run audit + 10k harness.
