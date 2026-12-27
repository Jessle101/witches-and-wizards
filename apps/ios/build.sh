# Makes the iPhone and iPad app on a Mac with Xcode. Run apps/build_www.py first.
#   build.sh            apps/out/Witches-and-Wizards.ipa, not signed: the player's sideloading app signs it
#   build.sh simulator  apps/out/sim/WitchesAndWizards.app, to test in the simulator
set -euo pipefail
cd "$(dirname "$0")"
if [ "${1:-}" = simulator ]; then SDK=iphonesimulator; TARGET="$(uname -m)-apple-ios15.0-simulator"; P=iPhoneSimulator; D=../out/sim
else SDK=iphoneos; TARGET=arm64-apple-ios15.0; P=iPhoneOS; D=../out/Payload; fi
APP="$D/WitchesAndWizards.app"; rm -rf "$D" obj; mkdir -p "$APP" obj/Assets.xcassets/AppIcon.appiconset
xcrun -sdk $SDK swiftc -O -target "$TARGET" main.swift -o "$APP/WitchesAndWizards"
# App icons can't be see-through, so the logo goes on the game's dark colour
xcrun swift icon.swift ../icon.png obj/Assets.xcassets/AppIcon.appiconset/icon.png
echo '{"images":[{"idiom":"universal","platform":"ios","size":"1024x1024","filename":"icon.png"}],"info":{"author":"xcode","version":1}}' > obj/Assets.xcassets/AppIcon.appiconset/Contents.json
echo '{"info":{"author":"xcode","version":1}}' > obj/Assets.xcassets/Contents.json
xcrun actool obj/Assets.xcassets --compile "$APP" --platform $SDK --minimum-deployment-target 15.0 --app-icon AppIcon --target-device iphone --target-device ipad --output-partial-info-plist obj/icon.plist >/dev/null
cp Info.plist "$APP/Info.plist"
/usr/libexec/PlistBuddy -c "Merge obj/icon.plist" -c "Add :CFBundleSupportedPlatforms array" -c "Add :CFBundleSupportedPlatforms:0 string $P" "$APP/Info.plist"
cp -R ../www "$APP/www"
if [ $SDK = iphoneos ]; then (cd ../out && rm -f Witches-and-Wizards.ipa && zip -qr Witches-and-Wizards.ipa Payload && rm -rf Payload && ls -l Witches-and-Wizards.ipa); else codesign -s - "$APP"; fi
