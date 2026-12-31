# Contributing

Bug reports and ideas are welcome. Use the forms, invented examples, and text only. Issues are public: no logs, screenshots, settings, addresses or account details. Security problems go through [SECURITY.md](SECURITY.md).

## Changing the code

1. Install Blood 0.0.26. Other versions may not build this.
2. Keep it in Blood. Windows functions are declared in the code and listed in `package.blood`. There is no C here.
3. Add a test for each rule you add. Run `blood check --all-errors` and `blood test`.
4. Try it with `--demo`, or with `--home <folder>` so your own settings stay as they are.

Two rules matter most. A new connection starts off and gets a line in [PRIVACY.md](PRIVACY.md). A missing reading is shown as missing, never as zero.
