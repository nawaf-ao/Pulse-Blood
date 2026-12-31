"""Times bgrep against ripgrep in alternating order: search.py <bgrep> <rg> <folder with source code>"""
import os, statistics, subprocess, sys, tempfile, time

bgrep, rg, code = sys.argv[1:4]
env = dict(os.environ, BGREP_NO_CACHE="1")


def make(folder):
    """The log and the small files follow the recipe of Blood's own benchmark, with invented content."""
    words = "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu".split()
    x = 711
    with open(folder + "/log.txt", "w", newline="\n") as f:
        for i in range(500000):
            x = (x * 6364136223846793005 + 1442695040888963407) & (2**64 - 1)
            r = x >> 33
            level = {0: "ERROR", 1: "WARN", 2: "DEBUG"}.get(r % 20, "INFO")
            f.write(f"2026-12-10T12:{i // 60 % 60:02d}:{i % 60:02d}Z level={level} svc=svc-{r % 32:02d} host=node-{r % 128:03d} "
                    f"req={i:07d} ms={r % 900 + 1:03d} trace={r & 0xffffffff:08x} msg={words[r % 12]}{' NEEDLE_A' if i % 997 == 0 else ''}\n")
    for d in range(100):
        os.makedirs(f"{folder}/tree/d{d:02d}")
        for k in range(100):
            n = d * 100 + k
            with open(f"{folder}/tree/d{d:02d}/file_{k:03d}.txt", "w", newline="\n") as f:
                f.write(f"alpha beta gamma\nNEEDLE_A file {n}\n" if n % 37 == 0 else f"alpha beta gamma delta {n}\n")


def run(program, args):
    start = time.perf_counter()
    done = subprocess.run([program, "--no-config", "--color=never"] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    return (time.perf_counter() - start) * 1000, done


with tempfile.TemporaryDirectory() as folder:
    make(folder)
    log, tree = folder + "/log.txt", folder + "/tree"
    searches = [
        ("50 MB log, counting a word", ["-c", "ERROR", log]),
        ("50 MB log, a pattern", [r"svc-(0[0-9]|1[0-5]).*ms=[89][0-9]{2}", log]),
        ("50 MB log, a pattern that is not there", ["-c", r"\w{5}\s+\w{5}\s+\w{5}", log]),
        ("10,000 small files", ["-c", "NEEDLE_A", tree]),
        ("Source code, a whole word", ["-n", "-w", "Vec", code]),
        ("Source code, a pattern", ["-n", r"fn [a-z_]+\(mut ", code]),
        ("Source code, ignoring case", ["-n", "-i", "overflow", code]),
        ("Source code, counting", ["-c", "return", code]),
    ]
    for name, args in searches:
        for label, extra in (("one thread", ["-j1"]), ("as installed", [])):
            a, b = run(bgrep, extra + args)[1], run(rg, extra + args)[1]
            if a.returncode != b.returncode or sorted(a.stdout.splitlines()) != sorted(b.stdout.splitlines()):
                print(f"{name}, {label}: different answers, not timed")
                continue
            times = {bgrep: [], rg: []}
            for i in range(12):
                for program in (bgrep, rg) if i % 2 else (rg, bgrep):
                    times[program].append(run(program, extra + args)[0])
            x, y = statistics.median(times[bgrep]), statistics.median(times[rg])
            print(f"{name}, {label}: bgrep {x:.0f} ms, ripgrep {y:.0f} ms, {y / x:.2f}x", flush=True)
