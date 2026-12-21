import re
from lang.common import *
babel='spanish'; REPO='OpenLogic-es'
fonts_main=T1MAIN; fonts_short=T1SHORT
title_complete='Compilación completa'; title_debug='Compilación de depuración'
title_lang=r'\quad (español~/ \ollangid)'; title_rev='Traducción hecha por inteligencia artificial (colección KokunoYumeto)\\\\\n'+r'Revisión\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
def text(p,t):
    t=re.sub(r'(\\olfileid\[es\]\{\w+\}\{\w+\}\{\w+\})\[es\]',r'\1',t)
    return t.replace('\\linebreak[3] entonces','entonces')
def config(t):
    i=t.index('\\RenewDocumentCommand{\\TAss}'); a=t.index('\\settexttoken{lambda define}'); b=t.index('% Layout settings apply'); lam=t[a:b].strip()+'\n'
    return t[:i].replace('% Open Logic Project: configuración lingüística en español (es).\n% Este archivo se carga después de la configuración general del proyecto.','% Términos de la traducción al español. Este archivo se carga después de\n% open-logic-config.sty del proyecto y solo contiene lo que cambia.').rstrip()+r'''

% Cálculo lambda
'''+lam+r'''
% Palabras que aparecen en reglas y en demostraciones por casos
\RenewDocumentCommand{\TAss}{}{Supuesto}
\RenewDocumentCommand \indcase { s t{!} m m +m }{%
  \DeclareDocumentMacro \indfrm {#3}%
  \DeclareDocumentMacro \indfrmp {#3}%
  \DeclareDocumentMacro \indcomplex {#4}%
  \IfBooleanTF{#1}{$#3$ es atómica: }{$#3 \ident #4$: }%
  \IfBooleanTF{#2}{problema.}{#5}}

% Principios sobre las etapas de la jerarquía de conjuntos
\renewcommand\stageshier{\emph{Las etapas son fundamentales}}
\renewcommand\stagesord{\emph{Las etapas están ordenadas}}
\renewcommand\stagesacc{\emph{Las etapas acumulan}}
\renewcommand\stagessucc{\emph{Las etapas continúan}}
\renewcommand\stagesinf{\emph{Las etapas alcanzan el infinito}}
\renewcommand\limofsize{\emph{Limitación de tamaño}}
\renewcommand\stagesinex{\emph{Las etapas son inagotables}}
\renewcommand\stagescofin{\emph{Las etapas superan toda familia de etapas indexada por un conjunto}}

% Los nombres de las lógicas no cambian en los encabezados (G2i, no G2I)
'''+NOCASE+r'''
% Composición: punto decimal, como en el original, y líneas más flexibles
\decimalpoint
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    i=t.index('% Nombres que cleveref inserta'); j=t.index('% Textos de licencia y portada.'); k=t.index('% Keep relation signs literal')
    cap=t[:i].replace('% Localización española del Open Logic Project (es).','% Textos fijos de la traducción al español.').rstrip()+'\n'
    cap=cap.replace('\\AtBeginDocument{\\renewcommand*{\\proofname}{Demostración}}\n','\\setlocalecaption{spanish}{proof}{Demostración}\n\\setlocalecaption{spanish}{table}{Tabla}\n')
    lic=t[j:k].rstrip(); a=lic.index(r'\renewcommand*{\olbookrevision}')
    # the book is remixed by its author; the translation is not his
    o=r'\renewcommand*{\olremixedby}{Adaptación al español: \OLPauthor}'; assert lic.count(o)==1; lic=lic.replace(o,r'\renewcommand*{\olremixedby}{Remezcla de \OLPauthor}')
    a=lic.index(r'\renewcommand*{\olbookrevision}')
    lic=lic[:a]+r'''\renewcommand*{\olbookrevision}
  {Esta versión de \emph{\OLPbooktitle} se ha generado a partir de la revisión
  \gitAbbrevHash{} (\gitAuthorDate) de la traducción al español. Descarga
  gratuita en:\\[.5ex]
  \url{\OLPsourcelink}}
'''
    return cap+'\n'+names+'\n'+lic+r'''
% Los signos < y > no son abreviaturas en las fórmulas ni en los diagramas.
\AtBeginDocument{\shorthandoff{<>}}
\usetikzlibrary{babel}
'''
latexmkrc=latexmkrc(1,'es','Ajustes de latexmk para el texto completo, los manuales y los extractos','Añadir el idioma al nombre del PDF: open-logic-complete-es.pdf','Glosario de los manuales')
makefile=makefile('es','Spanish',1,'Partes, capítulos, secciones','Revisión de Git')
files={'.gitignore':GITIGNORE,'README.md':'''# Open Logic Text en español

Traducción al español del [Open Logic Text](https://openlogicproject.org/), un libro de lógica libre y modular para estudiantes que ya han seguido un curso de introducción a la lógica formal. Trata de conjuntos, relaciones y funciones, lógica proposicional y de primer orden, teoría de modelos, computabilidad, máquinas de Turing, incompletitud, lógica de segundo orden, cálculo lambda, lógicas multivaluadas, modales, intuicionista y de contrafácticos, teoría de la demostración, teoría de conjuntos, métodos de demostración e historia de la lógica.

**[Descargar el texto completo en PDF](%s)**

## Compilar

Este repositorio tiene la disposición de las localizaciones de OpenLogic ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): se clona como `locale/es` dentro de un repositorio de OpenLogic. Hace falta una distribución reciente de TeX con latexmk. El archivo `latexmkrc` elige pdfLaTeX y añade `-es` al nombre de los PDF.

```sh
%s
```

Las últimas dos líneas compilan un capítulo. Una sección o una parte se compila igual.

%s

## Corregir

Envíe las correcciones del texto como *pull request* sobre los archivos de `content/`. Si un término debería traducirse de otra manera, abra una incidencia: «X debería traducirse como Y». Los términos están en `open-logic-config.sty` y en [TERMS.tsv](TERMS.tsv).

## Créditos y licencia

El texto original es obra del [Open Logic Project](https://openlogicproject.org/) y de sus colaboradores. Las notas de origen de cada parte figuran en los archivos de `content/`.

La traducción, la revisión y la composición son obra de inteligencia artificial (colección KokunoYumeto); no ha habido revisión humana. El texto completo se comparó con el inglés con GPT-6 Astra (modo Pro de ChatGPT). La disposición actual es de Claude Opus 5.5 (Anthropic, esfuerzo max). Las versiones anteriores, con sus notas y registros, están en la rama [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-es/tree/archive/edition-2026-12) y en las [publicaciones](https://github.com/KokunoYumeto/OpenLogic-es/releases).

El texto se distribuye bajo la [licencia Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/deed.es). Las [fotografías](https://github.com/OpenLogicProject/photos) tienen condiciones propias, indicadas en los créditos de las imágenes al final del volumen.

[Otras traducciones](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'es'),CLONE%(REPO,'es','es'),ENGLISH%('es','pdfLaTeX')),
'INDEX.md':'''# Open Logic Project en español

Este sitio contiene los PDF compilados a partir de las [fuentes LaTeX](https://github.com/KokunoYumeto/OpenLogic-es) de la traducción al español del [Open Logic Text](https://openlogicproject.org/).

El Open Logic Text existe en [varios idiomas](https://builds.openlogicproject.org/locale/).

## Texto completo

El texto completo reúne todo el contenido, en un orden razonable y con los comentarios de los autores. No es un manual, pero muestra lo que contiene el proyecto.

- [Open Logic Text, texto completo](open-logic-complete-es.pdf): un PDF grande con todo el contenido, sin marcas adicionales.
- [Open Logic Text, versión de depuración](open-logic-debug-es.pdf): un PDF grande con marcas que indican los archivos fuente y los comandos propios del Open Logic Text.

La traducción es obra de inteligencia artificial (colección KokunoYumeto).

---
title: 'Open Logic Project en español'
lang: es
author:
- Open Logic Project
description: |
  PDF compilados a partir de las fuentes LaTeX de la traducción al español del Open Logic Text
---
''','CITATION.cff':cff('Open Logic Text en español','Traducción al español del Open Logic Text, en la disposición de las localizaciones de OpenLogic. Traducción, revisión y composición hechas por inteligencia artificial; sin revisión humana.',REPO,'Para citar la traducción, indique el Open Logic Project como autor y la versión utilizada.',['Inteligencia artificial, colección KokunoYumeto'])}
PE='El Open Logic Project ha obtenido permiso para incluir esta imagen en materiales no comerciales derivados del proyecto.'
photocredits={
'cantor-georg':r'''Retrato de Georg Cantor, de Otto Zeth, por cortesía del
\href{http://www.archiv.uni-halle.de/}{Universitätsarchiv,
Martin-Luther Universität Halle--Wittenberg}. UAHW Rep.~40-VI, Nr.~3
Bild~102.''',
'church-alonzo':r'''Retrato de Alonzo Church, sin fecha, fotógrafo desconocido. Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3. \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. '''+PE+r''' Cualquier otro uso requiere el permiso de la
Universidad de Princeton.''',
'gentzen-gerhard':r'''Fotografía de Gerhard Gentzen jugando al ping-pong, por cortesía de
Ekhart Mentzler-Trott.''',
'goedel-kurt':r'''Retrato de Kurt Gödel, ca.~1925, fotógrafo desconocido. Procede de
los \href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}, Princeton, NJ, EE.~UU., y
está en depósito en la Princeton University
Library, \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
Gödel Papers, (C0282), Box 14b, \#110000. El Open Logic Project ha
obtenido del centro de archivos del Institute for Advanced Study permiso
para incluir esta imagen en materiales no comerciales derivados del
proyecto. Cualquier otro uso requiere el permiso de dicho centro.''',
'noether-emmy':r'''Retrato de Emmy Noether, ca.~1922, por cortesía de la
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
für Handschriften und Seltene Drucke, Niedersächsische Staats- und
Universitätsbibliothek Göttingen}, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. Restaurado por Joel Fuller a partir de una digitalización
del original.''',
'peter-rozsa':r'''Retrato de Rózsa Péter, sin fecha, fotógrafo desconocido. Por
cortesía de Béla Andrásfai.''',
'robinson-julia':r'''Retrato de Julia Robinson, fotógrafo desconocido, por cortesía de Neil
D.~Reid. '''+PE+r''' Cualquier otro uso requiere permiso.''',
'russell-bertrand':r'''Retrato de Bertrand Russell, ca.~1907, por cortesía de la William Ready
Division of Archives and Research Collections, McMaster University
Library. \href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.''',
'tarski-alfred':r'''Fotografía de pasaporte de Alfred Tarski, 1939. Recortada y restaurada
por Joel Fuller a partir de una digitalización del pasaporte de Tarski.
Original por cortesía de la
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley}. Alfred Tarski Papers,
Banc MSS~84/49. '''+PE+r''' Cualquier otro uso requiere
el permiso de la Bancroft Library.''',
'turing-alan':r'''Retrato de
\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{Alan
Mathison Turing}, de Elliott \& Fry, 29 de marzo de 1951, NPG
x82217, \copyright{} National Portrait Gallery, Londres. Utilizado bajo una
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{licencia Creative
Commons BY-NC-ND 3.0}.''',
'zermelo-ernst':r'''Retrato de Ernst Zermelo, ca.~1922, por cortesía de la
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
für Handschriften und Seltene Drucke, Niedersächsische Staats- und
Universitätsbibliothek Göttingen}, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.''',
}

# the textbooks are set with the fitting block too (21 Dec 2026: eight proof trees and displays of the textbook ran
# up to 35pt into the margin, in the release of 20 Dec as well)
TB_FIT = True

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation (Gemini), named in the
# credits of the README
_r=files['README.md']; _k=_r.index('La traducción, la revisión y la composición son obra de inteligencia artificial'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'El 21 de diciembre de 2026, Gemini 4 Neon (Google, esfuerzo extra high) comparó la traducción con el texto inglés (revisión `0c87d6b9`) y sacó de la traducción las correcciones que habíamos propuesto para el texto inglés, de modo que la traducción vuelve a seguir el texto inglés; Claude Opus 5.5 (Anthropic, esfuerzo max) lo revisó y lo integró.'+_r[_e:]

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% Rótulo de la flecha del estado inicial en los diagramas de máquinas\n\\AtBeginDocument{\\tikzset{initial text/.try=inicio}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'
