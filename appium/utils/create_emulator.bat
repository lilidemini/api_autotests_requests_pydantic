echo "create_emulators"
#adb kill-server
adb devices
echo no | android create avd -f -n ya_emu -t android-19 --abi default/x86 -s "768x1280" --device "Nexus 4" -c 256M
cd %userprofile%/.android/avd/ya_emu.avd

echo hw.gpu.enabled=yes >> config.ini
echo hw.gpu.mode=host >> config.ini
echo vm.heapSize=64t >> config.ini
echo hw.ramSize=1024 >> config.ini
echo 'complete creating emulator'
