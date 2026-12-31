# copy this into the work folder and fill it in: writes shots.json for names.py. usage: python shots_example.py shots.json
import sys,json
X=lambda n:f'x/{n}.mp4'                                      # n = the X post number (xget.py saves them like this)
cut=[0,76,139,177,240,278,341,379,442,480,556]               # frames at 30 a second, on the song's beats. Even shots = known name (2.5 s first, then 1.3 s), odd shots = the reveal (2.1 s, last one 2.5 s)
R,Y,G,B='#FF3558','#FFD02E','#4BE36B','#55B9FF'
# t = start second in the source. kx = [(second in the shot, where the crop is centred, as a share of the width)...]. speed under 1 = slow motion.
# flag='fr' on a name shot shows that flag; flag='fr',to=['cm','dz'] on the reveal draws an arrow from it to the other flag(s). Get the pictures with flags.sh; move the title up with titley=[734,818]
# gam: lower than .95 is brighter, higher is darker. sub only on reveals.
s=[dict(src=X('POST'),t=1.0,kx=[(0,.5),(1.7,.5)],top='NAME',col=Y,name='who, which match, month year'),
   dict(src=X('POST'),t=1.0,speed=.85,kx=[(0,.5),(1.7,.5)],top='REVEAL',sub='THE FACT IN 4 OR 5 WORDS',col=Y,name='who, which match, month year')]*5
s=[dict(x) for x in s]
for x,a,b in zip(s,cut,cut[1:]): x.update(a=a,b=b)
json.dump(dict(shots=s,audio='song.m4a',title=['SHORT HOOK','SECOND LINE']),open(sys.argv[1],'w'),indent=1)      # tag='PART 2' adds a small line over the title
