#!/usr/bin/env bash
# makes the work folder ready: python tools, fonts, sound pack, listening model. usage: setup.sh WORK_FOLDER   (safe to run again, skips what is there)
set -euo pipefail
W=$1; mkdir -p "$W/fonts" "$W/x" "$W/out"; cd "$W"
[ -x env/bin/python ] || python3 -m venv env
( # fixed versions: tokenizers 1.x dropped a function ears.py needs. yt-dlp stays newest because sites change
  env/bin/pip install -q --disable-pip-version-check numpy==2.5.5 scipy==1.18.1 pillow==13.0.0 opencv-python-headless==5.1.0.95 onnxruntime==1.32.0 librosa==1.1.0 tokenizers==0.23.3 soundfile==0.14.0 fonttools==4.69.1 brotli==1.2.1
  env/bin/pip install -q --disable-pip-version-check -U yt-dlp
  env/bin/python - <<'P'
# Montserrat (SIL Open Font License) from the @fontsource npm package
import json,io,os,tarfile,urllib.request as u
from fontTools.ttLib import TTFont
if not all(os.path.exists(f'fonts/montserrat-{w}.ttf') for w in (800,900)):
    t=tarfile.open(fileobj=io.BytesIO(u.urlopen(json.load(u.urlopen('https://registry.npmjs.org/@fontsource/montserrat/latest'))['dist']['tarball']).read()))
    for w in (800,900):
        f=TTFont(io.BytesIO(t.extractfile(f'package/files/montserrat-latin-{w}-normal.woff2').read())); f.flavor=None; f.save(f'fonts/montserrat-{w}.ttf')
P
) &
( if [ ! -d sfxpack/package ]; then mkdir -p sfxpack; url=$(curl -fsS https://registry.npmjs.org/@fastmotion%2fsfx/latest | python3 -c 'import json,sys;print(json.load(sys.stdin)["dist"]["tarball"])'); curl -fsS "$url" -o sfxpack/p.tgz; tar -xzf sfxpack/p.tgz -C sfxpack; fi ) &
( mkdir -p clap; for f in tokenizer.json onnx/audio_model_quantized.onnx onnx/text_model_quantized.onnx; do o=clap/$(basename $f); [ -s "$o" ] || { curl -fsSL "https://huggingface.co/Xenova/clap-htsat-unfused/resolve/main/$f" -o "$o.part" && mv "$o.part" "$o"; }; done ) &
for j in $(jobs -p); do wait "$j"; done
ls fonts clap; echo "ready: $W"
