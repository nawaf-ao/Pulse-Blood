# Guide

## Demo mode

Close any running Pulse Blood board, then open PowerShell in the extracted Portable folder.

```powershell
.\PulseBlood.exe --demo
```

To start with another look, use `.\PulseBlood.exe --demo --theme Onyx`. Try Blood, Glass, Frost, Carbon, Afterglow, Pure, Ambient or Minimal as well. A demo runs in memory with invented readings. It cannot open a profile, test connections or save changes. Combining `--demo` with `--home` or another command returns an error.

Exit the demo from its tray menu before starting your regular board.

[Overview](README.md) · [Privacy](PRIVACY.md)

## The board

- Drag any card to move the board. <kbd>Ctrl</kbd> + wheel resizes it.
- Rest the pointer on a card for a second to see more, such as its average and peak. Click it for a small pop-up with details; **More** opens them in a window with a longer time span. A click elsewhere or <kbd>Esc</kbd> closes the pop-up. Right-click it for its settings and design, and for everything else.
- <kbd>Shift</kbd> + drag a card onto another to change the order.
- <kbd>Alt</kbd> + click a meter to see its last minute in place. Do it again to go back.
- The icons beside the clock have the same menu. It works even when the cards let clicks through.

**Settings → Layout** has Classic, Bento, Dock and Focus. *Move cards independently* gives every card its own place, size, theme and transparency.

**Settings → Look** has nine themes, six meter designs, accent colors, transparency, corners and fonts. *Match all cards to this theme* removes the exceptions. In the Blood theme, white means the reading is very high, because red is already the normal color.

**Settings → Alerts** has the limits for CPU, memory, video memory, drives, disks, the network and your plans. Alerts wait while a full-screen program is open.

**Settings → Data** can keep a 24-hour history and transfer totals. Both are off at first and stay on this PC.

**Settings → Program** has four profiles, saving and opening a layout file, the icons beside the clock, fewer readings during full-screen games, starting with Windows, and the list of problems. A layout file holds no connections, addresses or history, and opening one never turns a connection on.

## Icons beside the clock

![Six round icons and the red drop on a taskbar](media/tray.png)

**Settings → Program → Icons beside the clock** turns on CPU, memory, network, GPU, video memory and drives, one by one. Their rings and numbers follow the readings. Rest the pointer on one for the exact reading, click it for its details, right-click it for the menu.

- To use only the tray, right-click any of the icons and turn off *Show the cards*. The same line brings them back.
- The red drop steps aside while one of the six is on. *Keep the red drop beside them* brings it back, and without any of the six it is always there.
- *Only the drop* hides the six. A click on the drop then opens the **System overview** instead of the settings. The menu has the overview too.
- Windows often puts new icons behind the small arrow. Drag them out, or use **Windows Settings → Personalization → Taskbar → Other system tray icons**.

## Details

- **CPU and memory:** the busiest programs, every logical processor, the page file and how long Windows has been running.
- **Network:** your local address, totals, and *Programs using the network*. Windows usually does not count traffic per program; then it says so, and *Open Resource Monitor* shows it.
- **Drives:** speeds, activity and free space. *Sort by activity* puts the busiest first, *Pin* keeps a drive on top.
- **Plan usage:** each limit over its five hours or seven days, once a few readings are there. Turn on the history in **Settings → Data** to keep them.
- **Top processes** can be sorted by CPU, memory, GPU or data moved, in **Settings → Cards**. Data moved is everything a program reads and writes, not only on disks. Sorting by GPU costs a little more processor time.

## Connections

Open **Settings → Connections**. **Test** asks once and shows the answer, even while the connection is off.

![The Connections page with a NAS from the demo](media/connections.png)

| Connection | What it needs |
| --- | --- |
| Computers and NAS | SSH with your own key. See below. |
| Ollama | Ollama running on this PC. A loaded model can be idle. |
| ChatGPT | The Codex client installed with npm and signed in. |
| Claude | Claude Code, signed in. It is tested before it turns on. An old client could use a model turn to answer; if that ever happens, the checks stop until you test again. |
| Weather | A city, or your permission to guess it from your internet address. |
| Public IP | Nothing. A VPN changes the answer. |

## A computer or NAS

1. Turn on SSH on the other device and use an account that can only read. Windows devices need OpenSSH Server, Macs need Remote Login.
2. In a terminal on this PC, connect once with `ssh user@host`. Compare the fingerprint with the device's own before you accept it. It has to work with your default key and without a password.
3. In **Settings → Connections** choose a slot and fill in the host, user name and port. Leave the system on *Automatic* unless it is recognized wrongly.
4. For the volumes, use `/` or an exact mount point such as `/volume1`. For Windows, choose *Windows* to use letters such as `C:`.
5. Choose **Overview** for CPU, memory and disk, or **Storage** for two volumes and the CPU temperature. Press **Test**, then **Save this device**.

Passwords, SSH aliases and accepting unknown keys are not supported on purpose. Network speeds appear after the second reading.

## Check a download

Save `SHA256SUMS` from the same release beside your download. In PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\PulseBlood-0.9.0-rc.1-Setup.exe
```

All 64 characters have to match the line in the list. If you already run Pulse Blood, **Settings → Program → Check a downloaded release** compares them for you. It downloads and opens nothing.

A match means the file is complete and unchanged compared with that list. It does not prove who made it.

## Updates and removal

**Update:** run the newer Setup. It asks the running program to save and close, and keeps the version before it. Run Setup again and choose *Put the earlier version back* to return. For Portable, close the program and replace the folder.

**Repair:** run the same Setup again.

**Remove:** Windows **Settings → Apps → Installed apps → Pulse Blood**. For Portable, turn off *Start when I sign in*, close the program and delete the folder.

Your settings stay in `%LOCALAPPDATA%\PulseBlood`. Delete that folder if you do not want them. Setup and Portable use the same settings, and only one copy can run at a time.

## When something is wrong

| What you see | What to try |
| --- | --- |
| A dash instead of a number | The driver or device does not report it. |
| No CPU temperature | Start LibreHardwareMonitor or OpenHardwareMonitor. |
| A device stays unreachable | Run `ssh` in a terminal. It has to connect without any question. |
| Claude is paused | Update Claude Code, then press **Test** on the Connections page. |
| It started again by itself | It had hit an error and restarted once. The reason is in **Settings → Program**, in the list of problems. If it happens again within ten minutes, it stays closed and tells you. |
| "Saved connections could not be opened" | The encrypted file is damaged or belongs to another Windows account. Set up the connections again. |
| The board does not react | Turn off *Let clicks pass through* in the menu of any icon beside the clock. |
