# Installs the APK on a running emulator with a throwaway key, opens it and takes pictures
set -eu
cd "$(dirname "$0")/../out"; mkdir -p pictures
T=$(ls -d "$ANDROID_HOME"/build-tools/3[4-9]* | sort -V | tail -1); P=io.github.spigotmaster.witchesandwizards
rm -f test.jks; keytool -genkeypair -keystore test.jks -storepass testing -alias t -keyalg RSA -dname CN=test -validity 9 2>/dev/null
"$T/apksigner" sign --ks test.jks --ks-pass pass:testing --out test.apk android-unsigned.apk
adb install -r test.apk; adb shell settings put secure immersive_mode_confirmations confirmed
shot() { adb exec-out screencap -p > "pictures/android-$1.png"; }
adb shell am start -W -n $P/.MainActivity; sleep 25; shot game
SIZE=$(adb shell wm size | grep -o '[0-9]*x[0-9]*' | tail -1); W=${SIZE%x*}; H=${SIZE#*x}
# since v85 the apps open on the login page
adb shell pidof $P
adb shell input tap $((W/2)) $((H*45/100)); sleep 5; adb shell input text hello; sleep 2; shot keyboard; adb shell pidof $P || echo "gone after typing"
adb shell am force-stop $P; adb shell svc wifi disable; adb shell svc data disable; sleep 3
adb shell am start -W -n $P/.MainActivity; sleep 7; shot offline; adb shell pidof $P || echo "gone while offline: look for the reason below"
adb logcat -d -b main,crash,system | grep -E "chromium|AndroidRuntime|DEBUG  |FATAL|$P" | tail -60 || true
# Google's own services on the emulator can crash offline and close every app that shows web pages, so a later exit is not checked
