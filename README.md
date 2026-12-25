# Merry Christmas Tree

A glowing, interactive Christmas tree you can take apart with a wave of your hand — and fill with your own photos.

**[Live Demo](https://xxg666131.github.io/merry-christmas-tree/) · [Download APK](https://github.com/xxg666131/merry-christmas-tree/releases/latest/download/MerryChristmasTree-2.1.apk) · [Source Code](https://github.com/xxg666131/merry-christmas-tree)** · [简体中文](README.zh-CN.md)

![Merry Christmas Tree preview](docs/preview.gif)

A falling star lights up a tree made of particles. Open your hand and the tree bursts into a swirling orbit of ornaments, gifts, bells, and your photos; close your fist and it pulls back together. Control it with **hand gestures**, **mouse**, or **touch**.

Two ready-to-use builds:

- **Web — `index.html`**: one self-contained HTML file. Open it directly; hand tracking fetches its runtime and model on first use.
- **Android — `MerryChristmasTree-2.1.apk`** (from [Releases](https://github.com/xxg666131/merry-christmas-tree/releases/latest)): Android 5.0+, gesture runtime and model bundled inside, **fully offline**.

> The icon is an original hand-drawn charcoal Christmas tree by the author, released under MIT. The project is published under the pseudonym **Merry Christmas Tree**; see [PROVENANCE.md](PROVENANCE.md) for signing and authorship details.

## Highlights

- **Cinematic intro** — particles gather into a glowing tree; a falling star triggers a GPU water-ripple across the snow.
- **Tree ↔ Orbit** — stars, gifts, bells, and photos share one orbital center and speed; each element faces the viewer as it passes the front.
- **Proper depth** — photos shrink, sink, and fade behind foreground ornaments on the back half of the orbit, never bleeding through.
- **Hand gestures** (MediaPipe Hand Landmarker) — open palm to reveal, hold to auto-focus, fist to close the swirl back into the tree, pinch to select / restore, two fingers apart to zoom. Live recognition status is shown on screen. Portrait/landscape camera rotation is corrected automatically, and GPU inference falls back to CPU within ~2 seconds when it returns no results on some Android WebViews.
- **Mouse & touch** — hold to scatter particles, drag left/right to spin and find photos, release to return to the tree; click a photo to focus, scroll or click again to restore. Add your own local photos (processed on-device only).
- **Simplified Chinese / English** — toggle with the `🌐 中文 / 🌐 EN` button or the `L` key. Buttons, hints, action feedback, camera/model status, and error messages all switch together and the choice is remembered.
- **Black skeleton camera window** — on phones (portrait and landscape alike), the camera preview is a 104×84 mini window in the top-right corner showing **only a white hand skeleton on pure black**, never the raw camera feed. It stays aligned with screen rotation and collapses on orientation change.
- **Adaptive performance** — frame-rate-independent physics and animation, zero per-frame allocations, automatic pixel-ratio and decoration-density scaling under sustained slow frames, tuned for iPhone 8+ and 2K displays.

## Controls

| Input | Action |
|---|---|
| Open palm | Scatter the tree into an orbiting photo gallery |
| Hold open palm | Auto-focus on the front photo |
| Fist | Pull everything back into the Christmas tree |
| Pinch / two fingers apart | Select or restore / zoom |
| Mouse hold + drag | Scatter and spin; release to return to the tree |
| Click photo / scroll | Focus or zoom / restore |
| `L` key | Switch between 简体中文 and English |

## Quick start

**Web** — open [Live Demo](https://xxg666131.github.io/merry-christmas-tree/) in your browser, or run locally:

```bash
python -m http.server 8080
# open http://localhost:8080/
```

Browsers only grant camera access on `https` or `localhost`. Click **✋ Hand Control** and allow camera access; the first run loads the MediaPipe runtime (jsDelivr → unpkg → npmmirror fallback) and the hand model (~8 MB), then caches them. No camera? Click **🖱 Mouse Mode** instead.

**Android** — download [`MerryChristmasTree-2.1.apk`](https://github.com/xxg666131/merry-christmas-tree/releases/latest/download/MerryChristmasTree-2.1.apk) (v2.1, versionCode 12; Android 5.0 / API 21+, targetSdk 33; signed v1+v2+v3 with certificate subject `CN=Merry Christmas Tree`, fingerprint in [PROVENANCE.md](PROVENANCE.md)). The app appears as **Merry Christmas**; tap **✋ 手势控制 / Hand Control** to load the bundled offline model. It installs right over v2.0 — same signing key.

### Build the APK yourself

Requirements: JDK 17+ (`javac` / `java` / `keytool`) and Android SDK Build-Tools (`aapt2`, `zipalign`, `lib/d8.jar`, `lib/apksigner.jar`) plus Platform 33 (`android.jar`). The script auto-detects `JAVA_HOME` / `ANDROID_HOME` / `ANDROID_SDK_ROOT`, or accepts `JDK_BIN`, `BUILD_TOOLS_DIR`, `ANDROID_JAR`.

```bash
python android/fetch_mediapipe.py       # one-time: download offline gesture runtime + model (~27 MB)
python android/make_apk_html.py         # generate the offline in-APK page from index.html
python android/build_apk.py --init-key  # first time only: create local signing key in android/keys/ (gitignored; back it up)
python android/build_apk.py             # produces dist/MerryChristmasTree-2.1.apk

# bump version when releasing; the same signing key is required for existing users to upgrade
python android/build_apk.py --version-code 13 --version-name 2.2
```

Signing credentials are read from `KS_PATH` / `KS_PASS` / `KS_ALIAS` / `KEY_PASS`, or `android/keys/keystore.properties`. For offline environments, `MEDIAPIPE_TGZ` and `MEDIAPIPE_MODEL` in `fetch_mediapipe.py` accept local copies. Intermediate build files live in `android/build/` and can be deleted anytime.

## Changelog

- **v2.1** (2026-12-25) — Added **Simplified Chinese / English** language switching (dock button or `L` key); all prompts, action feedback, status readouts, and error messages follow the selected language, which is saved locally. Same signing key as v2.0.
- **v2.0** (2026-12-25) — Android camera window switched to a **white hand skeleton on pure black** instead of the raw feed; skeleton aligns with portrait/landscape rotation; GPU → CPU inference fallback.
- **v1.8** (2026-12-25) — First public release.

## Project layout

```
.
├─ index.html                             Web app (single file, embeds three.js r158 + Great Vibes subset)
├─ docs/preview.gif                       Short animated preview
├─ dist/
│  ├─ MerryChristmasTree-2.1.apk          Android package (published as a Release asset)
│  └─ SHA256SUMS.txt                      APK SHA-256 checksum
├─ android/
│  ├─ AndroidManifest.xml
│  ├─ src/com/xmas/tree/MainActivity.java Full-screen WebView host (local https interception for assets)
│  ├─ res/                                Hand-drawn launcher icon + app name
│  ├─ assets/www/                         Offline in-APK page + licenses
│  ├─ make_apk_html.py                    Converts index.html into the offline page
│  ├─ fetch_mediapipe.py                  Downloads offline MediaPipe runtime + hand model (~27 MB)
│  └─ build_apk.py                        CLI APK builder (javac + d8 + aapt2 + zipalign + apksigner)
├─ release-cert.pem                       Public signing certificate (CN=Merry Christmas Tree only)
├─ PROVENANCE.md                          Authorship statement, file hashes, verification steps
├─ licenses/                              Third-party license texts (three.js / MediaPipe / OFL)
├─ THIRD_PARTY_NOTICES.md                 Third-party components and notices
├─ LICENSE                                MIT
└─ .gitignore
```

## Privacy

- Camera frames stay in browser/WebView memory for hand-landmark inference only — **never uploaded, recorded, or stored**. There is no backend, analytics, or tracking.
- Photos you add are read via the local file picker, compressed on-device, and used directly as WebGL textures. They never leave your device and are cleared on refresh. Only add photos you have the right to use.
- The web version's only external requests are the MediaPipe runtime CDN (jsDelivr / unpkg / npmmirror) and the hand model (storage.googleapis.com). The Android version intercepts all page loads from local assets and works **fully in airplane mode** (`INTERNET` is kept in `AndroidManifest.xml` for the standard WebView shell configuration; the page itself makes no external requests).

## Compatibility & known limitations

- Verified on desktop Chromium-based browsers (including headless and mobile viewport emulation) and in Android WebView (`minSdk 21`; a recent system WebView with WebGL2 / WebAssembly is recommended).
- Not tested on physical iPhone hardware; iOS Safari camera permissions, touch handling, and performance may differ.
- Web hand tracking depends on the CDNs above; if unreachable, the rest of the experience still works with mouse or touch, or use the offline Android build.
- Adaptive quality scaling prioritizes frame rate: pixel ratio and ornament density drop under sustained slow frames and recover when load eases.

## Author & provenance

- **Author**: Merry Christmas Tree (pseudonym; no real identity is included or required).
- **Release signing**: `release-cert.pem`, subject `CN=Merry Christmas Tree`; the APK is signed with the matching key. Verify with `keytool -printcert -jarfile dist/MerryChristmasTree-2.1.apk`.
- **Why this proves continuity**: only the holder of the private key can sign future releases with the same certificate, so a matching fingerprint on subsequent releases identifies the same publisher. See [PROVENANCE.md](PROVENANCE.md) for the full statement, hashes, and the limits of anonymous attribution.

## License & credits

- Original code, page, and hand-drawn icon are released under [MIT](LICENSE).
- Third-party components and licenses are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md): three.js (MIT), MediaPipe Tasks Vision & Hand Landmarker model (Apache-2.0), Great Vibes font (SIL OFL 1.1). Thanks to their authors.
