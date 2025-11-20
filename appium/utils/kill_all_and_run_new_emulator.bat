call test_utils/emulator/kill_emulators.bat
call test_utils/emulator/delete_emulator.bat
START /B CMD /C CALL "test_utils/emulator/create_emulator.bat"
sleep 10
START /B CMD /C CALL "test_utils/emulator/run_emulator.bat"
call test_utils/emulator/wait_for_emulator.bat