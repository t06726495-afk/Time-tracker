import urllib.request as U,urllib.error,re,sys
from concurrent.futures import ThreadPoolExecutor as P
def go(h):
    try:
        b=U.urlopen(U.Request('https://www.youtube.com/@'+h,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en'}),timeout=20).read().decode('utf8','ignore')
        t=re.search(r'<meta property="og:title" content="([^"]*)',b); s=re.search(r'"([\d.,KM]+ subscribers?)"',b); v=re.search(r'"([\d.,KM]+ videos?)"',b)
        return h,'TAKEN',t and t[1],s and s[1],v and v[1]
    except urllib.error.HTTPError as e: return h,'free' if e.code==404 else e.code
    except Exception as e: return h,type(e).__name__
H='''MMABroski zzqqxx90817football SaturdaysToSundays FourthAndStory ThirdAndForever PastTheSticks TheFifthDown FifthDownFootball CoffinCorner CoffinCornerFB OffTheDepthChart TheLongSnap LongSnapFootball LooseBallFootball DeadBallFootball ColdSnapFootball TwoMinuteStories FourthAndLore GridironLore PigskinLore FootballLore BustOrLegend OneSnapAway ShouldveBeenGreat HashMarkStories TheHashMarks BeyondTheSnap FinalSnapFB UnderReviewFootball UponFurtherReviewFB'''.split()
with P(4) as X: [print(*r,sep=' | ') for r in X.map(go,H)]
