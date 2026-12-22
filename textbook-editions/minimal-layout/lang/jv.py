# Javanese (jv), edition made by OpenAI Codex: what is particular to the language, for fork2/mkloc4.py
import re
from lang.common4 import *
babel='javanese'; REPO='OpenLogic-jv-Latn-ID'
PROV='% babel has the locale of Javanese as an ini file only\n\\PassOptionsToPackage{provide=*}{babel}\n'
fonts_main=T1MAIN+PROV; fonts_short=T1SHORT+PROV
title_complete='Tèks Jangkep'; title_debug='Vèrsi Debug'
title_lang=r'\quad (basa Jawa~/ \ollangid)'; title_rev='Diterjemahaké déning kacerdhasan gawéan (koleksi KokunoYumeto)\\\\\n'+r'Revisi\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
keep_fonts=lambda p: False
def config(t):
    s,d0=terms(t); s=used(s)
    one=('salah siji','Salah siji'); A={}
    for m in re.finditer(r'\\definetoken\{(a|A)\}\{([^}#]*)\}\{([^}]*)\}',t): A.setdefault(m.group(2),{})[m.group(1)]=m.group(3)
    A={k:(v['a'],v['A']) for k,v in A.items() if len(v)==2}
    for cmd,v in(('JvEmptyArticle',('','')),('JvCountArticle',one)):
        for k in re.search(r'\\forcsvlist\{\\%s\}\{([^}]*)\}'%cmd,t).group(1).split(','): A[k.strip()]=v
    miss=[key(x) for x in s if key(x) not in A]; assert not miss,miss
    d=[x for x in d0 if re.match(r'\\definetoken\{[dD]\}',x)]; assert len(d)==6,d
    import sys; sys.path.insert(0,'F:/olp_lang_20261220/fork2'); from accents_jv import acc as _acc   # one spelling for every word, with accents
    s=[re.sub(r'^(\\settexttoken\{[^}]*\})(.*)$',lambda m:m.group(1)+_acc(m.group(2)),x) for x in s]; d=[re.sub(r'^(\\definetoken\{[dD]\}\{[^}]*\})(.*)$',lambda m:m.group(1)+_acc(m.group(2)),x) for x in d]
    return r'''% Istilah terjemahan basa Jawa. Berkas iki diwaca sawisé open-logic-config.sty
% duwèké proyèk lan mung ngemot sing béda. Wujud tunggal lan jamak padha.
'''+'\n'.join(s)+r'''

% Basa Jawa ora duwé artikel (a, an). Sawetara istilah didhisiki "salah siji".
'''+'\n'.join(art(key(x),*A[key(x)]) for x in s)+r'''

% Wujud tanggap: !!{derive}d, !!{prove}d, !!{lambda define}d
'''+'\n'.join(d)+'\n'+NOARTICLE_D+r'''
% Tembung ing aturan lan ing bukti miturut kasus
\RenewDocumentCommand{\TAss}{}{Asumsi}
\RenewDocumentCommand{\Hyp}{}{\textsc{Hip}}
'''+indcase('atomik','Gladhèn.')+r'''
% Jeneng prinsip-prinsip ngenani tahap ing hirarki himpunan
'''+stages(ed('jv','open-logic-native-helpers.sty')).replace('Tataran','Tahap').replace('tataran','tahap').replace('Tahap-tahap diurutake','Tahap-tahap diurutaké').replace('Tahap-tahap ora bisa entek','Tahap-tahap ora bisa entèk')+r'''
% Tulisan ing panah menyang kahanan wiwitan ing diagram kahanan
'''+start('wiwit')+r'''
% Jeneng logika ora owah ing sirah kaca (G2i, dudu G2I)
'''+NOCASE+r'''
% Tata letak: larik kang luwih luwes
\setlength{\emergencystretch}{3em}
'''
def locale():
    return '% Tèks tetep terjemahan basa Jawa\n\n'+captions(babel,{
 'photocredits':'Atribusi Foto','history':'Cathetan Sajarah','reading':'Wacan Luwih Lanjut','appendix':'Lampiran','appendices':'Lampiran',
 'theorem':'Teorema','example':'Tuladha','definition':'Definisi','lemma':'Lema','proposition':'Proposisi','corollary':'Korolari',
 'problem':'Soal','problems':'Soal','remark':'Cathetan','axiom':'Aksioma','note':'Cathetan','case':'Kasus','convention':'Konvensi',
 'OLP':'Open Logic Project','OLT':'The Open Logic Text','license':'Lisènsi Creative Commons Atribusi 4.0 Internasional',
 'instigator':'Pangrintis','editorialboard':'Dewan Panyunting','contributors':'Panyumbang'},
 [('preface','Atur Pambuka'),('contents','Isiné'),('chapter','Bab'),('part','Pérangan'),('figure','Gambar'),('table','Tabèl'),
  ('listfigure','Dhaptar Gambar'),('listtable','Dhaptar Tabèl'),('proof','Bukti'),('abstract','Ringkesan'),('bib','Kapustakan'),('ref','Kapustakan'),
  ('index','Indèks'),('glossary','Glosarium'),('page','Kaca'),('see','delengen'),('also','delengen uga'),('encl','Lampiran'),('cc','Tembusan'),('headto','Kagem')])+ensure(babel)+r'''% TeX has no hyphenation patterns for Javanese in Latin script. Those of
% Indonesian never divide its dh and th.
\babelprovide[hyphenrules=indonesian]{javanese}

'''+names('jv',edits=[(r'\mbox{Proposisi}','Proposisi')])+r'''
% Tèks lisènsi, sampul, lan kaca-kaca ngarep
\renewcommand*{\ollicensetext}[3]
  {\textit{#1} anggitané #2 diterbitaké miturut #3.}
\renewcommand*{\olshortlicensetext}[1]
  {\textit{\href{\OLTlinkname}{\jobname}}
  \ifgitinfo\ 
  anggitané #1 /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}
\renewcommand*{\oluselicensetext}
  {Buku iki adhedhasar
  \textit{\href{\OLTlinkname}{\OLTname}}
  anggitané \href{http://openlogicproject.org/}{\OLPname},
  kang dienggo miturut
  \href{http://creativecommons.org/licenses/by/4.0/}{\licensename}.}
\renewcommand*{\olshortuselicensetext}[2]
  {\textit{#1}
  anggitané #2, adhedhasar
  \href{http://openlogicproject.org/}{OLP} /
  \href{http://creativecommons.org/licenses/by/4.0/}{CC--BY}.}

\renewcommand*{\olremixedby}
  {Disusun manèh déning \OLPauthor}
\renewcommand*{\olacknowledgements}
  {Open Logic Project ngaturaké panuwun awit saka panyengkuyung kang loma
  saka \href{https://taylorinstitute.ucalgary.ca/}{Taylor Institute of
  Teaching and Learning} ing University of Calgary lan Alberta Open
  Educational Resources (ABOER) Initiative, kang kaleksanan amarga
  pambiyayan saka pamréntah Alberta.}
\renewcommand*{\olillustrations}
  {Ilustrasi sampul anggitané \href{http://mattleadbeater.com}{Matthew
  Leadbeater}, dienggo miturut
  \href{https://creativecommons.org/licenses/by-nc/4.0/}{lisènsi Creative
  Commons Atribusi-NonKomersial 4.0 Internasional}.}
\renewcommand*{\olcolophon}
  {Ditata nganggo Baskervald X lan Nimbus Sans kanthi \LaTeX.}
\renewcommand*{\olbookrevision}
  {Vèrsi \emph{\OLPbooktitle} iki digawé saka revisi \gitAbbrevHash{}
  (\gitAuthorDate) terjemahan basa Jawa. Bisa diundhuh tanpa mbayar
  ing:\\[.5ex]
  \url{\OLPsourcelink}}

\usetikzlibrary{babel}
'''
latexmkrc=latexmkrc(1,'jv','Setèlan latexmk kanggo tèks jangkep, buku ajar, lan pethikan','Tambahna basa ing jeneng PDF: open-logic-complete-jv.pdf','Glosarium buku ajar')
makefile=makefile('jv','Javanese',1,'Pérangan, bab, pérangan cilik','Revisi Git',BOOKS7)
TITLE='Himpunan, Logika, Komputasi'
files={'.gitignore':GITIGNORE,
'README.md':'''# Open Logic Text: terjemahan basa Jawa

Iki terjemahan basa Jawa saka [Open Logic Text](https://openlogicproject.org/), buku logika kang bébas lan modular kanggo mahasiswa kang wis nempuh kuliah pambuka logika formal. Isiné: himpunan, relasi, lan fungsi; logika proposisional lan logika tataran kapisan; teori model; komputabilitas; mesin Turing; ora jangkep; logika tataran kapindho; kalkulus lambda; logika mawa akèh nilai, logika modal, logika intuisionistik, lan kontrafaktual; teori bukti; teori himpunan; metodhe pambuktèn; lan sajarah logika.

**[Undhuh tèks jangkep (PDF)](%s)**

%s

## Ngompilasi

Repositori iki nganggo tata letak lokalisasi OpenLogic ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): klonen dadi `locale/jv` ing sajroning repositori OpenLogic. Butuh distribusi TeX kang anyar mawa latexmk. Berkas `latexmkrc` milih pdfLaTeX lan nambahi `-jv` ing jeneng PDF.

```sh
%s
```

Rong larik pungkasan ngompilasi siji bab. Pérangan liyané dikompilasi kanthi cara kang padha.

%s

## Mbeneraké

Kirimna koreksi tèks minangka *pull request* kanggo berkas ing `content/`. Yèn ana tetembungan kang becik diterjemahaké dadi tembung liya, bukaken *issue*: “tetembungan X becik diterjemahaké dadi Y”. Istilah-istilahé ana ing `open-logic-config.sty` lan [TERMS.tsv](TERMS.tsv).

## Krédit lan lisènsi

Tèks asliné anggitané [Open Logic Project](https://openlogicproject.org/) lan para panyumbangé. Asal-usul saben pérangan kacathet ing berkas-berkas ing `content/`.

Terjemahan, panyuntingan, lan tata letaké digarap déning kacerdhasan gawéan (koleksi KokunoYumeto); durung ana manungsa kang mriksa.

- Terjemahan lan panyuntingan sadurungé: OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol, lan GPT-6.1 Sol, reasoning effort ultra)
- Panyelarasan karo tèks Inggris lan tata letak: GPT-6.0 Astra lan GPT-6 Astra (ChatGPT Pro)
- Panggabungan bahan lan pamriksan: Claude Opus 5.5 (Anthropic, effort max)
- Terjemahan, panyuntingan, lan tata letak miturut tèks Inggris revisi `0c87d6b9`: OpenAI Codex (GPT-6.3 Astra, reasoning effort max)
- Pambandhingan karo tèks Inggris, sarta mbusak koreksi lan tambahané kita dhéwé supaya terjemahan mung manut tèks Inggris: Claude Opus 5.6 (Anthropic, effort high)
- Tèks khusus *Sets, Logic, Computation*: OpenAI Codex (GPT-6.1 Sol lan GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), dibandhingaké karo tèks Inggris saiki déning Claude Opus 5.6 (Anthropic, effort high); tèks khusus enem buku ajar liyané: Claude Opus 5.6 (Anthropic, effort max), saka draf gawéané Gemini 4 Neon (Google, effort extra high)
- Tata letak saiki, kompilasi, lan pamriksan: Claude Opus 5.6 (Anthropic, effort max)
- Terbitan sadurungé, 21 Desember 2026: Gemini 4 Neon (Google, effort extra high)
- Koordinasi: Floris Alderliefste

Andharan logika tataran kapisan uga nganggo karya Jeremy Avigad. Pethikan layang Hilbert marang Frege kapethik saka terjemahan basa Inggris déning Hans Kaal (*Philosophical and Mathematical Correspondence*, 1980, kaca 39–40).

Édhisi sadurungé, cathetan, lan rekamané ana ing cabang [archive/codex-layout-2026-12-21](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/archive/codex-layout-2026-12-21) lan [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/archive/edition-2026-12), sarta ing kaca [rilis](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases).

Tèks iki diterbitaké miturut [lisènsi Creative Commons Atribusi 4.0 Internasional](https://creativecommons.org/licenses/by/4.0/). [Foto-foto](https://github.com/OpenLogicProject/photos) duwé katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto ing pungkasané buku.

[Terjemahan liyané](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'jv'),bookline('Buku ajar:',TITLE,REPO,'jv','terjemahan buku _Sets, Logic, Computation_ anggitané Richard Zach','kanggo maca ing layar (PDF)','kanggo dicithak (PDF)','sampul cithak (PDF)','.'),CLONE%(REPO,'jv','jv'),ENGLISH4%('jv','pdfLaTeX')),
'INDEX.md':index('jv',REPO,'jv',dict(h1='Open Logic Project ing basa Jawa',
 site='Situs iki ngemot PDF kang dikompilasi saka [sumber LaTeX](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) terjemahan basa Jawa [Open Logic Text](https://openlogicproject.org/).',
 others='Open Logic Text kasedhiya ing [pirang-pirang basa](https://builds.openlogicproject.org/locale/).',
 complete='Tèks jangkep',completetext='Tèks jangkep ngemot kabèh bahan kanthi urutan kang trep, kalebu komentar para panyunting. Iki dudu buku ajar, nanging nuduhaké apa waé kang ana ing proyèk iki.',
 c='tèks jangkep',cd='siji PDF gedhé isi kabèh bahan, tanpa tandha tambahan.',g='vèrsi debug',gd='siji PDF gedhé mawa tandha tambahan kang nuduhaké berkas sumber lan prentah khusus Open Logic Text.',
 books='Buku ajar',title=TITLE,intro=slc_intro('jv','Buku ajar pambuka metalogika: teori himpunan naif, logika tataran kapisan, teorema kelengkapan, mesin Turing, lan ora bisané diputusaké.'),
 screen='Kanggo maca ing layar (PDF)',print='Kanggo dicithak (PDF)',ai='Terjemahan iki digarap déning kacerdhasan gawéan (koleksi KokunoYumeto).',desc='PDF kang dikompilasi saka sumber LaTeX terjemahan basa Jawa Open Logic Text')),
'CITATION.cff':cff('Open Logic Text: terjemahan basa Jawa','Terjemahan basa Jawa saka Open Logic Text kanthi tata letak lokalisasi OpenLogic. Terjemahan, panyuntingan, lan tata letak digarap déning kacerdhasan gawéan; durung ana manungsa kang mriksa.',REPO,'Yèn ngutip terjemahan iki, sebutna Open Logic Project minangka panganggit lan vèrsi kang dienggo.',['OpenAI Codex, GPT-5.6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6 Sol (reasoning effort ultra)','OpenAI Codex, GPT-6.1 Sol (reasoning effort ultra)','GPT-6.0 Astra and GPT-6 Astra (ChatGPT Pro)','OpenAI Codex, GPT-6.3 Astra (reasoning effort max)'])}
photocredits=credits('jv')
