# Vibe Android

A dark, Instagram-inspired social app UI prototype focused on hairstyle inspiration and AI hairstyle previews.

## Open the project
1. Install Android Studio (current stable release).
2. Open this folder in Android Studio.
3. Let Gradle sync complete.
4. Run the `app` configuration on an Android emulator or device.

## What's included
- Compose dark theme and bottom navigation
- Home feed with sample inspiration posts
- Story-style row and Explore screen
- Photo picker in AI Hair Studio
- Hairstyle preset selection
- UI status states for the generation flow

## Important: AI generation and production services
This starter project does **not** yet perform real AI image generation. The Generate button is intentionally honest about that. To enable it, connect a secure backend endpoint that accepts an uploaded image and selected hairstyle, calls an image-editing model, and returns a generated image URL or file. Keep provider API keys on the server; never put secret keys in the Android app.

For a real social network, add Firebase Authentication, Firestore, and Cloud Storage (or an equivalent backend) for accounts, posts, comments, follows, likes, and uploads. Configure Firebase using your own project and `google-services.json` before enabling those services.

## Suggested next milestones
1. Add Firebase sign-in and user profiles.
2. Add secure photo upload and real AI transformation backend.
3. Save generated previews and allow users to share them.
4. Add feed APIs, likes, comments, follows, reporting, and moderation.
5. Add tests, privacy policy, and release signing before publishing.

## Privacy and safety
Use photos only with permission. Provide deletion controls and clear consent before sending a photo to an AI service. Avoid uploading sensitive images.


## AI integration scaffold (new)
- Retrofit multipart client contract for uploading a portrait and selected style.
- FastAPI backend endpoint with file/type/size/style validation.
- Provider integration intentionally remains a server-side TODO; configure an image-editing provider before real transformations work.


## Vibe AI Studio: eight supported style choices
- Long straight hair
- Short hair
- Curtain bangs
- Wavy hair
- Hair color change
- Curly hair
- Bob cut
- Layered haircut

The Android screen now calls the multipart backend endpoint and displays the returned
`imageUrl`. Before it can produce real results, replace `YOUR_BACKEND_DOMAIN` in
`HairAiRepository.kt` with your deployed HTTPS API host and implement the
`transform_with_provider()` function in `backend/main.py`. The current backend
returns HTTP 503 until that provider function is implemented.

- Added hairstyle presets: long straight, short, curtain bangs, wavy, hair color change, curly, bob, layered, and asymmetrical cut.
