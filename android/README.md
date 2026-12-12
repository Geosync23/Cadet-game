# Starship Cadet, the Android app

A thin shell around the game: the whole game (and its 3D library) is packed inside, shown full screen, working offline.
The game file itself is not changed.

## Build
1. Android SDK (command-line tools, platforms;android-35, build-tools;35.0.0) from dl.google.com; write its path to
   `android/local.properties` as `sdk.dir=...`. Java 17 or newer, Gradle 8.11 or newer.
2. three.js r128's `three.min.js` (npm three@0.128.0, build/three.min.js) at `android/three.min.js` (not in git).
3. `python3 android/make_assets.py starship-cadet.html android/three.min.js` packs the game into the app.
4. `cd android && gradle assembleRelease -PgameVersion=0.99.95-review -PgameCode=9995`
   (gameCode must go up with every release, or the phone refuses the update).
5. The app file: `android/app/build/outputs/apk/release/app-release.apk`.

## The signing key
The key is NOT in this repository (which is public). It lives in the private repository Geosync23/cadet-game-keys:
copy its `starship-cadet.jks` and `keystore.properties` into `android/` before building (.gitignore keeps them out of
git here). Every update must be signed with the same key, or the phone refuses to install it over the old one (the
player would have to uninstall, which deletes the save). Without the key the build still works but is unsigned.
An older key (certificate 71ffc28a...) was committed here by mistake on 2026-12-11 and is retired: never use it.
The 0.99.94-review test APK in release/ was signed with that old key.

## What the shell does (MainActivity.java)
- Serves the packed files at https://appassets.androidplatform.net/ so saves have a stable home (the WebView's storage).
- Full screen, screen kept on, Back sends the app to the background rather than closing it.
- "Load a save file" opens the phone's file picker; "Download my save" opens the phone's "save as" (make_assets.py adds
  a few lines to the app's copy of the page for this).

## Checked (2026-12-11, lead 53)
Signed APK builds (app.starshipcadet, Android 7.0 and up); the packed page runs at phone size with every outside
request blocked (3D library loads from the app, new game, HUD, save written, no errors); a download is handed to the
bridge. Not checked: a real phone or emulator (none in the build container).
