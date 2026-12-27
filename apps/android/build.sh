# Makes apps/out/android-unsigned.apk. Needs the Android SDK (ANDROID_HOME) and a JDK; GitHub's machines have both.
# Run apps/build_www.py first. For a new APK, raise android:versionCode in AndroidManifest.xml.
# The signing key is never kept here. Sign with: apksigner sign --ks release.jks --ks-pass file:release.pass --out App.apk android-unsigned.apk
set -euo pipefail
cd "$(dirname "$0")"
T=$(ls -d "$ANDROID_HOME"/build-tools/3[4-9]* | sort -V | tail -1); A="$ANDROID_HOME/platforms/android-34/android.jar"
[ -f "$A" ] || yes | "$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" "platforms;android-34" >/dev/null
rm -rf obj; mkdir -p obj/classes ../out
javac -nowarn --release 8 -cp "$A" -d obj/classes $(find src -name '*.java')
"$T/d8" --lib "$A" --min-api 24 --output obj $(find obj/classes -name '*.class')
"$T/aapt" package -f -M AndroidManifest.xml -S res -A ../www -I "$A" -0 arsc -0 woff2 -F obj/a.apk
(cd obj && "$T/aapt" add a.apk classes.dex >/dev/null)
"$T/zipalign" -p -f 4 obj/a.apk ../out/android-unsigned.apk
"$T/aapt" dump badging ../out/android-unsigned.apk | grep -E "^package|sdkV|targetS|permission|launchable"
