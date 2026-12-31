#!/usr/bin/env bash
# flag pictures for names.py, from the free flag-icons npm package (MIT). usage, from the work folder: flags.sh fr cm gb-eng ...   (two-letter country codes, gb-eng = England)
set -euo pipefail
mkdir -p flags/pack
[ -d flags/pack/package ] || { url=$(curl -fsS https://registry.npmjs.org/flag-icons/latest | python3 -c 'import json,sys;print(json.load(sys.stdin)["dist"]["tarball"])'); curl -fsS "$url" -o flags/pack/p.tgz; tar -xzf flags/pack/p.tgz -C flags/pack; }
node -e '
const {chromium}=require("playwright"),fs=require("fs");(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:640,height:480}});
for(const c of process.argv.slice(1)){const s=fs.readFileSync(`flags/pack/package/flags/4x3/${c}.svg`).toString("base64");
await p.setContent(`<body style="margin:0"><img src="data:image/svg+xml;base64,${s}" style="width:640px;height:480px;display:block">`);await p.waitForTimeout(60);await p.screenshot({path:`flags/${c}.png`});console.log("flags/"+c+".png")}
await b.close()})()' "$@"
