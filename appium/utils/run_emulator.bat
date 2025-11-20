echo 'run emulator'
adb devices
mksdcard -l sdcard 256M sdcard.img
#emulator -avd ya_emu -no-window -sdcard sdcard.img -qemu -m 2047 -enable-kvm  &
emulator -avd ya_emu -sdcard sdcard.img -memory 768 &