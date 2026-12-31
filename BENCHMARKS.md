# Blood, measured

[Overview](README.md) · [Guide](GUIDE.md) · [Testing](TESTING.md)

Pulse Blood was built to find out what the [Blood](https://github.com/anomalyco/blood) language can do. This page has the results, including the ones Blood lost.

**In short:** Blood is fast, careful about mistakes and pleasant to test. The finished program needs far less processor time than its C# relative. It needs more memory, takes longer to build, and Blood itself is still early and changes almost daily.

Measured on 31 December 2026 with Blood 0.0.26 on one PC: AMD Ryzen 9 5900X, 32 GB, Windows 11 Pro. Blood calls its Windows support experimental. Your numbers will differ.

## The same kind of program twice

Pulse Blood follows [Nyx Pulse](../../../Nyx-Pulse) 0.9.0-rc.1, a C# program for .NET Framework 4.8 and WPF. Both ran at the same time with the same six cards, theme, size and graph style, and with no connections.

| | Pulse Blood | Nyx Pulse (C#) | Better |
| --- | ---: | ---: | --- |
| Processor, charts once a second | 0.27 and 0.44% | 2.99 and 2.74% | Blood |
| Processor, smooth charts | 2.25 and 2.33% | 8.55 and 7.90% | Blood |
| Graphics card, charts once a second | 0.2% | 0.3% | about even |
| Graphics card, smooth charts | 2.2% | 2.0% | about even |
| Private memory | 185 MB | 129 MB | C# |
| Start until the board is visible | 0.81 s | 0.70 s | C# |
| Program file | 3.5 MB | 0.6 MB, uses .NET from Windows | depends |
| Lines of code | 9,221 | 13,286 | not comparable |

Processor is the share of one core over one minute, in two rounds. The start is the middle of five. Memory is what the program reserves for itself, and for Pulse Blood it includes the small second process that restarts it after a crash. Short-lived Windows tools that either program starts are not counted.

This compares two programs, not only two languages. They draw with different toolkits and were not written line for line alike.

## The same small tasks in three languages

The same steps in Blood, C# and C, each in one thread. All answers were identical. Milliseconds, less is better; the middle of three runs of seven rounds.

| Task | Blood | C# | C |
| --- | ---: | ---: | ---: |
| Planets, decimal math | 138 | **130** | 82 |
| Prime numbers up to 20 million | **32** | 51 | 28 |
| Multiplying two 500 × 500 tables | **19** | 106 | 14 |
| Sorting a million numbers | **92** | 115 | 90 |
| Two million small objects, made and freed | **18** | 122 | 121 |
| Looking up numbers in a table | **43** | 102 | – |
| Counting a million words | **66** | 216 | – |

Bold is the faster of Blood and C#. C# is the .NET Framework that Nyx Pulse uses; newer versions of .NET are usually faster and were not measured. C is Clang 22 with `-O3`. Blood stops on number overflow and on reading past the end, and C does not. In the fifth task C uses the memory manager of Windows, while Blood brings a quicker one.

## Searching text, against ripgrep

Blood's website says its search tool is 2.37 times faster than ripgrep with a pattern in a 50 MB log. Here [`bgrep`](https://github.com/anomalyco/blood/tree/v0.0.26/apps/bgrep) 0.1.9, built from its source with Blood 0.0.26, met the official Windows build of ripgrep 15.1.0. Both found exactly the same lines every time. Milliseconds, bgrep / ripgrep; the middle of 12 runs in alternating order.

| Search | One thread each | As installed |
| --- | ---: | ---: |
| 50 MB log, counting a word | **37** / 40 | **16** / 36 |
| 50 MB log, a pattern | **53** / 85 | **32** / 85 |
| 50 MB log, a pattern that is not there | 119 / **113** | **39** / 114 |
| 10,000 small files | **709** / 1129 | **95** / 179 |
| Source code, a whole word | **348** / 643 | **57** / 111 |
| Source code, a pattern | **355** / 637 | **57** / 103 |
| Source code, ignoring case | **277** / 547 | **49** / 91 |
| Source code, counting | **308** / 610 | **53** / 106 |

**The claim holds: 2.6 times in the same kind of test.** Part of that lead comes from more threads. bgrep may read one large file with several, and ripgrep uses one. With one thread each it is 1.6 times, and ripgrep wins one of the eight searches. The log follows the recipe and the pattern of Blood's makers, and the source code is Blood's own. The website compares with ripgrep 14 on another system.

## What Blood's makers say

| Claim | Result here |
| --- | --- |
| "A stupidly fast language" | **Mostly.** Faster than C# in six of seven tasks, 6% slower in one. Between 2% and 69% slower than C, except for the memory task. |
| Their search tool is 2.37 times faster than ripgrep | **Yes, as installed.** With one thread each the lead is smaller. |
| Checks reuse earlier work, about 0.2 s after a one-line change in their code | **Yes, after the first time.** About 0.5 s for Pulse Blood. The very first check took 100 s. |
| Tests that cannot have changed are skipped | **Yes.** After a one-line change, 7 of 109 tests ran again. |
| Tests can replace files, clocks and other services | **Yes.** Their example passes, and tests of Pulse Blood use it for files. |
| Failing input shrinks to a small example | **Yes.** Their own example went from 535 to 1, exactly as described. |
| Every state of a small model can be checked | **Yes.** It proved a safe airlock and found the fault in an unsafe one. |
| The first of two tasks wins, the other is stopped | **Their example passes.** Not tested under load. |
| Memory safety without a garbage collector | **Passed what was tried.** Ten common mistakes: eight refused while checking, two stopped while running. The makers say the checker still has gaps. |
| Native programs with its own UI library | **Yes, with limits.** See below. |

Not checked: the speed claims against jq, simdjson, libdeflate, fast_float and libjpeg-turbo, the size of WebAssembly against Rust, macOS and Linux, cryptography, and secure connections.

## Good

- Many mistakes never reach the running program, and the messages usually say how to fix them.
- Tests are quick to write and quick to repeat.
- One file, and it can call Windows directly.
- Little work while idle.

## Less good

- Building is slow: 18 s for the first build after checking, 4.7 s after a one-line change. The C# program builds completely in 0.7 s.
- An error the program cannot go on from ends it at once, and no code of its own can run any more. Pulse Blood needs a second process to start again.
- The UI library lacks things a Windows desktop program wants. Several windows cost too much, so free cards share one. Blur behind a window is missing.
- A finished program needs Microsoft's `VCRUNTIME140.dll`, which a clean Windows does not have. Pulse Blood did not start there until two library names in [package.blood](package.blood) built that part into it.
- On Windows it also needs Clang and Microsoft's build tools.
- Before 1.0, any version may break older code. Two newer versions appeared within three days of this one.

## When it fits

Blood fits an experiment or a small tool now. Something many people depend on should wait until the language settles down.

## Try it yourself

The small programs are in [`tools/bench`](tools/bench). Close other programs first and run each version several times.

```sh
cd tools/bench/speed
blood build mb.main -o speed-blood.exe
clang -O3 -march=x86-64-v3 speed.c -o speed-c.exe
csc /optimize+ /platform:x64 /out:speed-cs.exe speed.cs

cd ../claims
blood test
```

Each line shows the task, the best and the middle time in microseconds, and the answer. `python tools/bench/search.py <bgrep> <rg> <folder with source code>` repeats the searches. It writes its test files, about 50 MB, into a temporary folder and removes them.

In `claims`, the test about pages has to fail: it is the example that shrinks from 535 to 1.
