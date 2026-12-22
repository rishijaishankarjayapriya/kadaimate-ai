# KadaiMate AI — Play Store preparation (zero cost)

Everything prepared locally. **Nothing uploaded to Play** — signed AAB +
12 testers first (see docs/ANDROID_RELEASE.md, docs/CLOSED_TESTING_PLAN.md).

| Piece | Where | Status |
|---|---|---|
| Web app packaged copy (+privacy link, SW native guard) | `www/` | ✅ |
| Privacy policy page | `www/privacy.html` | ✅ host live before submit |
| Capacitor Android project (SDK 36, min 24, v1.0.0) | `android/` | ✅ scaffold |
| Signing fail-fast + CI AAB workflow | `android/app/build.gradle`, `.github/workflows/` | ✅ one-secret, needs Rishi to add ANDROID_KEYSTORE_PASSWORD |
| Store assets icon/feature/screenshots | `store-assets/` | ✅ previews, real captures before production |
| Listing copy | `docs/PLAY_STORE_LISTING.md` | ✅ |
| Console answers / Data Safety | `docs/PLAY_CONSOLE_ANSWERS.md` | ✅ |
| Full audit (60 checks) | `tests/audit.mjs`, `docs/TEST_AUDIT.txt` | ✅ 60 pass |
| Closed testing plan | `docs/CLOSED_TESTING_PLAN.md` | ✅ recruit 15–20 |

Rebuild after live-app changes: `python3 sync_www.py && node tests/audit.mjs`
Next steps: docs/ONE_SECRET_WORKFLOW_INSTRUCTIONS.md
Package: `com.rishijaishankarjayapriya.kadaimate` · App: KadaiMate AI · Free, no ads, no IAP in v1.
