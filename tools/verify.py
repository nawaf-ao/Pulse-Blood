"""Verify a Pulse Blood release checkout on Windows. No install or uploads."""
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BASE = 'PulseBlood-0.9.0-rc.1'
VERSION = BASE.removeprefix('PulseBlood-')
TOOL = Path('tools/release/build/make.exe')
APP = Path('build/PulseBlood.exe')


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def snapshot():
    """Take bytes only from a clean commit or an unpacked Source directory."""
    result = {}
    for path in ROOT.rglob('*'):
        rel = path.relative_to(ROOT)
        if set(rel.parts) & {'.git', '.blood', 'build'}:
            continue
        stat = path.lstat()
        require(not getattr(stat, 'st_file_attributes', 0) & 1024 and not path.is_symlink(),
                'Unexpected reparse point')
        if path.is_file():
            require(stat.st_nlink == 1, 'Unexpected hard link')
            result[rel.as_posix()] = path.read_bytes()
    if (ROOT / '.git').exists():
        tree = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD'], cwd=ROOT)
        expected = {}
        for row in tree.rstrip(b'\0').split(b'\0'):
            entry, name = row.split(b'\t', 1)
            mode, kind, digest = entry.split()
            require(mode in (b'100644', b'100755') and kind == b'blob', 'Unexpected tree mode')
            expected[name.decode()] = digest.decode()
        actual = {n: hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest() for n, b in result.items()}
        require(actual == expected, 'Use a clean checkout with LF line endings')
    return result


def verify(work, source):
    def run(*args, cwd=work, expected=0):
        code = subprocess.run(args, cwd=cwd, timeout=300).returncode
        require(code == expected, f'{Path(args[0]).name} exited {code}, expected {expected}')

    for name, data in source.items():
        path = work / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    for sub, target, output in [('.', 'pulse.main', APP), ('tools/release', 'make.main', TOOL)]:
        folder = work / sub
        (folder / 'build').mkdir()
        lock = folder / 'package.lock'
        before = lock.read_bytes()
        run('blood', 'pkg', 'fetch', cwd=folder)
        require(before == lock.read_bytes(), 'Package lock changed during fetch')
        run('blood', 'check', '--offline', '--all-errors', cwd=folder)
        run('blood', 'test', '--offline', cwd=folder)
        run('blood', 'build', target, '-o', 'build/' + output.name, '--offline', cwd=folder)

    tool = work / TOOL
    app = work / APP
    run(tool, 'icon', 'build/pulse.ico')
    run(tool, 'stamp', app, 'build/pulse.ico', VERSION)
    profile = work / 'build' / 'sample'
    profile.mkdir()
    for name in ['settings.json', 'connections.dat', 'last-error.txt']:
        (profile / name).write_bytes(b'invented')
    for flags in [('--home', profile, '--demo'), ('--demo', '--home', profile),
                  ('--demo', '--theme', 'Undefined')]:
        run(app, *flags, expected=2)
    require(sorted(p.read_bytes() for p in profile.iterdir()) == [b'invented'] * 3,
            'Demo modified test profile')
    run(app, '--icons', 'build/icons.bin')
    require((work / 'build/icons.bin').stat().st_size > 0, 'Missing synthetic icons')

    out = work / 'build' / 'release'
    command = (tool, 'pack', '.', app, VERSION, out)
    for name in ['private.log', 'media/extra.png', 'licenses/extra.txt']:
        canary = work / name
        require(not canary.exists(), 'Test path already present')
        canary.write_bytes(b'invented')
        run(*command, expected=1)
        require(not out.exists(), 'Packager wrote partial output')
        canary.unlink()

    require(all((work / n).read_bytes() == b for n, b in source.items()), 'Build changed source')
    run(*command)
    exe = app.read_bytes()
    require((out / f'{BASE}-Setup.exe').read_bytes() == exe, 'Setup differs from app')
    items = sorted(p for p in out.iterdir() if p.name != 'SHA256SUMS')
    sums = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in items)
    require(len(items) == 3 and (out / 'SHA256SUMS').read_text() == sums, 'Invalid checksums')
    portable = {k: v for k, v in source.items() if k.startswith(('media/', 'licenses/'))
                or '/' not in k and (k.endswith('.md') or k == 'LICENSE')}
    portable[APP.name] = exe
    for kind, files in [('Portable', portable), ('Source', source)]:
        with zipfile.ZipFile(out / f'{BASE}-{kind}.zip') as archive:
            names = {f'{BASE}/{n}': b for n, b in files.items()}
            require(sorted(archive.namelist()) == sorted(names), 'Wrong ZIP entries')
            require(all(archive.read(n) == b for n, b in names.items()), 'Wrong ZIP contents')
    print('Verified setup, portable, source and checksums')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='pulse-blood-verify-') as directory:
        verify(Path(directory), snapshot())
