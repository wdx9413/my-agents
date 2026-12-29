"""Compare PATH launchers with a selected plugin distribution without running them."""
import argparse
import filecmp
import re
import shutil
import stat
from pathlib import Path

COMMANDS = {
    'context': 'ctx', 'super-code': 'handoff', 'codebase': 'cb',
    'datasec': 'datasec', 'slim': 'slim', 'usage': 'usage',
}


def regular(file):
    return stat.S_ISREG(file.stat().st_mode)


def compare(command, reference):
    try:
        if not regular(reference):
            return 'missing-reference'
        executable = shutil.which(command)
        if not executable:
            return 'missing-command'
        entry = Path(executable).resolve(strict=True)
        if not regular(entry):
            return 'unknown'
        if entry.stat().st_size <= 2048:
            # Only follow the literal path emitted by the local installer.
            wrapper = re.fullmatch(r'#!/usr/bin/env bash\nexec node "(/[^"\n$]+)" "\$@"\n?',
                                   entry.read_text(encoding='utf-8'))
            if wrapper:
                entry = Path(wrapper[1])
        if not regular(entry) or entry.suffix != '.mjs':
            return 'unknown'
        return 'same' if filecmp.cmp(entry, reference, shallow=False) else 'different'
    except (UnicodeError, OSError, RuntimeError):
        return 'unavailable'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plugins', type=Path, help='已核实的插件发行目录或客户端缓存根目录')
    parser.add_argument('--release', help='使用缓存时明确指定实际启用的版本')
    args = parser.parse_args()
    if args.release and not re.fullmatch(r'[0-9]+(?:[.][0-9]+)*', args.release):
        parser.error('请指定实际版本号')
    ok = True
    for plugin, name in COMMANDS.items():
        command = 'craft-' + name
        file = 'hook.mjs' if name == 'datasec' else command + '.mjs'
        result = compare(command, args.plugins / ('craft-' + plugin) / (args.release or '') / 'bin' / file)
        print(command, result)
        ok &= result == 'same'
    return int(not ok)


if __name__ == '__main__':
    raise SystemExit(main())
