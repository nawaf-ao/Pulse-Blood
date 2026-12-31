# Testing

```sh
blood check --all-errors
blood test
```

The tests need no network, no devices and no settings. They cover the readings, parsers, layouts, permissions, moving of old settings, alerts, the release check and Setup's file handling.

By hand, in a folder of its own:

```sh
build/PulseBlood.exe --home C:\some\test\folder
build/PulseBlood.exe --readings
```

`--home` keeps the settings apart, but only one copy can run at a time. A second, sleeping process of the same program is normal: it starts Pulse Blood again after a crash. `--readings` prints the local readings, to compare them with Task Manager.

## Making the packages

The release tool is a Blood program too.

```sh
cd tools/release
blood build make.main -o build/make.exe
cd ../..
blood build pulse.main -o build/PulseBlood.exe
tools/release/build/make.exe icon  build/pulse.ico
tools/release/build/make.exe stamp build/PulseBlood.exe build/pulse.ico 0.9.0-rc.1
tools/release/build/make.exe pack  . build/PulseBlood.exe 0.9.0-rc.1 build/release
```

This makes Setup, Portable, Source and `SHA256SUMS`. Setup is the same file as the program: its name tells it to install. Two builds can differ, so test and publish the very same files. The pictures come from `--demo`; `make shot`, `film`, `card` and `poster` create them. `PulseBlood.exe --icons <file>` writes the tray icons and `make tray` turns them into the pictures of the taskbar.

Setup was tested in an offline Windows Sandbox (Windows 11, a new standard user): install, update while running, the earlier version back, repair, remove, and Portable. Do that again for every release: a PC with development tools hides missing files.

Not tested yet: several days without a restart, real sleep and wake, unplugging a monitor, AMD and Intel graphics, a full-screen game, high contrast.
