# judge.py <tag> <arms,comma> <brief+rep,comma> [models] : blind ranking from screenshots, every rotation of the order
import sys,os,json,hashlib,shutil,subprocess,re
from concurrent.futures import ThreadPoolExecutor
tag,arms,cells=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(','); models=(sys.argv[4] if len(sys.argv)>4 else 'claude-sonnet-5-6,claude-opus-5-6').split(',')
W=os.environ.get('KIT_EVAL_DIR','/tmp/w'); J=W+'-judge'; P=os.path.dirname(os.path.abspath(__file__)); code=lambda a,c:hashlib.md5(f'{a}{c[0]}{c[1:]}'.encode()).hexdigest()[:6]
need=[f'{W}/{code(a,c)}/index.html' for a in arms for c in cells if not os.path.exists(f'{W}/sl/{code(a,c)}/d1.jpg')]
if need: subprocess.run(['node',P+'/slices.mjs',W+'/sl',*need],check=True)
env={k:os.environ[k] for k in('HOME','PATH','USER','LANG','SHELL','TMPDIR') if k in os.environ}
def one(j):
  c,rot,m=j; order=arms[rot:]+arms[:rot]
  d=f"{J}/{hashlib.md5(f'{tag}{c}{rot}{m}'.encode()).hexdigest()[:8]}"; shutil.rmtree(d,ignore_errors=True)
  for i,a in enumerate(order): shutil.copytree(f'{W}/sl/{code(a,c)}',f'{d}/{"ABCDE"[i]}')
  L=list("ABCDE"[:len(arms)]); brief=open(f'{P}/briefs/{c[0]}.md').read()
  q=f'''{len(arms)} designers answered the same brief. You are the client's design director and must choose which one ships.

Brief:
{brief}
Their screenshots are in folders {", ".join(L)}: d1..d6.jpg is the desktop page viewport by viewport, m1..m3.jpg the phone. Read every image of every folder before judging.
Score each 1-10 on: craft (hierarchy, type, spacing, colour, finish), distinct (belongs to this subject, memorable, not a template), usable (answers the brief, clear, easy to act on), overall (would you ship it). Use the full range, no ties in overall. Name the worst visible flaw of each.
End with only this JSON: {{"scores":{{"A":{{"craft":0,"distinct":0,"usable":0,"overall":0,"flaw":""}}}},"ranking":["best","...","worst"],"why":"one sentence"}}'''
  try:
    r=subprocess.run(['claude','-p',q,'--model',m,'--setting-sources','project','--strict-mcp-config','--no-session-persistence','--output-format','json','--tools','Read','--allowedTools','Read'],cwd=d,env=env,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=900)
    t=json.loads(r.stdout)['result']; v=json.loads(t[t.index('{"scores"'):t.rindex('}')+1]); g=dict(zip(L,order))
    return dict(tag=tag,cell=c,model=m[7:11],rank=[g[x] for x in v['ranking']],scores={g[k]:s for k,s in v['scores'].items()},why=re.sub(r'\b([A-E])\b',lambda z:g.get(z[1],z[1]),v['why']))
  except Exception as e: return dict(tag=tag,cell=c,model=m,err=repr(e)[:200])
with ThreadPoolExecutor(8) as ex: R=list(ex.map(one,[(c,r,m) for c in cells for r in range(len(arms)) for m in models]))
open(f'{W}/verdicts.jsonl','a').write(''.join(json.dumps(r)+'\n' for r in R)); ok=[r for r in R if 'rank' in r]; print(len(ok),'ok',len(R)-len(ok),'failed',[r['err'] for r in R if 'err' in r][:2])
def tab(rs,name):
  for a in arms: print(f'{name:10} {a:8} rank {sum(r["rank"].index(a)+1 for r in rs)/len(rs):.2f} first {sum(r["rank"][0]==a for r in rs)}/{len(rs)}  '+' '.join(f'{k} {sum(r["scores"][a][k] for r in rs)/len(rs):.1f}' for k in('craft','distinct','usable','overall')))
if ok:
  tab(ok,'ALL')
  for c in cells: rs=[r for r in ok if r['cell']==c]; rs and tab(rs,c)
  for m in {r['model'] for r in ok}: tab([r for r in ok if r['model']==m],m)
