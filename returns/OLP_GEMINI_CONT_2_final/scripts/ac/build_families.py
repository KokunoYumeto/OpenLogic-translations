# SPDX-License-Identifier: MIT
"""Correlate the Classical Arabic configuration and loaded family declarations with actual output files."""
from build_fonts import *
from build_identity import same
LAY='open-logic-layout-preamble.tex'
CFG='open-logic-config.sty'
GLYPHS=['TeX Gyre Pagella','TeX Gyre Heros','Latin Modern Mono','DejaVu Sans Mono']
SHE='Scheherazade'
DECLS={GLYPHS[0]:('main','rm'),GLYPHS[1]:('sans','sf'),GLYPHS[2]:('mono','tt')}
BEHAVIOR={
 'TeX Gyre Pagella':'Latin text',
 'TeX Gyre Heros':'Latin sans serif',
 'Latin Modern Mono':'Latin monospaced text',
 'DejaVu Sans Mono':'Arabic monospaced text',
 'XITS Math':'Explicit formula numerals and letter slots',
 'Scheherazade':'Classical Arabic main and sans serif, upright and bold files from the locale'
}
def sources(t):
 locale=paths(t)[1]/'locale/ar-classical'
 bind=RECS/f'INPUT_BINDING_{t}.tsv'
 assert sha(bind)==load(paths(t)[2]/'RECORDER.json')['input_binding_sha256']
 docs={};matches=[]
 for r in read(bind):
  scope=r['scope']
  if scope not in ('accepted','locale'):continue
  name=r['project_path_or_font']
  path=(EN if scope=='accepted'else locale)/name
  if path.suffix not in ('.tex','.sty','.cls','.cfg','.def','.clo','.lua','.tikz','.ltx'):continue
  assert sha(path)==r['sha256']
  if scope=='locale':assert same(name,r['sha256'])
  count=0
  for n,line in enumerate(path.read_text().splitlines(),1):
   s=line.split('--'if path.suffix=='.lua'else'%',1)[0].strip()
   if re.search(r'\\(?:set[a-z]*(?:font|family)|newfont(?:family|face)|babelfont|fontspec|defaultfontfeatures)|(?:\w+Font=)|DejaVu|Scheherazade|Amiri|XITS|Noto',s):
    assert scope=='locale' and name in (CFG,LAY,'open-logic-classical-runtime.tex','open-logic-fixed-stems-20261130.tex','open-logic-letters-ar-classical.tex','open-logic-numerals-ar-classical.tex','open-logic-sets-ar-classical.tex'),(scope,name,n,s)
    count+=1;matches.append((name,n,s))
  docs[scope,name]=count
 a=(WORK/'open-logic-classical-runtime.tex').read_text()
 b=(WORK/LAY).read_text()
 assert a.count('UprightFont=Scheherazade-Regular.ttf')==a.count('BoldFont=Scheherazade-Bold.ttf')==2
 assert a.count(r'\babelfont[arabic]')==3 and a.count(r'\babelfont[arabic]{tt}{DejaVu Sans Mono}')==1
 for name,(cmd,slot)in DECLS.items():
  assert '\\set'+cmd+'font{'+name+'}'in b
 assert len(matches)>=20 and sum('DejaVu'in s for _,_,s in matches)==1
 assert sum('XITSMath-Regular.otf'in s for _,_,s in matches)==4
 dump(RECS/f'FONT_REQUESTS_{t}.tsv','file line declaration',matches)
 return len(docs)
def trials(t,raw,objects):
 # Distinguish shape, size and metric lookups from changes to an edition-named font.
 changes=re.findall(r"LaTeX Font Info:\s+Font shape .([^']+)' in size <([0-9.]+)> not available\s+\(Font\)\s+Font shape .([^']+)' tried instead on input line (\d+)",raw)
 assert len(changes)==len(re.findall(r'LaTeX Font Info: +Font shape .* not available',raw))
 aliases=[]
 for old,sz,new,n in changes:
  if old.startswith('TU/'):
   assert old.endswith('/m/sl') and new==old[:-2]+'it'
  else:
   assert old=='OML/cmbr/m/it' and new=='OML/cmbrm/m/it'
   aliases.append(sz)
 warnings=re.findall(r'LaTeX Font Warning: Command \\small invalid in math mode on input line (\d+)',raw)
 assert len(warnings)==raw.count('LaTeX Font Warning: Command')
 sizes=re.findall(r'LaTeX Font Warning: Size substitutions with differences\s+\(Font\)\s+up to ([0-9.]+)pt',raw)
 assert len(sizes)==raw.count('LaTeX Font Warning: Size substitutions')
 assert all(r['type']=='Type1' for r in objects if r['ToUnicode']=='0')
 declarations=[]
 if t in BOOKS:
  assert len(changes)>=len(aliases)>0
  assert warnings==['20','28','37'],warnings
  assert all(float(u)<1 for u in sizes),sizes
  bind={r['project_path_or_font']:r['sha256'] for r in read(RECS/f'INPUT_BINDING_{t}.tsv')}
  for filename,parts in {
   'omlcmbr.fd':[r'\DeclareFontShape{OML}{cmbr}{m}{it}{<->ssub*cmbrm/m/it}{}'],
   'omlcmbrm.fd':['<-9>cmbrmi8','<9-10>cmbrmi9','<10->cmbrmi10'],
   'pdftex.map':[f'cmbrmi{i} HFBRMI{i} <hfbrmi{i}.pfb'for i in (8,9,10)]}.items():
   k,=[s for s in bind if s.endswith('/'+filename)]
   path=font_file(k)
   assert sha(path)==bind[k]
   lines=path.read_text(errors='replace').splitlines()
   for part in parts:
    lineno,=[i for i,s in enumerate(lines,1) if s.startswith(part)]
    declarations.append(dict(path=k,sha256=bind[k],line=lineno,command=part))
  assert {Path(k).name for k in bind if re.search(r'/cmbrmi\d+.tfm$',k)}=={f'cmbrmi{i}.tfm'for i in (8,9,10)}
  assert {r['source_name']for r in objects if r['source_name'].startswith('HFBRMI')}=={'HFBRMI8','HFBRMI10'}
 else:assert not changes and not warnings and not sizes
 return dict(info_shape_trials=[dict(original=o,size=s,tried=u,line=int(n))for o,s,u,n in changes],
      cm_bright_math_mapping=declarations,ignored_small_in_math_input_lines=list(map(int,warnings)),
      size_warning_max_pt=[float(n)for n in sizes],type1_objects_without_unicode_map=[
      int(r['object'])for r in objects if r['ToUnicode']=='0'])
def check(t):
 p,b,d=paths(t)
 g=load(d/'GATES.json')
 assert sha(d/p.name)==g['pdf_sha256'] and g['automatic_gate']
 log=d/p.with_suffix('.log').name
 assert sha(log)==g['saved_log_sha256']
 raw=log.read_text()
 replacements=re.findall(r"Font shape .([^']+)' undefined\s+\(Font\)\s+using .([^']+)' instead on input line (\d+)",raw)
 assert len(replacements)==raw.count('LaTeX Font Warning: Font shape ')
 for old,new,n in replacements:
  assert old.rsplit('/',2)[0]==new.rsplit('/',2)[0] and any(u in old for u in ('Scheherazade','XITSMath'))
 probes=Counter(re.findall(r'Could not resolve font "([^"]+)"',raw))
 assert set(probes)<={'Latin Modern Mono/BI','Latin Modern Mono/B'}
 families=Counter(re.findall(r"Font family '[^']+' created for font '([^']+)'",re.sub(r'\s*\n\(fontspec\)\s*',' ',raw)))
 assert set(families)==set(GLYPHS+[SHE+'-Regular.ttf','XITSMath-Regular.otf']),families
 fd=read(RECS/f'FONT_EVIDENCE_{t}.tsv')
 objects=read(d/'FONTS.tsv')
 rows=[]
 lookup={}
 for name in sorted({r['path']for r in fd}):
  if not name.lower().endswith(('.ttf','.otf','.ttc')):continue
  path=font_file(name);h=sha(path)
  assert verified(name)[2]==h
  with TTFont(path,lazy=True)as font:
   n=font['name'];fam=n.getDebugName(16) or n.getDebugName(1)
   style=n.getDebugName(17) or n.getDebugName(2)
  assert fam in set(GLYPHS+[SHE,'Latin Modern Roman','XITS Math']),fam
  lookup[name]=fam
  found=[r for r in objects if r['input_file']==name]
  assert all(r['input_sha256']==h and r['source_name']==ps_name(path)for r in found)
  stages=[r for r in fd if r['path']==name]
  assert all(s['sha256']==h for s in stages)
  assert bool(found)==any(x['pass']==str(g['passes']) and x['engine_output']=='1' for x in stages)
  rows.append([fam,style,BEHAVIOR.get(fam,'Engine default Latin family'),name,h,
               ','.join(v['pass']for v in stages),','.join(v['object']for v in found)])
 assert set(GLYPHS+[SHE,'XITS Math'])<=set(lookup.values())
 assert {r['source_name']for r in objects if lookup.get(r['input_file'])==SHE}=={'Scheherazade-Regular','Scheherazade-Bold'}
 dump(RECS/f'FAMILY_FILES_{t}.tsv','family style scope path sha256 passes pdf_objects',rows)
 check_count=sources(t)
 report=dict(target=t,pdf_sha256=g['pdf_sha256'],log_sha256=g['saved_log_sha256'],
             inspected_project_files=check_count,configuration_sha256=sha(WORK/CFG),
             preamble_sha256=sha(WORK/LAY),fontspec_declarations=families,
             unavailable_style_probes=probes,shape_warnings=[dict(request=q,used=u,input_line=int(n))for q,u,n in replacements],
             named_family_changes=0,explicit_DejaVu_requests=1,**trials(t,raw,objects),
             request_sha256=sha(RECS/f'FONT_REQUESTS_{t}.tsv'),files_sha256=sha(RECS/f'FAMILY_FILES_{t}.tsv'))
 save(RECS/f'FONT_FAMILIES_{t}.json',report)
 print(t,len(rows),'OpenType and TrueType inputs across all passes,',len(replacements),'same-family shape warnings,',check_count,'project files')
if __name__=='__main__':
 assert __debug__
 for target in sys.argv[1:]or TARGETS:check(target)
