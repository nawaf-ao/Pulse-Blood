# Privacy

No account, no telemetry, no advertising, no automatic updates. Pulse Blood shows your readings to you and to nobody else.

## Sharing a screenshot

Use [demo mode](GUIDE.md#demo-mode) with `--demo`. It starts with invented readings and devices, skips saved settings, history, the encrypted vault and wallpaper, and leaves the crash log alone. Network checks, external commands and saving are disabled. Other windows and the desktop outside the board may still show private information. Crop to the app before sharing.

## What can be contacted

A new installation contacts nothing. Each line below starts only after you turn it on or press its button.

| You turn on | Contacted | What is sent |
| --- | --- | --- |
| Internet quality card, or *Compare* | 1.1.1.1 and your router | A ping. The card asks every five seconds while it is shown |
| Weather | open-meteo.com | Coordinates rounded to two decimals |
| Weather without a city | ipwho.is | Nothing besides your internet address |
| City search | open-meteo.com | What you typed |
| Public IP | ipify.org | Nothing besides your internet address |
| ChatGPT or Claude | The provider, through its own client | A request for your limits, with the client's own sign-in |
| Computers and NAS | The devices you entered | A fixed script that only reads |
| Ollama | This PC only | A question for the loaded models |

These services see your internet address, as with any request. Weather data by [Open-Meteo](https://open-meteo.com/).

## What is stored

Everything is in `%LOCALAPPDATA%\PulseBlood`:

- `settings.json` and the profiles: look, layout and limits.
- `connections.dat`: devices, permissions and your city, encrypted by Windows for your account. Other programs that run as you could still ask Windows to open it.
- `history.csv` and `traffic.csv`: minute averages and transfer totals, only if you turn them on.
- `limits.csv`: percentages of your plans, only if you turn history on. Turning a provider off removes its rows.
- `errors.log`: the names of readings that failed, and when. No addresses or answers.
- `last-error.txt`: after a crash, the line of the program where it happened. It moves to `errors.log` at the next start.

Turning a kind of history off deletes its file. Settings files have a `.bak` copy of the version before them.

## What it never does

It never asks for a password or key, never accepts an unknown SSH device, and never takes a picture of your screen. Outside the demo, Frost and Glass read your wallpaper file to blur it.

Your screen can still show private things: device names, your local and public address, running programs. Look before you share a screenshot.
