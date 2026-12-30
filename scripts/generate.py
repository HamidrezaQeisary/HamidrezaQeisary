import os, json, urllib.request, html
from pathlib import Path
A=Path(__file__).resolve().parents[1]/'assets'
A.mkdir(exist_ok=True)
def t(x,y,s,size=16,color='#e6edf3',weight=400):
 return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}">{html.escape(str(s))}</text>'
def svg(name,w,h,b):
 (A/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="#0d1117" stroke="#30363d"/>{b}</svg>',encoding='utf-8')
query='''query { user(login:"HamidrezaQeisary") { repositories(ownerAffiliations:OWNER, privacy:PUBLIC, first:100) { totalCount nodes { stargazerCount forkCount } } followers { totalCount } contributionsCollection { totalCommitContributions totalPullRequestContributions totalIssueContributions totalPullRequestReviewContributions contributionCalendar { weeks { contributionDays { contributionCount } } } } } }'''
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'HWMID-Precision'})
data=json.load(urllib.request.urlopen(req))
if data.get('errors'): raise RuntimeError(data['errors'])
u=data['data']['user']; c=u['contributionsCollection']; r=u['repositories']
metrics=[('Public repositories',r['totalCount']),('Stars (first 100 repos)',sum(n['stargazerCount'] for n in r['nodes'])),('Forks (first 100 repos)',sum(n['forkCount'] for n in r['nodes'])),('Followers',u['followers']['totalCount']),('Commits · 1 year',c['totalCommitContributions']),('Pull requests · 1 year',c['totalPullRequestContributions']),('Issues · 1 year',c['totalIssueContributions']),('Reviews · 1 year',c['totalPullRequestReviewContributions'])]
b=t(28,38,'GITHUB / ACTIVITY',14,'#d9f116',700)
for i,(label,value) in enumerate(metrics):
 x=28+(i%4)*214;y=62+(i//4)*76
 b+=f'<rect x="{x}" y="{y}" width="196" height="64" rx="8" fill="#161b22" stroke="#30363d"/>'+t(x+12,y+22,label,12,'#8b949e')+t(x+12,y+49,value,24,'#e6edf3',700)
b+=t(28,236,'Contribution calendar · last year',13,'#8b949e')
for i,week in enumerate(c['contributionCalendar']['weeks']):
 for j,day in enumerate(week['contributionDays']):
  n=day['contributionCount']; color=['#161b22','#364511','#637b14','#a0b918','#d9f116'][min(n,4)]
  b+=f'<rect x="{28+i*15}" y="{252+j*15}" width="11" height="11" rx="2" fill="{color}"/>'
svg('activity.svg',880,380,b)
