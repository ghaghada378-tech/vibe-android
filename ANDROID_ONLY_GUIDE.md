# Build Vibe using only an Android phone

1. Download and unzip this project on your phone.
2. Create/sign in to a GitHub account in Chrome.
3. In GitHub, create a repository named `vibe-android`.
4. Upload the unzipped project files and folders to the repository root (GitHub's web upload supports multiple files; preserve folder paths).
5. In repository Settings → Pages, choose **GitHub Actions** as the build and deployment source.
6. Open Actions → **Publish Vibe web preview** → Run workflow. After it completes, the deployed page URL appears in the workflow summary. This is a web UI preview, not the native Android app.
7. Open Actions → **Build Vibe Android APK** → Run workflow. When complete, open the run, scroll to Artifacts, and download `Vibe-debug-apk`. Extract `app-debug.apk` and tap it to install. Android may ask you to allow installs from the browser/files app; only install your own build.
8. Every push to `main` will trigger both workflows.

Important:
- The APK is a debug build for testing, not a Play Store release.
- Real AI transformations are not live until the FastAPI backend is deployed and `transform_with_provider()` is implemented with an image-editing provider.
- Do not put AI API keys in GitHub source or the Android app. Use server-side secrets.
- This source project has no Gradle wrapper; the included GitHub Actions workflow installs Gradle 8.9 on the build runner.
