#!/usr/bin/env python3
"""Merge MateBook E 2022 CX11970 layout 23 resources into upstream AppleALC."""
import pathlib, plistlib, shutil, sys

upstream = pathlib.Path('upstream')
mine = pathlib.Path('mine')
dst = upstream / 'Resources' / 'CX8400'
if not dst.is_dir():
    sys.exit(f'missing {dst}')

src = mine / 'Resources' / 'CX8400'
for name in ('layout23.xml', 'Platforms23.xml'):
    shutil.copy(src / name, dst / name)
    print('copied', name)

info_path = dst / 'Info.plist'
info = plistlib.loads(info_path.read_bytes())
ent = plistlib.loads((src / 'entries.plist').read_bytes())
for key in ('Layouts', 'Platforms'):
    info['Files'][key] = [e for e in info['Files'][key] if e['Id'] != 23] + ent[key]
info_path.write_bytes(plistlib.dumps(info))
print('Layouts ids:', [e['Id'] for e in info['Files']['Layouts']])
print('Platforms ids:', [e['Id'] for e in info['Files']['Platforms']])
