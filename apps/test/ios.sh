# Opens the simulator build on an iPhone and an iPad and takes pictures
set -eu
cd "$(dirname "$0")/../out"; mkdir -p pictures; P=io.github.spigotmaster.witchesandwizards
pick() { xcrun simctl list devices available | grep -E "^ +$1" | head -1 | grep -oE '[0-9A-F-]{36}'; }
A=$(pick iPhone); B=$(pick iPad)
xcrun simctl boot "$A"; xcrun simctl boot "$B"
for D in "iphone $A" "ipad $B"; do set -- $D
  xcrun simctl bootstatus "$2" >/dev/null; xcrun simctl install "$2" sim/WitchesAndWizards.app; xcrun simctl launch "$2" $P
done
sleep 45; xcrun simctl io "$A" screenshot pictures/iphone.png; xcrun simctl io "$B" screenshot pictures/ipad.png
for D in "$A" "$B"; do xcrun simctl spawn "$D" launchctl list | grep $P; done
# The start page only writes this after it reached the update site
F=$(xcrun simctl get_app_container "$A" $P data); grep -rlq witches-and-wizards-app "$F/Library" && echo "storage works"
