echo "kill_emulators"
adb devices


#for ((PORT=5554; PORT<=5584; PORT+=2)); do
#    echo killing emulator-$PORT...
#    pause
#    adb -s emulator-$PORT emu kill
#done

adb emu kill
adb devices