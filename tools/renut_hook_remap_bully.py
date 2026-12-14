#!/usr/bin/env python3
"""Bully port: moves Renut's hook table (app/src/renut_engine/gpu/d3d/hooks/*.cpp, now at Katamari's addresses, or at
N&B's for the unhooked ones) to Bully's functions, by hook NAME (the first comment after the macro), using
out/renut_map/sigmatch_bully.txt (tools/xdk_sigmatch.py, XDK 2.0.6534 table). Dry run unless --apply."""
import argparse, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOKS = os.path.join(ROOT, 'app', 'src', 'renut_engine', 'gpu', 'd3d', 'hooks')
SIGS = os.path.join(ROOT, 'out', 'renut_map', 'sigmatch_bully.txt')
LINE = re.compile(r'^(\s*)BANJO_RENUT_(UNHOOKED_)?(HOOK_RAW_SHARED|HOOK_RAW|HOOK_SHARED|HOOK)\((sub_[0-9A-F]{8})([,)])(.*)$')
NAME = re.compile(r'//\s*([A-Za-z_][A-Za-z0-9_]*)')
NB = re.compile(r'N&B (sub_[0-9A-F]{8})')
NAME_BY_ADDR = {  # RAW hooks whose name sits in earlier comment lines (Katamari address, then N&B address)
    'sub_824EFBC8': 'D3DDevice_BeginTiling', 'sub_82246798': 'D3DDevice_BeginTiling',
    'sub_824F0150': 'D3DDevice_EndTiling', 'sub_821E17C0': 'D3DDevice_EndTiling',
}
OVERRIDE = {  # read by hand (tools/xdk_sigmatch.py found two candidates; InitializePresentationParameters calls both)
    'D3DDevice_Present': ('sub_828E70D0', 'read by hand: the only function calling both Sync 828E6690 and Swap 828E6B38'),
    'D3DDevice_ReleaseThreadOwnership': ('sub_828D8FB8', 'BlockUntilIdle + critical section, size 0x98 as Feeding Frenzy 2'),
    'D3DDevice_AcquireThreadOwnership': ('sub_828D9050', 'GetCurrentThreadId under the critical section, as Feeding Frenzy 2'),
    'D3DDevice_SetGammaRamp': ('sub_828D7EE0', 'read by hand: first call in InitializePresentationParameters'),
    'D3DDevice_SetPWLGamma': ('sub_828D7FA8', 'read by hand: second call in InitializePresentationParameters'),
}


def load_sigs():
    sig = {}
    for line in open(SIGS, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split('(')[0].replace(',', ' ').split()
        if not parts or not re.fullmatch(r'[A-Za-z_]\w*', parts[0]):
            continue
        sig[parts[0]] = [p.upper() for p in parts[1:] if re.fullmatch(r'[0-9A-Fa-f]{8}', p)]
    return sig


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args()
    sig = load_sigs()
    used, report = {}, []
    counts = {'hooked': 0, 'unhooked': 0, 'unchanged': 0}
    for fn in sorted(os.listdir(HOOKS)):
        if not fn.endswith('.cpp'):
            continue
        path = os.path.join(HOOKS, fn)
        text = open(path, encoding='utf-8', newline='').read()
        nl = '\r\n' if '\r\n' in text else '\n'
        lines = text.split(nl)
        changed = False
        for k, line in enumerate(lines):
            m = LINE.match(line)
            if not m:
                continue
            indent, unh, kind, old, sep, rest = m.groups()
            rest = re.sub(r'\s*// bully-nx:.*$', '', rest)
            nm = NAME.search(rest)
            name = nm.group(1) if nm else None
            if old in NAME_BY_ADDR:
                name = NAME_BY_ADDR[old]
            target = None
            if name in OVERRIDE:
                target, why = OVERRIDE[name]
            elif name in sig and len(sig[name]) == 1:
                target, why = 'sub_' + sig[name][0], 'XDK 2.0.6534 signature'
            elif name in sig and len(sig[name]) > 1:
                why = 'ambiguous: ' + ' '.join(sig[name])
            elif name in sig:
                why = 'not found in this image'
            else:
                why = 'name not in the Bully table'
            if name in ('D3DDevice_BeginTiling', 'D3DDevice_EndTiling') and kind in ('HOOK', 'HOOK_SHARED'):
                target, why = None, 'left to the game, as katamari-nx did (tiling census); its RAW hook takes the address'
            if target and target in used:
                why, target = f'{target} already taken by {used[target]}', None
            if target:
                used[target] = name
                counts['hooked'] += 1
                k2 = {'HOOK_SHARED': 'HOOK', 'HOOK_RAW_SHARED': 'HOOK_RAW'}.get(kind, kind)
                new = f'{indent}BANJO_RENUT_{k2}({target}{sep}{rest}  // bully-nx: {why}'
            else:
                counts['unhooked'] += 1
                if unh:
                    addr = old
                else:
                    nbm = NB.search(rest)
                    addr = nbm.group(1) if nbm else old
                new = f'{indent}BANJO_RENUT_UNHOOKED_{kind}({addr}{sep}{rest}  // bully-nx: not hooked ({why})'
            report.append(f'{fn:14s} {name or "?":48s} {old} -> {target or "-":14s} {why}')
            if new != line:
                lines[k] = new
                changed = True
            else:
                counts['unchanged'] += 1
        if changed and a.apply:
            open(path, 'w', encoding='utf-8', newline='').write(nl.join(lines))
    out = os.path.join(ROOT, 'out', 'renut_map', 'remap_bully_report.txt')
    open(out, 'w', encoding='utf-8').write('\n'.join(report) + '\n')
    print(counts, 'apply' if a.apply else 'DRY RUN', 'report:', out)


if __name__ == '__main__':
    main()
