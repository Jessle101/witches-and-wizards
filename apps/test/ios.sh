# Opens the simulator build on an iPhone, then on an iPad, and takes pictures. One at a time: both together are too much for GitHub's Macs.
set -eu
cd "$(dirname "$0")/../out"; mkdir -p pictures; P=io.github.spigotmaster.witchesandwizards
pick() { xcrun simctl list devices available | grep -E "^ +$1" | head -1 | grep -oE '[0-9A-F-]{36}'; }
for N in iPhone iPad; do
  D=$(pick $N); echo "$(date +%T) starting $N"; xcrun simctl bootstatus "$D" -b >/dev/null
  echo "$(date +%T) $N is on"; xcrun simctl install "$D" sim/WitchesAndWizards.app; xcrun simctl launch "$D" $P
  sleep 15; xcrun simctl io "$D" screenshot "pictures/$N-15s.png"; sleep 25; xcrun simctl io "$D" screenshot "pictures/$N.png"
  xcrun simctl spawn "$D" launchctl list | grep $P
  grep -rlq witches-and-wizards-app "$(xcrun simctl get_app_container "$D" $P data)/Library" && echo "storage works"
  xcrun simctl shutdown "$D"
done
