# Pulse Blood

[![Written in Blood](https://img.shields.io/badge/Written%20in-Blood-B4233C?style=for-the-badge&labelColor=32151D)](https://github.com/anomalyco/blood)

Created and maintained by [@nawaf-ao](https://github.com/nawaf-ao).

![A Windows desktop monitor rewritten in Blood](media/masthead.png)

**Pulse Blood is an experimental Windows desktop monitor written in [Blood](https://github.com/anomalyco/blood).** Watch CPU, memory, GPU and network activity on your desktop or in six live taskbar icons. Optional cards show a NAS, AI workloads and ChatGPT and Claude usage limits.

We rewrote [Nyx Pulse](../../../Nyx-Pulse) to see how Blood handles a real Windows app. Could it draw smooth graphs, call hardware drivers, survive a crash and install on a clean PC? Our first build failed the clean Windows test.

[Try the demo](#get-it) · [See the widgets](#the-tool) · [Benchmarks](#benchmark) · [What worked](#advantages) · [Trade-offs](#disadvantages) · [Limits](#what-we-could-not-do) · [Build it](#build-it)

## Benchmark

**The Blood board used less CPU time, but took more memory and started a little later.** These are historical measurements of two different implementations. Both boards ran together on one PC with six cards, the same theme and the same size.

| | Pulse Blood | Nyx Pulse (C#) | Better |
| --- | ---: | ---: | --- |
| Processor, charts once a second | about 0.4% | about 2.9% | **Blood** |
| Processor, smooth charts | about 2.3% | about 8.2% | **Blood** |
| Graphics card, smooth charts | 2.2% | 2.0% | about even |
| Memory | 185 MB | 129 MB | **C#** |
| Start until the board is visible | 0.81 s | 0.70 s | **C#** |
| Building after a one-line change | 4.7 s | 0.7 s for everything | **C#** |

CPU percentages refer to one core. The drawing toolkits and runtimes differ, so this comparison cannot isolate the effect of the language.

**We also ran seven standalone tasks again.** All implementations returned the same answers on shared tasks. Blood and .NET Framework C# finished the planetary simulation within 3 ms of each other. The largest gap came from building and traversing trees, where the runtimes manage memory differently.

[Read the measurements and limitations](BENCHMARKS.md) · [Inspect the three timed runs](tools/bench/results.csv) · [Repeat the benchmarks](BENCHMARKS.md#try-it-yourself)

## Advantages

- **Little work while idle.** The one-second charts averaged 0.36% of one core in the original comparison.
- **Mistakes are caught early.** We tried ten classic ones. Blood refused eight before the program ran and stopped the other two while it ran. The messages usually say how to fix them.
- **Testing is quick.** In an earlier build, after a one-line change, 7 of 109 tests ran again and the rest were skipped. A check took about half a second.
- **It can talk to Windows directly.** No C code was needed.
- **One program file.** With one fix, described below, it needs nothing else.

## Disadvantages

- **Building is slow.** The first check took 100 seconds, the first build another 18.
- **More memory** than the C# program, and a slightly slower start.
- **A serious error ends the program at once.** None of its own code can run after that, not even to start again.
- **It did not start on a clean Windows.** The first build expected Microsoft's `VCRUNTIME140.dll`, which was missing from our test machine. Two library names in [package.blood](package.blood) fixed it.
- **The window toolkit is young.** Tray icons and notifications are missing on Windows, and several windows at once cost too much.
- **Blood is still in pre-alpha.** Two newer versions appeared within three days of ours. Any of them may break older code.

**Our verdict:** a good choice for an experiment or a small tool. Something many people depend on should wait until the language settles down.

## What we could not do

| We wanted | Why not | What Pulse Blood does |
| --- | --- | --- |
| A window for each free card | With two or more windows, Blood [wakes up about 55 times a second](https://github.com/anomalyco/blood/issues/3632) | All free cards share one see-through window |
| Live blur of what is behind a card | Blood refuses glass on a window without a frame | Frost and Glass blur the wallpaper |
| Recover from a crash inside the program | Nothing of its own runs after a serious error | A second, sleeping copy starts it again |

We also took a shortcut in some places and ask tools that come with Windows: PowerShell for the list of disks and for sensors, `curl` for the web, `reg` for the start entry and `ssh` for other computers.

**Not tested yet:** several days without a restart, real sleep and wake, AMD and Intel graphics, and the warning Windows may show for a downloaded, unsigned program.

## What we built from scratch

Blood had no ready part for these, or none that fitted:

- **The icons beside the clock**, their menu and the notifications. Windows calls a Blood function directly.
- **Access to Windows.** 116 Windows functions are declared in Blood, without any C in between.
- **NVIDIA readings**, straight from the driver's own library.
- **The board.** Dials, rings, graphs, the clock and the liquid that fills each meter, with free cards, snapping, and clicks that pass between the cards.
- **The pop-ups** that open beside the pointer.
- **The crash guard** that starts the program again once.
- **Setup.** It installs, updates, goes back and removes, and writes the Start menu shortcut byte by byte.
- **The release tool.** It makes the program icon, the version details, the packages and the animations on this page, and searches the files for private words.

Windows itself encrypts the saved connections. Pulse Blood calls it from Blood.

## The tool

Pulse Blood has its own executable, settings and connections. You can try it without installing or replacing the original app.

![The Blood theme: meters fill with red as the load rises, next to network graphs, drives, a NAS, local AI models and ChatGPT and Claude limits. All readings are invented.](media/pulse.gif)

<p align="center"><sub>The Blood theme with invented readings. Each meter fills up to its value.</sub></p>

### Get it

**0.9.0-rc.1** · Windows 10 or 11, x64 · nothing else to install · [MIT](LICENSE)

| Choose | What you get |
| --- | --- |
| **Setup** | Installs for your Windows account. You get a Start menu entry and one in Installed apps. No administrator needed. |
| **Portable** | Extract the ZIP to a folder and open `PulseBlood.exe`. |

> **Unsigned preview.** Windows may warn you about it or block it. [Check your download](GUIDE.md#check-a-download) against `SHA256SUMS` first. If the numbers differ, or you do not know where the file came from, stop.

**Try it without connecting anything.** Extract Portable, open PowerShell in the folder containing the executable and run `.\PulseBlood.exe --demo`. Right-click any card or tray icon for the menu. [Try a different theme](GUIDE.md#demo-mode) or [review what stays local](PRIVACY.md).

### AI widgets

![Limits of ChatGPT and Claude as four gauges, two loaded local models, GPU memory and power, and a NAS. All readings are invented.](media/ai.png)

**Plan usage** shows how much of your ChatGPT and Claude limits is used and when each one resets. It can warn you at 80%, 95% and at the limit. It reads them through the Codex and Claude Code clients you are already signed in to, and never asks for a password.

**AI workloads** shows GPU memory and power, and the programs that compute on the graphics card. With your permission it also lists the models Ollama has loaded.

### Beside the clock

Prefer an empty desktop? Up to six live icons fit beside the Windows clock: CPU, memory, network, GPU, video memory and drives. The ring fills with the reading, in the colors of your theme.

![The red drop and six round icons on a taskbar. The pointer rests on the network, CPU and GPU icons and their exact readings appear. All readings are invented.](media/tray.gif)

<sub>The icons at twice their size, with invented readings · <a href="media/tray.png">Still picture</a></sub>

- **Rest the pointer on an icon** for the exact reading. **Click it** for a small pop-up with the details.
- **Tray only.** Right-click an icon and turn off *Show the cards*.
- **One icon.** *Only the drop* hides the six. A click on the drop then opens an overview of the whole PC.

Choose the icons in **Settings → Program**. If one is missing, look behind the small arrow beside the clock and drag it out.

### Make it yours

- **Mix the meters.** Each one can be a graph, speedometer, ring, segments or strip. Core rings puts all four on one card.
- **Arrange them.** <kbd>Shift</kbd> + drag changes the order. Classic, Bento, Dock and Focus are layouts. *Move cards independently* frees every card.
- **Look closer.** Rest the pointer on a card for its average and peak, or click it for details. <kbd>Alt</kbd> + click a meter shows its last minute in place. *Why is my PC slow?* looks at the last ten seconds and names the causes it finds.

### Themes

| Blood | Onyx |
| :---: | :---: |
| [![Blood theme: near-black cards, pale text, quiet shades of red, and dark red liquid that fills each meter to its value](media/blood.png)](media/blood.png) | [![Onyx theme with blue gauges on near-black cards](media/onyx.png)](media/onyx.png) |
| Near-black, shades of red, meters that fill up. | Cool blue on near-black. |

| Carbon | Afterglow |
| :---: | :---: |
| [![Carbon theme with amber gauges on a dark weave](media/carbon.png)](media/carbon.png) | [![Afterglow theme with rings and a trail of recent activity](media/afterglow.png)](media/afterglow.png) |
| Amber on a dark weave. | A fading trail of recent activity. |

Frost, Pure, Ambient, Glass and Minimal are there too. Every card can have its own theme.

### Connect your tools

Everything that talks to another program or computer is off until you turn it on. The connections are kept encrypted for your Windows account.

- **Computers and NAS.** [Up to four over SSH](GUIDE.md#a-computer-or-nas): Linux, NAS systems, Raspberry Pi, macOS or Windows. Nothing is installed on them.
- **Weather, public IP and internet quality** on the Clock and Network cards and on a card of their own.

[The guide](GUIDE.md#connections) has the steps, and [Privacy](PRIVACY.md) lists every address that can be contacted.

## Common questions

<details>
<summary><strong>Do I need an account?</strong></summary>

No. The readings of your own PC work at once, and there is no Pulse Blood account. ChatGPT and Claude limits need their own clients, signed in on this PC.

</details>

<details>
<summary><strong>Can I see ChatGPT and Claude limits together?</strong></summary>

Yes, on one card. Sign in to Codex and Claude Code and turn both on in [Connections](GUIDE.md#connections). When a client reports nothing, you see a dash or the last good reading.

</details>

<details>
<summary><strong>Does it work with my NAS or another computer?</strong></summary>

If you can reach it over SSH with a key and without a password, very likely: Linux and NAS systems, Raspberry Pi, macOS and Windows. Press **Test** to find out before you save it. The [steps are in the guide](GUIDE.md#a-computer-or-nas).

</details>

<details>
<summary><strong>Why does a reading show a dash?</strong></summary>

Windows, the driver or the other device does not report it. CPU temperature needs LibreHardwareMonitor or OpenHardwareMonitor to be running.

</details>

<details>
<summary><strong>The board is gone. How do I get it back?</strong></summary>

Open the hidden icons beside the clock and right-click a Pulse Blood icon. Turn on *Show the cards*, and turn off *Let clicks pass through* if the cards do not react.

</details>

<details>
<summary><strong>How do I update or remove it?</strong></summary>

Run the newer Setup. It keeps the version before it, so you can go back. Pulse Blood never downloads updates by itself. See [updates and removal](GUIDE.md#updates-and-removal).

</details>

## Build it

On Windows x64, use Blood 0.0.26, LLVM 22.1.8 and Visual Studio C++ Build Tools. From a clean checkout, run the [verification script](tools/verify.py) with Python 3.11 or newer.

```powershell
python -IB tools/verify.py
```

It fetches the locked dependencies, runs the app and packaging tests offline, builds both programs and verifies the archives in a temporary folder. [Testing](TESTING.md) includes the commands for keeping a local build. Links into `tools/` and `package.blood` require the Source download.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Notices](NOTICES.md)
