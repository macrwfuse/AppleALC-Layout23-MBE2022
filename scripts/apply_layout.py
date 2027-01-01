#!/usr/bin/env python3
"""Merge MateBook E 2022 CX11970 layout 23 resources + PinConfigs into upstream AppleALC."""
import json, pathlib, plistlib, shutil, sys

upstream = pathlib.Path('upstream')
mine = pathlib.Path('mine')
dst = upstream / 'Resources' / 'CX8400'
if not dst.is_dir():
    sys.exit(f'missing {dst}')

src = mine / 'Resources' / 'CX8400'
for name in ('layout23.xml', 'Platforms23.xml'):
    shutil.copy(src / name, dst / name)
    print('copied', name)

# Info.plist: add layout/platform entries (use .xml.zlib paths, generate.sh packs xml->zlib)
info_path = dst / 'Info.plist'
info = plistlib.loads(info_path.read_bytes())
ent = plistlib.loads((src / 'entries.plist').read_bytes())
for key in ('Layouts', 'Platforms'):
    info['Files'][key] = [e for e in info['Files'][key] if e['Id'] != 23] + ent[key]
info_path.write_bytes(plistlib.dumps(info))
print('Layouts ids:', [e['Id'] for e in info['Files']['Layouts']])
print('Platforms ids:', [e['Id'] for e in info['Files']['Platforms']])

# PinConfigs: add HDAConfigDefault entry for CodecID 0x14F120D0 layout 23
pin_cfg = json.loads((src / 'pinconfig23.json').read_text())
pin_path = upstream / 'Resources' / 'PinConfigs.kext' / 'Contents' / 'Info.plist'
pin = plistlib.loads(pin_path.read_bytes())
defaults = pin['IOKitPersonalities']['as.vit9696.AppleALC']['HDAConfigDefault']
defaults[:] = [e for e in defaults if not (e.get('CodecID') == pin_cfg['CodecID'] and e.get('LayoutID') == 23)]
entry = {
    'CodecID': pin_cfg['CodecID'],
    'Comment': pin_cfg['Comment'],
    'ConfigData': bytes.fromhex(pin_cfg['ConfigData_hex']),
    'FuncGroup': pin_cfg.get('FuncGroup', 1),
    'LayoutID': 23,
    'WakeVerbReinit': bool(pin_cfg.get('WakeVerbReinit', True)),
}
if pin_cfg.get('WakeConfigData_hex'):
    entry['WakeConfigData'] = bytes.fromhex(pin_cfg['WakeConfigData_hex'])
defaults.append(entry)
pin_path.write_bytes(plistlib.dumps(pin))
print('HDAConfigDefault entries:', len(defaults), '; CX11970 layouts:', sorted(e['LayoutID'] for e in defaults if e.get('CodecID') == pin_cfg['CodecID']))
