echo "waiting for emulator stop booting"
sleep 30
emulator -list-avds
adb devices
adb shell settings put global window_animation_scale 0
adb shell settings put global transition_animation_scale 0
adb shell settings put global animator_duration_scale 0