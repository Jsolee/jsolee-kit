# run.py <arm> <brief> <rep>: one isolated headless build. arm: bare, nudge, or a git ref of this repo (main, v1.7.2, HEAD) or 'work' for the working tree
# Builds land in $KIT_EVAL_DIR/<code>, a path that doesn't say which arm it is. Companion skills are copied from ~/.claude/skills.
import sys,os,subprocess,shutil,json,hashlib
arm,b,rep=sys.argv[1:4]; W=os.environ.get('KIT_EVAL_DIR','/tmp/w'); P=os.path.dirname(os.path.abspath(__file__))
PACK='impeccable design-taste-frontend hallmark emil-design-eng make-interfaces-feel-better web-design-guidelines jury humanizer frontend-a11y antialgorithm better-interface better-colors better-writing ui-ux-pro-max gsap-scrolltrigger gsap-timeline gsap-react motion-foundations motion-patterns'.split()
code=hashlib.md5(f'{arm}{b}{rep}'.encode()).hexdigest()[:6]; d=f'{W}/{code}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
shutil.copy(P+'/shot.mjs',d)
if arm not in('bare','nudge'):
  K=d+'/.claude/skills'; os.makedirs(K)
  for s in PACK:
    if os.path.isdir(h:=os.path.expanduser(f'~/.claude/skills/{s}')): shutil.copytree(h,f'{K}/{s}',ignore=shutil.ignore_patterns('.git'))
  if arm=='work': shutil.copytree(P+'/../skills/jsolee-kit',K+'/jsolee-kit')
  else: subprocess.run(f'git -C "{P}/.." archive {arm} skills/jsolee-kit | tar -x --strip-components=1 -C "{K}"',shell=True,check=True)
t=open(f'{P}/briefs/{b}.md').read()+'\nWrite it as one self-contained index.html in this folder (web fonts and hotlinked photos are fine if you check they load). `node shot.mjs index.html shots` takes desktop and mobile screenshots.\n'
if arm=='nudge': t+='\nMake visuals look better.\n'
env={k:os.environ[k] for k in('HOME','PATH','USER','LANG','SHELL','TMPDIR') if k in os.environ}
r=subprocess.run(['claude','-p',t,'--model','claude-opus-5-6','--setting-sources','project','--strict-mcp-config','--no-session-persistence','--output-format','stream-json','--verbose','--tools','Bash,Read,Write,Edit,Skill,WebFetch,WebSearch','--allowedTools','Bash,Read,Write,Edit,Skill,WebFetch,WebSearch'],cwd=d,env=env,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=3000)
open(f'{d}.jsonl','w').write(r.stdout)
sk=[];rd=[];res={}
for l in r.stdout.splitlines():
  try:x=json.loads(l)
  except:continue
  if x.get('type')=='assistant':
    for c in x['message']['content']:
      if c.get('type')=='tool_use':
        s=json.dumps(c['input'])
        if c['name']=='Skill': sk.append(c['input'].get('skill'))
        if 'references/' in s: rd+= [w.split('/')[-1] for w in s.replace('"',' ').replace(';',' ').split() if 'references/' in w]
  if x.get('type')=='result': res=x
print(json.dumps({'arm':arm,'b':b,'rep':rep,'code':code,'ok':os.path.exists(d+'/index.html'),'err':res.get('is_error'),'min':round(res.get('duration_ms',0)/6e4,1),'usd':round(res.get('total_cost_usd',0),2),'out':(res.get('usage')or{}).get('output_tokens'),'turns':res.get('num_turns'),'skills':sk,'refs':sorted(set(rd)),'stderr':r.stderr[-200:]}))
