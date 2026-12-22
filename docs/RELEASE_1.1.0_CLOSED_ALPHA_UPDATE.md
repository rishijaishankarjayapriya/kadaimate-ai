# KadaiMate AI 1.1.0 (versionCode 2) — closed Alpha update, parent steps

Prepared 2026-12-22 ~19:25 IST. Files/docs only — nothing pushed, built in
CI, or uploaded by the preparer. Parent does GitHub + Play web steps.

- Play developer: rishuapp.official@gmail.com, ID 8756344299992417375
- App: KadaiMate AI, Play app 4974819617718984305,
  package `com.rishijaishankarjayapriya.kadaimate`
- Current Play: closed Alpha v1.0.0 / versionCode 1 live.
- This update: **versionCode 2 / versionName 1.1.0**
  (`android/app/build.gradle` already bumped locally).
- Repo: github.com/rishijaishankarjayapriya/kadaimate-ai
  (one-secret workflow; secret already added by Rishi — never ask its
  value, never change/delete it).

## Source snapshot synced

- Polled source mtimes every 60 s from 19:17 IST; sources kept changing
  until 19:20:08 IST, then stable 4 min (confirmed 19:24:41 IST).
- Latest source files (IST): `tech-career-studio/kadaimate/index.html`
  2026-12-22 19:19:52, 208,382 bytes, md5 dc154d09a43d59eba5c80ee8d5bcd40a;
  `sw.js` / `docs/AUTO_PAYMENT_ACCESS.md` / `docs/SETUP_GUIDES.md` same minute.
- `python3 sync_www.py` run as-is (source still single-file; no adaptation
  needed): `www/index.html` 208,773 bytes (+391 = injected Privacy link +
  service-worker unregister guard), md5 46027c9bc01744c5e2ea11e1667b5c50.
  `npx cap sync android` also run locally; android assets
  `public/index.html` md5 matches `www/index.html`.
- Tests: `node tests/audit.mjs` — **61 pass, 0 fail** (was 60; one extra
  inline script). Includes "no fake payment claim" and "no billing dep".

## What is actually in this build (honest)

- Email/password login/signup, **local-only** (account stored on device,
  salted SHA-256 password hash, no backend yet; registered email/phone is
  what payment/access codes tie to). Guest/demo still available.
- Payment auto-verify: exact unique-paise UPI amount to 9047070597@fam,
  customer submits email + UTR (Pending Verification, no unlock), sends
  the structured PAYVERIFY email order record, FamApp alert match
  (exact amount + UTR, ~5-min check) triggers a signed access code by
  email; pasting the code unlocks Live Mode (₹10.xx trial = 24 h).
  This is **not** a payment-gateway webhook and not instant in-app unlock.

## Play release notes (paste into closed Alpha release)

```
What's new in 1.1.0:
• Shop owner login/signup with email + password; your registered email is tied to payment and access codes.
• Faster payment verification: pay the exact UPI amount, submit your UTR, and your access code is emailed automatically after verification — paste it to unlock Live Mode.
• ₹10 1-day Live Mode trial, then demo continues free.
• Fixes and polish across billing, udhaar, stock and AI Brain.
```

## Exact parent steps

1. Push changed files to `kadaimate-ai` repo `main` (workflow file
   `.github/workflows/android-release.yml` **unchanged** — do not touch it).
   Minimum required set (CI runs audit + `npx cap sync android`, so android
   assets regenerate in CI):
   - `www/index.html` (208,773 bytes — large text file; use a push route
     that handles it, do not split)
   - `android/app/build.gradle` (versionCode 2 / versionName 1.1.0)
   - `docs/RELEASE_1.1.0_CLOSED_ALPHA_UPDATE.md` (this file)
   - `docs/ANDROID_RELEASE.md`, `README.md` (version lines updated)
   Optional (already synced locally, CI regenerates): `www/manifest.webmanifest`,
   `www/privacy.html`, `www/icon.svg` (content unchanged by sync),
   `android/app/src/main/assets/public/*`.
   Commit message e.g. "KadaiMate 1.1.0 (code 2): login + payment auto-verify".
2. GitHub → repo → Actions → "Android release AAB (KadaiMate)" →
   Run workflow → branch `main`, version_code **blank** (build.gradle
   already 2). Wait green; audit step must show 61 pass.
3. Tag `v1.1.0` on that commit (Releases → Draft new release → tag
   v1.1.0 → publish) so the tag run attaches `app-release.aab` to the
   GitHub Release (downloadable), or download artifact
   `kadaimate-release-aab` from the main run. Verify AAB sha256 from the
   workflow log matches the downloaded file.
4. Play Console (rishuapp.official@gmail.com) → KadaiMate AI
   (4974819617718984305) → Testing → Closed testing → Alpha track →
   Create new release → upload the AAB → confirm it shows
   **2 (1.1.0)** → paste release notes above → Save → Review release →
   Start rollout to Alpha testers. Do not promote to production
   (12 testers × 14 continuous days still required).
5. Before submitting, re-check Data safety / account declarations:
   app now has account creation (local-only) and collects email/phone
   for payment verification — declarations must match (see Risks).
6. Report to Rishi only when rollout actually started + review status;
   remind testers to update and test login + trial payment flow.

## Risks — read before rollout

- **Play Billing policy (main risk):** Live Mode/trial is a digital
  unlock sold inside the app via UPI, bypassing Google Play Billing.
  Google Play policy generally requires Play Billing for in-app digital
  goods/services; external UPI unlock can draw rejection/removal,
  including in closed testing review. Mitigations to decide with Rishi:
  keep closed Alpha only for now, move paid unlock to Play Billing
  before production, or sell access fully outside the app without
  in-app purchase prompts/links. Do not claim policy compliance.
- **Account deletion:** Play requires apps with account creation to offer
  in-app account deletion + a web deletion request path. Login here is
  local-only; verify deletion/reset path exists and declare it correctly,
  or expect a policy flag at production review.
- **Data safety:** email, phone, UTR/payment records leave the device
  (PAYVERIFY email); privacy policy + Data safety must say so.
- Local-only login: uninstall/device change loses the account; password
  cannot be recovered server-side. Release notes above do not overclaim.
- Never change/delete the repo secret; AAB must be signed with the same
  upload key as v1.0.0 or Play rejects the update.
