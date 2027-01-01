# savecode.sh: copies the current code (never media) into the repo, with private paths removed
D=REPO/raiders-channel/newchannel/engine_v2; mkdir -p $D/find $D/edit $D/announcer_takes
S=WORK/two
for f in views.py ytg.py xget.py xslow4.py strip.py rec.py retake2.py asrchk2.py; do [ -f $S/$f ] && cp $S/$f $D/find/; done
for f in L.py G0.py fx.py Gc.py Go.py Go2.py Gn.py Gn2.py ph.py photos.py prep.py render.py plan_o.py plan_n.py clips.py track.py ev.py mixlib.py mix_o.py mix_n.py sfx.py mus.py music_o.py music_n.py voice2.py robo.py cover.py covers.py late.py early2.py gap.py still.py bgstat.py slines.py watch.py atsh.py wt.py wd.py chk.py mixchk.py rend.sh join.sh pcfr.sh full.sh sheets.sh sheets.py bites.py qt.py mov.py bright.py diffpc.py tab.py cs.py pcat.sh wchk.sh clipsheet.py csheet.py trkt.py circ.py savecode.sh; do [ -f $S/ed/$f ] && cp $S/ed/$f $D/edit/; done; cp $S/savecode.sh $D/
cp $S/ann/gen2.py $S/ann/pick2.py $D/announcer_takes/ 2>/dev/null
find $D -type f | xargs sed -i 's#WORK#WORK#g; s#REPO#REPO#g; s#HOME_PATH "'"'"']*#HOME_PATH#g'
grep -rnE "HOME_PATH" $D | head; find $D -type f | wc -l; du -sh $D | cut -f1; find $D -type f -size +400k
