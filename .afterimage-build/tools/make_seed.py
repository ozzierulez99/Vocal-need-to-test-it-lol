"""Verified equivalent of the Resampling book's stock seed: the same
partials (harmonics 9, 18, 27 of a 2048-sample cycle at 44.1 kHz, amplitudes
1.0 / 0.33 / 0.16) rendered as ordinary PCM audio at a useful level.
The stock custom_harmonics route produces the same spectrum at about
-57 dBFS because the generator anchors level to harmonic 1, which the
stock recipe leaves at zero."""
import numpy as np, struct, sys
from pathlib import Path
sr = 44100
f0 = sr / 2048 * 9
dur = 3.0
t = np.arange(int(sr * dur)) / sr
x = np.sin(2*np.pi*f0*t) + 0.33*np.sin(2*np.pi*2*f0*t) + 0.16*np.sin(2*np.pi*3*f0*t)
x = x / np.abs(x).max() * 10**(-6/20)
fade = int(0.005 * sr)
x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
pcm = np.round(x * 32767).astype('<i2').tobytes()
fmt = struct.pack('<HHIIHH', 1, 1, sr, sr*2, 2, 16)
body = b'fmt ' + struct.pack('<I', 16) + fmt + b'data' + struct.pack('<I', len(pcm)) + pcm
out = Path(sys.argv[1]); out.write_bytes(b'RIFF' + struct.pack('<I', 4 + len(body)) + b'WAVE' + body)
print(out, round(f0, 3), 'Hz')
