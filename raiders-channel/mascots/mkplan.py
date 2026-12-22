import json, subprocess
L5 = '../cb/lines5/'
# file, trim start, trim end, time in video, caption/lip words ("|" = caption break)
import sys; HK = json.load(open('hook.json'))      # take files, trims and hit times, written by hooktimes.py
CUT = HK['cut']; D = 7.35 - CUT                          # everything after the hook moves up by D
LN = [(HK['k1'], HK['a1'], HK['b1'], HK['t1'], "The 5-9|Raiders|are winning|a Super Bowl!"), (HK['k2'], HK['a2'], HK['b2'], HK['t2'], "Don't laugh.|Nobody on|this list|is over 24."),
 (L5+'H3_s17.wav', 0, None, 7.45, "Brock Bowers|is already|the best|tight end|in the league.|9 catches,|110 yards|against Denver."),
 ('../cb/lines4/G_s29.wav', 0, None, 14.35, "Ashton Jeanty?|Stop calling him|a power back.|He's a|three-down weapon."),
 (L5+'H4d_s17.wav', 0, None, 17.92, "He has more|receiving yards|than|Christian McCaffrey."),
 (L5+'H5_s29.wav', 0, 1.70, 20.75, "Fernando|Mendoza|is a rookie."),
 (L5+'H5_s29.wav', 1.70, None, 26.55, "Two touchdowns|through the air,|plus a|56-yard run|to the house."),
 ('../cb/lines4/B2_s5.wav', .78, None, 30.55, "Jermod McCoy?|Fourth-round|pick,|playing like a|first-rounder.|Two picks|off Bo Nix."),
 (L5+'H7_s17.wav', 0, None, 35.45, "Follow,|because this|is just|the start."),
 (L5+'H8_s29.wav', 0, None, 37.85, "Give them a|true number one|receiver,|fix both lines,|and they're|a problem|in the AFC|for the next|10 years."),
 (L5+'H9_s17.wav', 0, None, 42.80, "Tell me|I'm wrong.")]
SEC = [dict(t=0, kind='card', ages=[5.25, 5.55, 5.85, 6.15]),
 dict(t=7.35, kind='clip', src=28.3, len=6.9, stat='bowers', cam=[[0,.55,.47,1.0],[.9,.57,.47,1.15],[2.1,.65,.47,1.38],[3.77,.66,.475,1.4],[4.6,.635,.46,1.4],[5.43,.60,.46,1.42],[6.27,.64,.49,1.45],[6.9,.64,.49,1.45]]),
 dict(t=14.25, kind='clip', src=18.8, len=6.4, stat='jeanty', cam=[[0,.5,.47,1.0],[1.2,.5,.46,1.1],[1.8,.48,.46,1.3],[2.75,.41,.46,1.4],[3.7,.385,.47,1.4],[4.65,.37,.47,1.4],[5.6,.37,.43,1.42],[6.4,.37,.42,1.42]]),
 dict(t=20.65, kind='clip', src=7.4, len=9.8, stat='mendoza', cam=[[0,.62,.47,1.0],[.8,.68,.47,1.2],[1.77,.72,.47,1.38],[2.7,.69,.475,1.4],[3.67,.57,.475,1.4],[4.6,.56,.48,1.4],[5.6,.6,.46,1.4],[6.5,.56,.475,1.4],[7.5,.5,.48,1.4],[8.4,.46,.48,1.4],[9.8,.47,.48,1.42]]),
 dict(t=30.45, kind='clip', src=37.2, len=7.3, stat='mccoy', cam=[[0,.5,.47,1.0],[.8,.45,.46,1.25],[1.4,.54,.46,1.42],[1.8,.53,.46,1.45],[2.2,.5,.45,1.45],[2.6,.42,.45,1.45],[3.0,.35,.45,1.45],[3.8,.35,.46,1.45],[5.0,.35,.45,1.45],[5.8,.36,.42,1.45],[6.6,.43,.41,1.45],[7.3,.47,.42,1.45]]),
 dict(t=37.75, kind='card', needs=[38.27, 39.43, 39.80], clear=40.95)]
LN = LN[:2] + [(f, a, b, round(t - D, 3), c) for f, a, b, t, c in LN[2:]]
for s in SEC[1:]:
    s['t'] = round(s['t'] - D, 3)
    if 'needs' in s: s['needs'] = [round(q - D, 3) for q in s['needs']]; s['clear'] = round(s['clear'] - D, 3)
SEC[0]['ages'] = [round(HK['list'] + .10 + .17 * i, 3) for i in range(4)]
P = dict(end=round(44.2 - D, 3), shift=D, trophy='\U0001F3C6', hook=dict(num=HK['num'], bowl=HK['bowl'], laugh=HK['laugh'], list=HK['list']), pops=[(18.44 - D, 20.65 - D, 'REC YARDS: JEANTY 688, CMC 663')], emoji='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', ages=[23, 23, 24, 21], needs=['A TRUE WR1', 'FIX THE O-LINE', 'FIX THE D-LINE'],
 stat_t=dict(mendoza=8, jeanty=21, bowers=30, mccoy=38), tag=35.45 - D, sections=SEC, lines=[dict(f=f, a=a, b=b, t=t, cap=c) for f, a, b, t, c in LN])
json.dump(P, open('plan.json', 'w'))
import os; S = os.environ['SRC']; E = P['end']
# voice
inp, fc = [], []
for i, l in enumerate(P['lines']):
    inp += ['-ss', str(l['a'])] + (['-to', str(l['b'])] if l['b'] else []) + ['-i', l['f']]
    sp = f"atempo={HK['tempo']}," if i < 2 else ""; fc.append(f"[{i}:a]aresample=48000,{sp}afade=t=in:d=0.012,adelay={int(l['t']*1000)}[v{i}]")
n = len(P['lines']); fc.append(''.join(f'[v{i}]' for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,highpass=f=75,equalizer=f=3000:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,apad=whole_dur={E}[o]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[o]','-t',str(E),'-ar','48000','-ac','1','host_voice.wav'], check=True)
# game audio + whooshes, ducked under the voice
cl = [s for s in SEC if s['kind'] == 'clip']; inp = ['-i', 'host_voice.wav', '-i', '../tp5/whoosh.wav']; fc = []
for i, s in enumerate(cl):
    inp += ['-ss', str(s['src']), '-t', str(s['len'] + .12), '-i', S]
    fc.append(f"[{i+2}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.10,afade=t=out:st={s['len']-.03}:d=0.15,adelay={int(s['t']*1000)}:all=1[g{i}]")
fc.append(''.join(f'[g{i}]' for i in range(len(cl))) + f"amix=inputs={len(cl)}:normalize=0:duration=longest,volume=-4dB,apad=whole_dur={E}[g]")
cuts = [.17] + [s['t'] for s in SEC[1:]]; fc.append(f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-9dB,asplit={len(cuts)}" + ''.join(f'[w{i}]' for i in range(len(cuts))))
fc += [f"[w{i}]adelay={int((c-.16)*1000)}:all=1[x{i}]" for i, c in enumerate(cuts)]
fc.append(''.join(f'[x{i}]' for i in range(len(cuts))) + f"amix=inputs={len(cuts)}:normalize=0:duration=longest,apad=whole_dur={E}[w]")
inp += ['-i', 'thump.wav']; ti = 2 + len(cl)
fc += [f"[{ti}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-3dB,asplit=2[h0][h1]", f"[h0]adelay={int((HK['num']+.05)*1000)}:all=1[y0]", f"[h1]adelay={int((HK['bowl']+.05)*1000)}:all=1[y1]", f"[y0][y1]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={E}[th]"]
fc += ["[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=7dB,asplit[v][k]", "[g][k]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=400:knee=4[gd]", "[v][gd][w][th]amix=inputs=4:normalize=0,alimiter=limit=0.89:level=0[o]"]
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[o]','-t',str(E),'host_mix.wav'], check=True)
