import re
from lang.common import *
from lang.carried import EN
babel='turkish'; REPO='OpenLogic-tr'
INI=r"""% Take the settings for Turkish from babel's locale files: turkish.ldf makes
% the characters : = and ! active, and the style files need them as they are.
\PassOptionsToPackage{provide=*}{babel}
"""
fonts_main=T1MAIN+INI; fonts_short=T1SHORT+INI
title_complete='Tam metin'; title_debug='Hata ayıklama sürümü'
title_lang=r'\quad (Türkçe~/ \ollangid)'; title_rev='Yapay zekâ çevirisi (KokunoYumeto koleksiyonu)\\\\\n'+r'Revizyon\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
def config(t):
    s,d=terms(t)
    return r'''% Türkçe çevirinin terimleri. Bu dosya, projenin open-logic-config.sty
% dosyasından sonra yüklenir ve yalnızca farklı olanları içerir.
'''+'\n'.join(x for x in s if not x.startswith(r'\settexttoken{derivable from}'))+r'''

% Türkçede belirsiz tanımlık yoktur.
'''+'\n'.join(x for x in d if '{derivable from}' not in x)+'\n'+NOARTICLE+r'''
% Kurallarda ve durum ayrımlarında geçen sözcükler
\RenewDocumentCommand{\TAss}{}{Varsayım}
'''+indcase('atomiktir','alıştırma.')+r'''
% Küme hiyerarşisinin aşamalarına ilişkin ilkeler
'''+stages(helpers('tr'))+r'''
% Durum makinelerinin başlangıç oku
\AtBeginDocument{\tikzset{initial text/.try=başla}}

% \Tagrefs: cümle başında \tagrefs
\makeatletter
\newcommand{\Tagrefs}[1]{\startcsvcomma%
  \def\taglist@input{#1}%
  \def\taglist@result{}%
  \def\do##1{\tagpair##1}%
  \docsvlist{#1}\zcref[S]{\taglist@result}}
\makeatother

% Sayfa başlıklarında mantık adları değişmesin (G2i, G2İ değil)
'''+NOCASE+r'''
% Dizgi: daha esnek satırlar
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    i=t.index('% cleveref does not ship Turkish'); k=t.index('% The imported Turkish data')
    cap=t[:i]; cap=cap[cap.index(r'\setlocalecaption'):].rstrip()+'\n'
    cap=cap.replace('''% ntheorem's proof environment uses \\proofname independently of the locale
% caption table.
\\AtBeginDocument{\\renewcommand*{\\proofname}{İspat}}
''','\\setlocalecaption{turkish}{proof}{İspat}\n')
    lic=t[i:k]; lic=lic[lic.index(r'\renewcommand*{\ollicensetext}'):].rstrip(); a=lic.index(r'\renewcommand*{\olbookrevision}')
    # the book is remixed by its author; the translation is not his
    o=r'\renewcommand*{\olremixedby}{Türkçe uyarlama: \OLPauthor}'; assert lic.count(o)==1; lic=lic.replace(o,r'\renewcommand*{\olremixedby}{Yeniden düzenleyen: \OLPauthor}')
    a=lic.index(r'\renewcommand*{\olbookrevision}')
    lic=lic[:a]+r'''\renewcommand*{\olbookrevision}
  {\emph{\OLPbooktitle} adlı kitabın bu sürümü, Türkçe çevirinin
  \gitAbbrevHash{} (\gitAuthorDate) revizyonundan üretilmiştir. Ücretsiz
  indirme:\\[.5ex]
  \url{\OLPsourcelink}}
'''
    return '% Türkçe çevirinin sabit metinleri.\n\n'+cap+ensure(babel)+'\n'+names+'\n% Lisans metinleri, kapak ve ön sayfalar\n'+lic+'\n\\usetikzlibrary{babel}\n'
latexmkrc=latexmkrc(1,'tr','Tam metin, ders kitapları ve alıntılar için latexmk ayarları','PDF adına dili ekle: open-logic-complete-tr.pdf','Ders kitaplarının sözlüğü')
makefile=makefile('tr','Turkish',1,'Kısımlar, bölümler, kesimler','Git revizyonu')
files={'.gitignore':GITIGNORE,'README.md':'''# Türkçe Open Logic Text

[Open Logic Text](https://openlogicproject.org/) kitabının Türkçe çevirisi. Özgün metin, biçimsel mantığa giriş dersi almış öğrenciler için yazılmış, özgürce kullanılabilen modüler bir mantık kitabıdır. Konuları: kümeler, bağıntılar ve fonksiyonlar; önermeler mantığı ve birinci dereceden mantık; model kuramı; hesaplanabilirlik; Turing makineleri; eksiklik; ikinci dereceden mantık; lambda kalkülüsü; çok değerli mantıklar, modal mantıklar, sezgici mantık ve karşıolgusallar; ispat kuramı; küme kuramı; ispat yöntemleri ve mantık tarihi.

**[Tam metni indirin (PDF)](%s)**

## Derleme

Bu depo, OpenLogic yerelleştirmelerinin düzenindedir ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): bir OpenLogic deposunun içine `locale/tr` olarak klonlanır. latexmk içeren güncel bir TeX dağıtımı gerekir. `latexmkrc` dosyası pdfLaTeX'i seçer ve PDF adlarına `-tr` ekler.

```sh
%s
```

Son iki satır tek bir bölümü derler. Bir kesim ya da kısım da aynı biçimde derlenir.

%s

## Düzeltme önerileri

Metin düzeltmelerini `content/` klasöründeki dosyalar için *pull request* olarak gönderin. Bir terim başka türlü çevrilmeliyse bir *issue* açın: “X, Y olarak çevrilmeli”. Terimler `open-logic-config.sty` ve [TERMS.tsv](TERMS.tsv) dosyalarındadır.

Bu çeviride, İngilizce metin için önerdiğimiz ama orada henüz bulunmayan bazı düzeltmeler hâlâ yer alıyor (470–484 numaralı *pull request*'ler). Bunlar metinden çıkarılıyor.

## Katkıda bulunanlar ve lisans

Özgün metin [Open Logic Project](https://openlogicproject.org/) ile katkıda bulunanların eseridir. Her parçanın kaynağı `content/` klasöründeki dosyalarda belirtilir.

Çeviri, gözden geçirme ve dizgi yapay zekâ tarafından yapılmıştır (KokunoYumeto koleksiyonu); metin bir insan tarafından gözden geçirilmemiştir. Çeviri: OpenAI 5.6 Sol, Ultra kipi. İngilizce metnin Aralık 2026 sürümüne uyarlama: GPT-6 Astra (ChatGPT Pro kipi). Bugünkü düzen: Claude Opus 5.5 (Anthropic, effort max). Önceki sürümler, notları ve kayıtlarıyla birlikte [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-tr/tree/archive/edition-2026-12) dalında ve [yayınlar](https://github.com/KokunoYumeto/OpenLogic-tr/releases) sayfasındadır.

Metin, [Creative Commons Atıf 4.0 Uluslararası Lisansı](https://creativecommons.org/licenses/by/4.0/deed.tr) ile dağıtılır. [Fotoğrafların](https://github.com/OpenLogicProject/photos) koşulları ayrıdır ve cildin sonundaki fotoğraf bilgilerinde belirtilir.

[Öteki çeviriler](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'tr'),CLONE%(REPO,'tr','tr'),ENGLISH%('tr','pdfLaTeX')+EN.replace('; %s','')),
'INDEX.md':'''# Türkçe Open Logic Project

Bu sitede [Open Logic Text](https://openlogicproject.org/) kitabının Türkçe çevirisinin [LaTeX kaynaklarından](https://github.com/KokunoYumeto/OpenLogic-tr) derlenen PDF'ler bulunur.

Open Logic Text'in [başka dillerdeki çevirileri](https://builds.openlogicproject.org/locale/) de vardır.

## Tam metin

Tam metin, bütün içeriği uygun bir sırayla ve yazarların açıklamalarıyla bir araya getirir. Bir ders kitabı değildir, ama projenin içeriğini gösterir.

- [Open Logic Text, tam metin](open-logic-complete-tr.pdf): bütün içeriği ek işaretler olmadan veren büyük bir PDF.
- [Open Logic Text, hata ayıklama sürümü](open-logic-debug-tr.pdf): kaynak dosyalarını ve Open Logic Text'e özgü komutları gösteren işaretlerle büyük bir PDF.

Çeviri yapay zekâ tarafından yapılmıştır (KokunoYumeto koleksiyonu).

---
title: 'Türkçe Open Logic Project'
lang: tr
author:
- Open Logic Project
description: |
  Open Logic Text kitabının Türkçe çevirisinin LaTeX kaynaklarından derlenen PDF'ler
---
''','CITATION.cff':cff('Türkçe Open Logic Text','Open Logic Text kitabının, OpenLogic yerelleştirmelerinin düzenindeki Türkçe çevirisi. Çeviri, gözden geçirme ve dizgi yapay zekâ tarafından yapılmıştır; bir insan tarafından gözden geçirilmemiştir.',REPO,'Çeviriye atıf yaparken yazar olarak Open Logic Project’i ve kullandığınız sürümü belirtin.',['OpenAI 5.6 Sol, Ultra mode'])}
PE='Open Logic Project, bu görüntüyü projeden türetilen ticari olmayan\nmalzemelerde kullanmak için izin almıştır.'
photocredits={
'cantor-georg':r'''Georg Cantor'un portresi, Otto Zeth;
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg} izniyle. UAHW Rep.~40-VI, Nr.~3
Bild~102.''',
'church-alonzo':r'''Alonzo Church'ün portresi, tarihsiz, fotoğrafçısı bilinmiyor. Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3. \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. '''+PE+r''' Başka her kullanım için Princeton
University'nin izni gerekir.''',
'gentzen-gerhard':r'''Gerhard Gentzen'in masa tenisi oynarken çekilmiş fotoğrafı, Ekhart
Mentzler-Trott'un izniyle.''',
'goedel-kurt':r'''Kurt G\"odel'in portresi, 1925 dolayları, fotoğrafçısı bilinmiyor.
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}, Princeton, NJ, ABD;
Princeton University Library'de emanettedir:
\href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. Open Logic Project, bu
görüntüyü projeden türetilen ticari olmayan malzemelerde kullanmak için
Institute for Advanced Study arşiv merkezinden izin almıştır. Başka her
kullanım için arşiv merkezinin izni gerekir.''',
'noether-emmy':r'''Emmy Noether'in portresi, 1922 dolayları;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} izniyle, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. Joel Fuller tarafından özgün taramadan onarılmıştır.''',
'peter-rozsa':r'''R\'ozsa P\'eter'in portresi, tarihsiz, fotoğrafçısı bilinmiyor. B\'ela
Andr\'asfai'nin izniyle.''',
'robinson-julia':r'''Julia Robinson'ın portresi, fotoğrafçısı bilinmiyor, Neil D.~Reid'in
izniyle. '''+PE+r''' Başka her kullanım için izin gerekir.''',
'russell-bertrand':r'''Bertrand Russell'ın portresi, 1907 dolayları; William Ready
Division of Archives and Research Collections, McMaster University
Library izniyle. \href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.''',
'tarski-alfred':r'''Alfred Tarski'nin pasaport fotoğrafı, 1939. Tarski'nin pasaportunun
taramasından Joel Fuller tarafından kırpılmış ve onarılmıştır. Özgün
belge,
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley} izniyle. Alfred Tarski Papers,
Banc MSS~84/49. '''+PE+r''' Başka her kullanım için Bancroft
Library'nin izni gerekir.''',
'turing-alan':r'''\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{Alan
Mathison Turing}'in portresi, Elliott \& Fry, 29 Mart 1951, NPG
x82217, \copyright{} National Portrait Gallery, Londra.
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{Creative
Commons BY-NC-ND 3.0 lisansıyla} kullanılmıştır.''',
'zermelo-ernst':r'''Ernst Zermelo'nun portresi, 1922 dolayları;
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen} izniyle, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.''',
}

# the textbook: lines of formulas run over the margin with pdfLaTeX too, so the fitting block of mktb is on (21 Dec 2026)
TB_FIT = True

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (and, where Gemini wrote them,
# the textbook's own texts), named in the credits of the README
_r=files['README.md']; _k=_r.index('Çeviri, gözden geçirme ve dizgi yapay zekâ tarafından yapılmıştır'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+"21 Aralık 2026'da Gemini 4 Neon (Google, effort extra high) çeviriyi İngilizce metinle (revizyon `0c87d6b9`) karşılaştırdı ve İngilizce metin için önerdiğimiz düzeltmeleri çeviriden çıkardı; böylece çeviri yeniden İngilizce metni izliyor. Claude Opus 5.5 (Anthropic, effort max) bunu denetleyip birleştirdi. Ders kitabının önsözünü, bölüm özetlerini ve sözlüğünü Gemini 4 Neon (Google, effort extra high) çevirdi."+_r[_e:]

# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are dropped
from lang.carried import drop
files['README.md']=drop(files['README.md'])
