#!/usr/bin/env python3
"""Verify that layout 23 (with DspGainStage) is embedded in the built AppleALC binary."""
import glob, sys, zlib

found = 0
for f in glob.glob('upstream/build/**/AppleALC.kext/Contents/MacOS/AppleALC', recursive=True):
    d = open(f, 'rb').read()
    for i in range(len(d) - 2):
        if d[i] == 0x78 and d[i + 1] in (0x01, 0x9c, 0xda, 0x5e):
            try:
                o = zlib.decompressobj()
                x = o.decompress(d[i:])
                if o.eof and b'351346896' in x and b'Dsp2To4Splitter' in x:
                    has_gain = b'DspGainStage' in x
                    print(f'{f}: layout23 found, gain stage={has_gain}, size={len(x)}')
                    if has_gain:
                        found += 1
            except Exception:
                pass
if not found:
    sys.exit('layout23 with DspGainStage not found in binary')
print('OK: layout23 with gain stage embedded')
