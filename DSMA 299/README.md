# Nepal PM Election EVM Simulator

This repository contains a Python command-line EVM simulator and a mobile-friendly Kivy app.

## Files
- `evm_simulator.py` - original terminal-based election simulator
- `evm_core.py` - shared election logic module
- `evm_mobile.py` - Kivy mobile UI for voting, results, vote log, and admin actions
- `requirements.txt` - Python dependency list

## Run the mobile app
1. Install dependencies:
   ```bash
   python3 -m pip install -r requirements.txt
   ```
2. Launch the app:
   ```bash
   python3 evm_mobile.py
   ```

## Packaging to mobile

### Android
- Recommended: use `Buildozer` on Linux to build an Android APK.
- The app entry point is `evm_mobile.py`.
- See `https://buildozer.readthedocs.io/` for setup instructions.

### iOS
- Use `kivy-ios` and Xcode to package the app for iOS devices.
- See `https://kivy.org/doc/stable/guide/ios.html` for details.

## Notes
- The mobile app stores logs in the app's local data directory.
- The same election rules remain in the shared core module.
