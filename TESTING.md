# Testing Pulse Blood

## Verify a clean Windows build

Use Windows x64 with [Blood 0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26), [LLVM 22.1.8](https://github.com/llvm/llvm-project/releases/tag/llvmorg-22.1.8), Visual Studio C++ Build Tools and Python 3.11 or later. Put the Blood and LLVM bin folders on PATH. Point `BLOOD_CC` at the LLVM clang.exe. See the [manual Windows workflow](.github/workflows/windows.yml) for the exact versions and SHA-256 digests.

Run this from a clean checkout or the extracted Source archive.

```powershell
python -IB tools/verify.py
```

The script checks Git blob IDs when a checkout is available. For a Source archive, check the download against `SHA256SUMS` before extraction. Keep private files out of the tree. The verifier fetches the locked packages into a temporary copy, rejects lockfile drift, then checks, tests and builds the app and release tool offline. It checks demo argument conflicts, synthetic icon generation, unexpected files and exact package contents. It deletes the temporary copy on exit.

The GitHub workflow runs only on manual request. It has read access to the repository, does not retain checkout credentials and uploads nothing.

## Day-to-day tests

```sh
blood pkg fetch
blood check --offline --all-errors
blood test --offline
```

The tests use invented readings and need no devices or saved settings. For a visual check with synthetic data, use [demo mode](GUIDE.md#demo-mode). For live readings only, use a separate folder on a disposable machine.

```powershell
.\build\PulseBlood.exe --home C:\some\test\folder
.\build\PulseBlood.exe --readings
```

`--home` keeps the settings apart, but only one copy can run at a time. A second, sleeping process of the same program is normal: it starts Pulse Blood again after a crash. `--readings` prints the local readings, to compare them with Task Manager.

## Making the packages

Run from the clean Source tree with empty build directories. The package command requires exactly the reviewed input paths listed in `approved()` in `tools/release/main.blood`. An extra document, link or missing image stops packaging. The path check alone cannot detect an edited file. Use the verifier on the release commit and compare the Source contents before distributing anything.

```sh
blood pkg fetch
cd tools/release
blood pkg fetch
blood build make.main -o build/make.exe
cd ../..
blood build pulse.main -o build/PulseBlood.exe
tools/release/build/make.exe icon  build/pulse.ico
tools/release/build/make.exe stamp build/PulseBlood.exe build/pulse.ico 0.9.0-rc.1
tools/release/build/make.exe pack  . build/PulseBlood.exe 0.9.0-rc.1 build/release
```

This makes Setup, Portable, Source and `SHA256SUMS`. Setup is the same file as the program: its name tells it to install. Two builds can differ, so test and publish the very same files. The pictures come from `--demo`; `make shot`, `film`, `card` and `poster` create them. `PulseBlood.exe --icons <file>` writes the tray icons and `make tray` turns them into the pictures of the taskbar.

An earlier candidate was tested in an offline Windows Sandbox (Windows 11, a new standard user): install, update while running, the earlier version back, repair, remove, and Portable. Do that again for every release: a PC with development tools hides missing files.

Not tested yet: several days without a restart, real sleep and wake, unplugging a monitor, AMD and Intel graphics, a full-screen game, high contrast.
