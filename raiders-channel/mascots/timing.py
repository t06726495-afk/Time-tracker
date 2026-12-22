# usage: timing.py out.json a.wav b.wav ...   (loads whisper once)
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8'); out = {}
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
    segs,_ = m.transcribe(a, word_timestamps=True, language='en', condition_on_previous_text=False)
    out[f] = [dict(w=w.word.strip(), s=float(w.start), e=float(w.end)) for s in segs for w in s.words]
    print(f, ' '.join(f"{x['w']}@{x['s']:.2f}" for x in out[f]))
json.dump(out, open(sys.argv[1], 'w'))
