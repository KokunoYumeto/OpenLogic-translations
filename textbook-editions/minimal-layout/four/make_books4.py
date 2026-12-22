r"""make_books4.py <lang> [--slc-only]: the seven textbooks of bn, gu, jv, mr in min/<lang>/textbooks, in Richard Zach's layout.

Fork 2 (session bd601e4e, Claude Opus 5.6 at effort max), 21 Dec 2026.
Fork 1's generator tb7/gen/make_textbooks.py makes all seven. It takes the figure word, the repository, the AI credit and the
language code from the language's own Sets, Logic, Computation (SLC). For these four languages that book is itself made anew here,
so the generator runs twice:
1. on a small folder fork2/boot/<lang>, which holds the four things it reads from an SLC and the SLC's translated own texts
   (fork2/slc/<lang>/), and writes min/<lang>/textbooks/sets-logic-computation;
2. unchanged on min/<lang>, for BD, IC, IL, SPT, ST and WI, with the own texts in tb7/<lang>/.
"""
import sys,re,csv,shutil,importlib,importlib.util,io
from pathlib import Path
R=Path('F:/olp_lang_20261220'); sys.path.insert(0,str(R)); sys.dont_write_bytecode=True
BOOKS6='BD,IC,IL,SPT,ST,WI'
FIG={'bn':'চিত্র','gu':'આકૃતિ','jv':'Gambar','mr':'आकृती'}
def gen():
    s=importlib.util.spec_from_file_location('make_textbooks',R/'tb7/gen/make_textbooks.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def run(m,args):
    m.problems.clear(); m.notes.clear(); sys.argv=['make_textbooks.py']+args
    try: m.main()
    except SystemExit as e:
        if isinstance(e.code,str): print('STOP',e.code); return 1
        return e.code or 0
def main(l,slc_only):
    L=importlib.import_module('lang.'+l); o=R/'min'/l; b=R/'fork2/boot'/l; t=R/'fork2/boot/tb7'; src=R/'fork2/slc'/l
    if b.exists(): shutil.rmtree(b)
    if (t/l).exists(): shutil.rmtree(t/l)
    d=b/'textbooks/sets-logic-computation'; d.mkdir(parents=True); (t/'src').mkdir(parents=True,exist_ok=True); shutil.copy(R/'tb7/src/MAP.tsv',t/'src/MAP.tsv')
    for p in('open-logic-complete.tex','latexmkrc','open-logic-config.sty','content/history/biographies/biographies.tex'):
        (b/p).parent.mkdir(parents=True,exist_ok=True); shutil.copy(o/p,b/p)
    loc=(o/'open-logic-locale.sty').read_text(encoding='utf-8'); remix=re.search(r'\\renewcommand\*\{\\olremixedby\}\s*\{(.*?\\OLPauthor[^{}]*)\}\n',loc,re.S).group(1); remix=' '.join(remix.split())
    ai=L.title_rev.split('\\\\')[0].strip(); assert 'KokunoYumeto' in ai,ai
    (d/'slc.tex').write_text('\\def\\figurename{%s}\n\\olimport*{\\olpath/locale/\\ollangid/content/open-logic-about}\n'%FIG[l],encoding='utf-8',newline='\n')
    (d/'slc-screen.xmpdata').write_text('\\Language{%s}\n'%l,encoding='utf-8',newline='\n')
    (d/'slc-metadata.tex').write_text('\\setOLPsourcelink{https://github.com/KokunoYumeto/%s/tree/main/textbooks/sets-logic-computation}\n\n'%L.REPO+'% the translation was made by artificial intelligence\n'
        +'\\renewcommand*{\\olremixedby}{%s\\\\[.6ex]{\\normalsize %s}}\n'%(remix,ai)+'\\let\\olOrigColophon\\olcolophon\n\\renewcommand*{\\olcolophon}{X\\par\\olOrigColophon}\n',encoding='utf-8',newline='\n')
    # the translated own texts, and the rows of the language's files for the book
    e=t/l/'run/T/en'; e.mkdir(parents=True); (t/l/'readme').mkdir()
    for p in src.glob('SLC-*.tex'): shutil.copy(p,e/p.name)
    if (src/'README.md').exists(): shutil.copy(src/'README.md',t/l/'readme/SLC.md')
    rows=[r for r in csv.reader(open(src/'STRINGS.tsv',encoding='utf-8'),delimiter='\t')] if (src/'STRINGS.tsv').exists() else []
    (t/l/'STRINGS.tsv').write_text('book\tkey\tvalue\n'+''.join('\t'.join(r)+'\n' for r in rows if r and r[0]=='SLC'),encoding='utf-8',newline='\n')
    # his slc-config.sty has the same three token lines as his ic-config.sty: the same translation
    cl=R/'tb7'/l/'CONFIG_LINES.tsv'; out=['file\tenglish_line\ttranslated_line\tsource']
    if cl.exists():
        en=(m0:=gen()).rd(R/'src0c87/OpenLogicProject-OpenLogic-0c87d6b/textbooks/sets-logic-computation/slc-config.sty').split('\n')
        for r in csv.DictReader(open(cl,encoding='utf-8'),delimiter='\t'):
            if r['file'].strip()=='ic-config.sty' and r['english_line'] in en: out.append('\t'.join(['slc-config.sty',r['english_line'],r['translated_line'],'the same line in ic-config.sty']))
    (t/l/'CONFIG_LINES.tsv').write_text('\n'.join(out)+'\n',encoding='utf-8',newline='\n')
    if (R/'tb7'/l/'COVER_FONTS.tsv').exists(): shutil.copy(R/'tb7'/l/'COVER_FONTS.tsv',t/l/'COVER_FONTS.tsv')
    dst=o/'textbooks/sets-logic-computation'
    if dst.exists(): shutil.rmtree(dst)
    m=gen(); m.TB7=t; m.BOOKS=dict(m.BOOKS,SLC=('sets-logic-computation','slc')); r1=run(m,[l,str(b),'--books','SLC','--out',str(o)])
    shutil.copytree(R/'gemini_codex4'/l/'textbooks/sets-logic-computation/illustrations',dst/'illustrations')
    rep=o/'textbooks'/('MAKE_TEXTBOOKS_REPORT_%s.tsv'%l); (R/'fork2'/('made_slc_%s.tsv'%l)).write_bytes(rep.read_bytes()); rep.unlink()
    r2=0
    if not slc_only:
        r2=run(gen(),[l,str(o),'--books',BOOKS6]); (R/'fork2'/('made_six_%s.tsv'%l)).write_bytes(rep.read_bytes()); rep.unlink()
    return r1 or r2
if __name__=='__main__': sys.exit(main(sys.argv[1],'--slc-only' in sys.argv))
