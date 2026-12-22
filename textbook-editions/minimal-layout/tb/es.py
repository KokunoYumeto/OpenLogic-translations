# Conjuntos, lógica, computación: los textos propios del libro de texto de Richard Zach, en español
# (traducción hecha por inteligencia artificial: Claude Opus 5.5, Anthropic, con esfuerzo máximo)

LANGCODE = 'es-ES'
SUMMARY = 'Resumen'
APPENDICES = 'Apéndices'
FIG = 'Fig.'
GLOSSARY = 'Glosario'
TITLE = 'Conjuntos, lógica, computación'
TITLE_SHORT = r'Conjuntos, lógica\rlap{,}\\ computación'
SUBTITLE = 'Una introducción abierta a la metalógica'
VERSION = ('Otoño 2025', 'F25')  # 22 Dec 2026, fork 1: his season translated, as in the other books and Pedro Lima's Portuguese
KEYWORDS = ['metalógica', 'lógica de primer orden', 'teoría de conjuntos', 'máquinas de Turing']
REMIXED = r'Remezcla de \OLPauthor'
AILINE = 'Traducción hecha por inteligencia artificial (colección KokunoYumeto)'
AICOLOPHON = ('Traducción al español hecha por inteligencia artificial, sin revisión humana (colección '
              'KokunoYumeto). El prefacio, los resúmenes de los capítulos y el glosario de este libro los tradujo '
              'Claude Opus 5.5 de Anthropic, con esfuerzo máximo; los modelos que tradujeron los capítulos se '
              'indican en el README de la traducción.')
TOKENS = ''
README_LINE = ('**Libro de texto:** _[Conjuntos, lógica, computación](textbooks/sets-logic-computation)_, la traducción de _Sets, Logic, Computation_ de Richard Zach: '
  '[versión para pantalla (PDF)](https://github.com/KokunoYumeto/OpenLogic-es/releases/latest/download/slc-screen-es.pdf), '
  '[versión para imprimir (PDF)](https://github.com/KokunoYumeto/OpenLogic-es/releases/latest/download/slc-print-es.pdf), '
  '[cubierta (PDF)](https://github.com/KokunoYumeto/OpenLogic-es/releases/latest/download/slc-print-cover-es.pdf).')
# the Spanish title and subtitle are longer than the English ones: smaller type on the covers
COVER_SCREEN = r'\renewcommand*{\OLPtitlecoverfont}{\fontsize{40pt}{44pt}\sffamily\bfseries}\renewcommand*{\OLPsubtitlecoverfont}{\fontsize{21pt}{24pt}\sffamily\bfseries}'
COVER_PRINT = r'\renewcommand*{\OLPtitlecoverfont}{\fontsize{52pt}{56pt}\sffamily\bfseries}\renewcommand*{\OLPsubtitlecoverfont}{\fontsize{21pt}{24pt}\sffamily\bfseries}'

PREFACE = r'''\chapter{Prefacio}

Este libro es una introducción a la metalógica, dirigida especialmente a
estudiantes de informática y de filosofía. La «metalógica» se llama así
porque es la disciplina que estudia la lógica misma. La lógica
propiamente dicha se ocupa de los cánones de la inferencia válida, y su
versión simbólica o formal presenta esos cánones mediante lenguajes
formales, como los de la lógica proposicional y la lógica de primer
orden. La metalógica investiga las propiedades de estos lenguajes y de
los cánones de inferencia correcta que los usan. Estudia cuestiones como
la manera de dar un significado preciso a las expresiones de estos
lenguajes formales, la manera de justificar los cánones de la inferencia
válida y cuáles son las propiedades de diversos sistemas de
!!{derivation}, incluidas sus propiedades computacionales. Estas
cuestiones son importantes e interesantes por sí mismas, porque los
lenguajes y los sistemas de !!{derivation} que se investigan se aplican
en muchos ámbitos distintos ---sobre todo en matemáticas, filosofía,
informática y lingüística---, pero también sirven como ejemplos de cómo
estudiar los sistemas formales en general. Los lenguajes lógicos que
estudiamos aquí no son los únicos que interesan. Por ejemplo, a
lingüistas y filósofos les interesan lenguajes mucho más complicados que
los de la lógica proposicional y de primer orden, y a los informáticos
les interesan \emph{tipos} de lenguajes completamente distintos, como los
lenguajes de programación. Y los métodos que discutimos ---cómo dar una
semántica para lenguajes formales, cómo demostrar resultados sobre
lenguajes formales, cómo investigar las propiedades de los lenguajes
formales--- también se aplican en esos casos.

Como toda disciplina, la metalógica tiene a la vez un conjunto de
resultados o hechos y un acervo de métodos y técnicas, y este texto
cubre ambos. Muchos estudiantes no necesitarán conocer fuera de este
curso todos los resultados que discutimos, pero sí necesitarán y usarán
los métodos con los que los establecemos. El teorema de
L\"owenheim-Skolem, por ejemplo, no aparece a menudo en informática,
pero los métodos que usamos para demostrarlo sí. Por otra parte, muchos
de los resultados que discutimos son relevantes para ciertos debates,
por ejemplo en la filosofía de la ciencia y en la metafísica. Puede que
los estudiantes de filosofía no necesiten saber demostrar estos
resultados fuera de este curso, pero sí necesitan entender qué dicen
---y en realidad solo se \emph{entienden} estos resultados si se han
pensado a fondo las definiciones y las demostraciones necesarias para
establecerlos---. Estas son, en parte, las razones por las que los
resultados y los métodos que cubre este texto son materia de estudio
recomendada ---en algunos casos incluso obligatoria--- para estudiantes
de informática y de filosofía.

El material se divide en tres partes. La \olref[sfr][][]{part} se ocupa
de la teoría de conjuntos. Históricamente, la lógica y la metalógica
están muy estrechamente ligadas a lo que se llama los «fundamentos de
la matemática». Los fundamentos de la matemática tratan de cómo deben
entenderse, en último término, objetos matemáticos como los enteros, los
números racionales y reales, las funciones, los espacios, etc. La teoría
de conjuntos ofrece una respuesta (hay otras), y por eso la teoría de
conjuntos y la lógica se han estudiado desde hace mucho una junto a la
otra. Los conjuntos, las relaciones y las funciones están además
presentes en cualquier tipo de investigación formal, no solo en
matemáticas, sino también en informática y en algunos de los rincones
más técnicos de la filosofía. Desde luego, para formular y demostrar
resultados sobre la semántica y la teoría de la demostración de la
lógica y sobre los fundamentos de la computabilidad es imprescindible
disponer de una terminología con la que hacerlo. Por ejemplo, hablaremos
de conjuntos de expresiones, de las relaciones de consecuencia y de
derivabilidad, de interpretaciones de los símbolos de predicado (que
resultan ser relaciones), de funciones computables y de diversas
relaciones entre ellas y construcciones que las usan. Será bueno
disponer de símbolos abreviados para todo esto y pensar a fondo las
propiedades generales de los conjuntos, las relaciones y las funciones.
Si no está acostumbrado a pensar matemáticamente y a formular
demostraciones matemáticas, considere la primera parte, sobre teoría de
conjuntos, como un campo de entrenamiento: se darán todas las
definiciones básicas, y con ellas daremos demostraciones cada vez más
complicadas. Tenga en cuenta que entender estas demostraciones ---y ser
capaz de encontrarlas y formularlas por sí mismo--- es quizá más
importante que entender los resultados, sobre todo en la primera parte.
Si el pensamiento matemático es nuevo para usted, es importante que
piense a fondo los ejemplos y los problemas.

Aun así, en la primera parte estableceremos un resultado importante.
Este resultado ---el teorema de Cantor--- se apoya en uno de los ejemplos
más llamativos de análisis conceptual que puedan encontrarse en
cualquier ciencia: el análisis del infinito debido a Cantor. El infinito
ha desconcertado durante siglos tanto a matemáticos como a filósofos.
Hasta Cantor, nadie sabía cómo pensarlo adecuadamente. Muchos incluso
consideraban un error pensar en él, y creían que la noción misma de una
colección infinita era incoherente. Cantor hizo del infinito un tema con
el que se puede trabajar de manera coherente, y desarrolló toda una
teoría de las colecciones infinitas ---y de los números infinitos con
los que podemos medir los tamaños de las colecciones infinitas---.
Mostró que hay distintos niveles de infinito. Esta teoría de los números
«transfinitos» es bella e intrincada, y no nos adentraremos mucho en
ella; pero podremos mostrar que hay distintos niveles de infinito, en
concreto, que hay niveles de infinito «numerables» y «no numerables».
Este resultado tiene aplicaciones importantes, pero es además
justamente el tipo de resultado que cualquier matemático, informático o
filósofo que se precie debería conocer.

En la \olref[fol][][]{part} pasamos a la lógica de primer orden.
Definiremos el lenguaje de la lógica de primer orden y su semántica, es
decir, qué son las estructuras de primer orden y cuándo una oración de
la lógica de primer orden es verdadera en una estructura. Esto nos
permitirá hacer dos cosas importantes: (1)~Podremos definir, con
precisión matemática, cuándo una oración es consecuencia lógica de otra.
(2)~Podremos también considerar cómo las relaciones que forman una
estructura de primer orden quedan descritas ---caracterizadas--- por las
oraciones que son verdaderas en ellas. Esto nos lleva, en particular, a
una discusión del método axiomático, en el que se usan oraciones de
lenguajes de primer orden para caracterizar ciertas clases de
estructuras. A continuación nos ocupará la teoría de la demostración, y
consideraremos la versión original del cálculo de secuentes y de la
deducción natural tal como las definió Gerhard Gentzen en la década de
1930. (Puede que su profesor decida tratar solo una de ellas; entonces
toda referencia a «!!{derivation}s» y a la «derivabilidad» se referirá
al sistema que haya elegido.) La noción semántica de consecuencia y la
noción sintáctica de derivabilidad nos dan dos maneras completamente
distintas de precisar la idea de que una oración puede seguirse de
otras. Los teoremas de corrección y de completitud unen estas dos
caracterizaciones. En particular, demostraremos el teorema de
completitud de G\"odel, según el cual, siempre que una oración es
consecuencia semántica de otras, es también !!{derivable} a partir de
ellas. Una formulación equivalente es: si una colección de oraciones es
consistente ---en el sentido de que de ellas no puede demostrarse nada
contradictorio---, entonces hay una estructura que las hace todas
verdaderas.

La segunda formulación del teorema de completitud es quizá la más
sorprendente. Por la época en que G\"odel demostró este resultado (en
1929), el matemático alemán David Hilbert sostenía, como es bien sabido,
que la consistencia (es decir, la ausencia de contradicción) es todo lo
que requiere la existencia matemática. En otras palabras, siempre que un
matemático pueda describir de manera coherente una estructura o una
clase de estructuras, debería tener derecho a creer en la existencia de
tales estructuras. En aquel momento, a muchos esta idea les pareció
absurda: del mero hecho de que se pueda describir una estructura sin
contradecirse no se sigue, sin duda, que tal estructura exista
realmente. Pero eso es exactamente lo que dice el teorema de completitud
de G\"odel. Además de este aspecto paradójico ---y sin duda
filosóficamente intrigante---, el teorema de completitud tiene también
dos aplicaciones importantes que nos permiten demostrar otros resultados
sobre la existencia de estructuras que hacen verdaderas unas oraciones
dadas. Son los teoremas de compacidad y de L\"owenheim-Skolem.

En la \olref[tur][][]{part} relacionamos la lógica con la
computabilidad. También aquí hay una relación histórica: David Hilbert
había planteado como problema fundamental de la lógica encontrar un
método mecánico que decidiera, de una oración dada de la lógica, si
tiene una demostración. Tal método existe, por supuesto, para la lógica
proposicional: basta con comprobar todas las tablas de verdad, y como
solo hay un número finito de ellas, el método acaba dando una respuesta
correcta. Un método tan directo no es posible para la lógica de primer
orden, porque el número de estructuras posibles es infinito (y las
propias estructuras pueden ser infinitas). Durante años, los lógicos
trabajaron para encontrar métodos más ingeniosos. Alonzo Church y Alan
Turing establecieron finalmente que no existe tal método. Para ello fue
necesario dar primero una definición precisa de lo que es, en general,
un método mecánico. Si se hubiera propuesto un procedimiento de
decisión, presumiblemente se habría reconocido como un método efectivo.
Para demostrar que no existe ningún método efectivo, hay que definir
primero qué es un «método efectivo» y dar una demostración de
imposibilidad a partir de esa definición. Eso es lo que hizo Turing:
propuso la idea de una máquina de Turing\footnote{Turing, por supuesto,
no la llamó así.} como modelo matemático de lo que un procedimiento
mecánico puede, en principio, hacer. Este es otro ejemplo de un
\emph{análisis conceptual} de un concepto informal mediante herramientas
matemáticas; y tiene quizá para la informática la misma importancia que
el análisis del infinito de Cantor tiene para las matemáticas. Nuestra
última gran tarea será la demostración de dos teoremas de imposibilidad:
mostraremos que el llamado «problema de la parada» no puede resolverse
con máquinas de Turing y, por último, que el «problema de decisión» de
Hilbert (para la lógica) tampoco.

Este texto es matemático en el sentido de que discutimos definiciones
matemáticas y demostramos nuestros resultados matemáticamente. Pero no
es matemático en el sentido de que requiera amplios conocimientos
matemáticos previos. Nada en este texto requiere conocimientos de
álgebra, trigonometría o cálculo. Hemos hecho un esfuerzo especial por
no requerir tampoco ninguna familiaridad con la manera de trabajar de
las matemáticas: de hecho, parte del objetivo es \emph{desarrollar} los
tipos de razonamiento y las habilidades de demostración necesarios para
entender y demostrar nuestros resultados. La organización del texto
sigue las convenciones matemáticas, por una razón: esas convenciones se
han desarrollado porque la claridad y la precisión son especialmente
importantes, y así, por ejemplo, es fundamental saber cuándo algo se
afirma como conclusión de un argumento, se ofrece como razón de otra
cosa o pretende introducir vocabulario nuevo. Por eso seguimos las
convenciones matemáticas y llamamos «definiciones» a los pasajes que se
usan para introducir terminología o símbolos nuevos, y «teoremas»,
«proposiciones», «lemas» o «corolarios» a los que recogen un resultado o
hallazgo. Aparte de estas convenciones, usaremos los métodos de
demostración lógica que quizá ya le resulten familiares de un primer
curso de lógica, y también haremos un uso extenso del método de
\emph{inducción} para demostrar resultados. Dos capítulos del apéndice
están dedicados a estos métodos de demostración.

\paragraph{Notas para profesores} El material de este libro es adecuado
para un segundo curso de lógica formal de un semestre. Yo lo cubro en
12 semanas en Logic~II, en la Universidad de Calgary, aunque no lo trato
todo con tanto detalle como en este libro. Por ejemplo, normalmente solo
hablo de la deducción natural y dejo fuera las demostraciones detalladas
de la completitud para la identidad. Los estudiantes han cursado
Logic~I, que normalmente se enseña con
\emph{\href{https://forallx.openlogicproject.org}{forall x: Calgary}},
que usa las mismas reglas de deducción natural, aunque en formato de
Fitch.

La versión más reciente de este libro está disponible en PDF en
\href{https://slc.openlogicproject.org}{slc.openlogicproject.org}, pero
cambia con frecuencia. La licencia CC BY le da derecho a descargar y
distribuir el libro usted mismo. Para asegurarse de que todos sus
estudiantes tengan la misma versión del libro durante todo el periodo en
que lo use, debería hacerlo: suba a su plataforma de aprendizaje el PDF
que decida usar, en lugar de dar a sus estudiantes solo el enlace.
También puede encargar a su librería que imprima los PDF, aunque algunas
librerías podrán comprar y tener en existencia los libros de tapa
blanda disponibles en Amazon.

La sintaxis, la semántica y los sistemas de demostración de la lógica de
primer orden cuentan con el apoyo de \emph{Carnap}
(\href{https://carnap.io}{carnap.io}), la aplicación gratuita en línea
para la enseñanza de la lógica de Graham Leach-Krouse. Permite entregar
y corregir automáticamente ejercicios como !!{derivation}s de deducción
natural y del cálculo de secuentes, dar estructuras para teorías
sencillas y ejercicios de formalización. Hay también un simulador de
máquinas de Turing en
\href{https://turing.openlogicproject.org}{turing.openlogicproject.org}
que puede usarse para ilustrar el material de la \olref[tur][][]{part}.
Los ejemplos que se encuentran allí están ya cargados en el simulador.
'''

SUMMARIES = {
1: r'''Un \emph{conjunto} es una colección de objetos, los elementos del
conjunto. Escribimos $x \in A$ si $x$~es un elemento de~$A$. Los
conjuntos son \emph{extensionales}: están completamente determinados por
sus elementos. Los conjuntos se especifican \emph{enumerando}
explícitamente sus elementos o dando una propiedad que comparten sus
elementos (\emph{abstracción}). La extensionalidad significa que el
orden o la manera de enumerar o especificar los elementos de un conjunto
no importa. Para demostrar que $A$ y~$B$ son el mismo conjunto
($A = B$) hay que demostrar que todo elemento de~$X$ es un elemento
de~$Y$, y viceversa.

Entre los conjuntos importantes están los números naturales ($\Nat$),
enteros ($\Int$), racionales ($\Rat$) y reales ($\Real$), pero también
las \emph{cadenas} ($X^*$) y las \emph{secuencias} infinitas
($X^\omega$) de objetos. $A$~es un \emph{subconjunto} de $B$,
$A \subseteq B$, si todo elemento de $A$ lo es también de~$B$. La
colección de todos los subconjuntos de un conjunto~$B$ es a su vez un
conjunto, el \emph{conjunto potencia} $\Pow{B}$ de~$B$. Podemos formar
la \emph{unión} $A \cup B$ y la \emph{intersección} $A \cap B$ de
conjuntos. Un \emph{par ordenado} $\tuple{x, y}$ consta de dos objetos
$x$ e~$y$, pero en ese orden concreto. Los pares $\tuple{x, y}$ y
$\tuple{y, x}$ son pares distintos (salvo que $x = y$). El conjunto de
todos los pares $\tuple{x, y}$ con $x \in A$ e $y \in B$ se llama el
\emph{producto cartesiano}~$A \times B$ de $A$ y $B$. Escribimos $A^2$
para $A \times A$; así, por ejemplo, $\Nat^2$ es el conjunto de los
pares de números naturales.
''',
2: r'''Una \emph{relación}~$R$ en un conjunto~$A$ es una manera de relacionar
elementos de~$A$. Escribimos $Rxy$ si la relación \emph{se da} entre $x$
e~$y$. Formalmente, podemos considerar $R$ como el conjunto de los pares
$\tuple{x,y} \in A^2$ tales que~$Rxy$. Ser menor que, mayor que, igual
a, dividir exactamente a, tener la misma longitud que, ser subconjunto
de y tener el mismo tamaño que son ejemplos importantes de relaciones
(en conjuntos de números, de cadenas o de conjuntos). Los \emph{grafos}
son una manera general de representar visualmente las relaciones. Pero
un grafo puede verse también como una relación binaria (la relación de
\emph{arista}) junto con el conjunto subyacente de \emph{vértices}.

Algunas relaciones comparten ciertos rasgos que las hacen especialmente
interesantes o útiles. Una relación~$R$ es \emph{reflexiva} si todo está
$R$-relacionado consigo mismo; \emph{simétrica}, si junto con $Rxy$ se da
también $Ryx$ para cualesquiera $x$ e $y$; y \emph{transitiva} si $Rxy$ y
$Ryz$ garantizan~$Rxz$. Las relaciones que tienen estas tres
propiedades son las \emph{relaciones de equivalencia}. Una relación es
\emph{antisimétrica} si $Rxy$ y $Ryx$ garantizan~$x=y$. Los
\emph{órdenes parciales} son las relaciones reflexivas, antisimétricas y
transitivas. Un \emph{orden lineal} es cualquier orden parcial que
cumple que, para cualesquiera $x$ e~$y$, o bien $Rxy$, o bien $x=y$, o
bien $Ryx$. (En general, una relación con esta propiedad es
\emph{conexa}.)

Como las relaciones son conjuntos (de pares), se puede operar con ellas
como con conjuntos (por ejemplo, podemos formar la unión y la
intersección de relaciones). También podemos encadenarlas
(\emph{producto relativo}~$R \mid S$). Si formamos el producto relativo
de~$R$ consigo misma un número arbitrario de veces, obtenemos la
\emph{clausura transitiva}~$R^+$ de~$R$.
''',
3: r'''Una \emph{función}~$f\colon A \to B$ asigna a cada elemento del
\emph{dominio}~$A$ un único elemento del \emph{codominio}~$B$. Si
$x \in A$, al $y$ que~$f$ asigna a $x$ lo llamamos el
\emph{valor}~$f(x)$ de $f$~para el \emph{argumento}~$x$. Si $A$ es un
conjunto de pares, podemos pensar que la función~$f$ toma dos
argumentos. La \emph{imagen}~$\ran{f}$ de~$f$ es el subconjunto de~$B$
formado por todos los valores de~$f$.

Si $\ran{f} = B$, se dice que $f$ es \emph{sobreyectiva}. El
valor~$f(x)$ es único en el sentido de que $f$ asigna a $x$ un solo
$f(x)$, nunca más de uno. Si $f(x)$ es además único en el sentido de que
no hay dos argumentos distintos que se asignen al mismo valor, se dice
que $f$ es \emph{inyectiva}. Las funciones que son a la vez inyectivas y
sobreyectivas se llaman \emph{biyectivas}.

Las funciones biyectivas tienen una única \emph{función
inversa}~$f^{-1}$. Las funciones también pueden encadenarse: la función
$(g \circ f)$ es la \emph{composición} de $f$ con $g$. Las composiciones
de funciones inyectivas son inyectivas, las de funciones sobreyectivas
son sobreyectivas, y $(f^{-1} \circ f)$ es la función identidad.

Si relajamos la exigencia de que $f$ tenga un valor para cada
$x \in A$, obtenemos la noción de \emph{función parcial}. Si
$f\colon A \pto B$ es parcial, decimos que $f(x)$ está \emph{definida},
$f(x) \fdefined$, si $f$ tiene un valor para el argumento~$x$, y en caso
contrario decimos que $f(x)$ \emph{no está definida},
$f(x) \fundefined$. A toda función (parcial)~$f$ se le asocia el
\emph{grafo}~$R_f$ de $f$, la relación que se da si y solo si
$f(x) = y$.
''',
4: r'''El tamaño de un conjunto~$A$ puede medirse con un número natural si el
conjunto es finito, y los tamaños pueden compararse comparando esos
números. Si los conjuntos son infinitos, las cosas son más complicadas.
El primer nivel de infinito es el de los conjuntos \emph{infinitos
numerables}. Un conjunto~$A$ es numerable si sus elementos pueden
disponerse en una \emph{enumeración}, una lista infinita en un solo
sentido, es decir, cuando hay una función sobreyectiva
$f\colon \PosInt \to A$. Es infinito numerable si es numerable pero no
finito. El \emph{método de zigzag} de Cantor muestra que el conjunto de
los pares de elementos de conjuntos infinitos numerables es también
numerable; y esto puede usarse para mostrar que incluso el conjunto de
los números racionales~$\Rat$ es numerable.

Hay, sin embargo, conjuntos infinitos que no son numerables: estos
conjuntos se llaman \emph{no numerables}. Hay dos maneras de mostrar que
un conjunto es no numerable: directamente, mediante un \emph{argumento
diagonal}, o por \emph{reducción}. Para dar un argumento diagonal,
suponemos que el conjunto~$A$ en cuestión es numerable y usamos una
enumeración hipotética para definir un elemento de~$A$ que, por la
manera misma en que lo definimos, es con seguridad distinto de todos los
elementos de la enumeración. Así que, después de todo, la enumeración no
puede ser una enumeración de todo~$A$, y hemos mostrado que no puede
existir ninguna enumeración de~$A$. Una reducción muestra que $A$ es no
numerable asociando cada elemento de~$A$, de manera sobreyectiva, con un
elemento de algún conjunto~$B$ que ya se sabe no numerable. Si esto es
posible, una enumeración hipotética de $A$ daría una enumeración de~$B$.
Como $B$ es no numerable, no puede existir ninguna enumeración de~$A$.

En general, los conjuntos infinitos pueden compararse por su tamaño: $A$
y $B$ tienen el mismo tamaño, o son \emph{equinumerosos}, si hay una
biyección entre ellos. También podemos definir que $A$ no es mayor
que~$B$ ($\cardle{A}{B}$) si hay una función inyectiva de $A$ en~$B$.
Por el teorema de Schr\"oder-Bernstein, esto proporciona de hecho un
orden de tamaños de los conjuntos infinitos. Por último, el
\emph{teorema de Cantor} dice que, para cualquier $A$,
$\cardless{A}{\Pow{A}}$. Esto generaliza nuestro resultado de que
$\Pow{\PosInt}$ es no numerable, y muestra que no hay solo dos, sino
infinitos niveles de infinito.
''',
6: r'''Un \emph{lenguaje de primer orden} consta de símbolos de
\emph{constante}, de \emph{función} y de \emph{predicado}. Los símbolos
de función y de constante toman un número especificado de argumentos.
En el \emph{lenguaje de la aritmética}, por ejemplo, tenemos un único
símbolo de constante~$\Obj 0$, un símbolo de función monádico $\prime$,
dos símbolos de función diádicos~$+$ y $\times$, y un símbolo de
predicado diádico~$<$. A partir de las \emph{variables} y de los
símbolos de constante y de función formamos los \emph{términos} de un
lenguaje. A partir de los términos de un lenguaje, junto con sus
símbolos de predicado y el \emph{símbolo de identidad}~$\eq$, formamos
las \emph{fórmulas atómicas}. Y a partir de estas, con las conectivas
lógicas $\lnot$, $\lor$, $\land$, $\lif$, $\liff$ y los cuantificadores
$\lforall$ y $\lexists$, formamos sus fórmulas. Como al formar términos
y fórmulas tenemos cuidado de incluir siempre los paréntesis
necesarios, siempre hay exactamente una manera de leer una fórmula.
Esto permite definir cosas por inducción sobre la estructura de las
fórmulas.

Las apariciones de variables en las fórmulas están a veces gobernadas
por un cuantificador correspondiente: si una variable aparece en el
\emph{alcance} de un cuantificador, se considera \emph{ligada}; en caso
contrario, \emph{libre}. Todos estos conceptos tienen definiciones
inductivas, y también definimos inductivamente la operación de
\emph{sustitución} de una variable por un término en una fórmula. Las
fórmulas sin apariciones de variables libres se llaman
\emph{oraciones}.
''',
7: r'''La \emph{semántica} de un lenguaje de primer orden viene dada por una
\emph{estructura} para ese lenguaje. Consta de un \emph{dominio}, y a
cada símbolo de constante se le asignan elementos de ese dominio. Los
símbolos de función se interpretan mediante funciones, y los símbolos
de relación, mediante relaciones en el dominio. Una función del conjunto
de las variables en el dominio es una \emph{asignación de variables}. La
relación de \emph{satisfacción} relaciona estructuras, asignaciones de
variables y fórmulas; $\Sat{M}{!A}[s]$ se define por inducción sobre la
estructura de~$!A$. $\Sat{M}{!A}[s]$ depende solo de la interpretación
de los símbolos que efectivamente aparecen en~$!A$ y, en particular, no
depende de $s$ si $!A$ no contiene variables libres. Así, si $!A$ es una
oración, $\Sat{M}{!A}$ si $\Sat{M}{!A}[s]$ para alguna (o para toda)~$s$.

La relación de satisfacción es la base de todas las nociones semánticas.
Una oración es \emph{válida}, $\Sat{{}}{!A}$, si se satisface en toda
estructura. Una oración $!A$ es \emph{consecuencia lógica} de un
conjunto de oraciones~$\Gamma$, $\Gamma \Entails !A$, si y solo si
$\Sat{M}{!A}$ para todas las $\Struct{M}$ que satisfacen todas las
oraciones de~$\Gamma$. Un conjunto~$\Gamma$ es \emph{satisfacible} si y
solo si hay alguna estructura que satisface todas las oraciones
de~$\Gamma$; en caso contrario, es \emph{insatisfacible}. Estas nociones
están relacionadas entre sí; por ejemplo, $\Gamma \Entails !A$ si y solo
si $\Gamma \cup \{\lnot !A\}$ es insatisfacible.
''',
8: r'''En cierto sentido, los conjuntos de oraciones describen las estructuras
en las que son conjuntamente verdaderas; esas estructuras son sus
\emph{modelos}. A la inversa, si partimos de una estructura o de un
conjunto de estructuras, puede interesarnos el conjunto de las oraciones
de las que son modelos; esta es la \emph{teoría} de la estructura o del
conjunto de estructuras. Todo conjunto de oraciones de este tipo tiene
la propiedad de que toda oración que es consecuencia lógica de ellas
está ya en el conjunto: son \emph{cerrados}. Más en general, llamamos
teoría a un conjunto $\Gamma$ si es cerrado bajo la consecuencia
lógica, y decimos que $\Gamma$ está \emph{axiomatizado} por~$\Delta$ si
$\Gamma$ consta de todas las oraciones que son consecuencia lógica
de~$\Delta$.

Las matemáticas ofrecen muchos ejemplos de teorías, por ejemplo, las
teorías de los órdenes lineales, de los grupos o las teorías de la
aritmética, como la teoría axiomatizada por los axiomas de Peano. Pero
hay también muchos ejemplos de teorías importantes en otras
disciplinas; por ejemplo, las bases de datos relacionales pueden verse
como teorías, y la metafísica se ocupa de teorías de la relación de ser
parte de, que pueden axiomatizarse.

Una cuestión importante al plantear una teoría para su estudio es si su
lenguaje es lo bastante expresivo como para permitirnos formular todo
aquello de lo que queremos que hable la teoría, y otra es si es lo
bastante fuerte como para demostrar lo que queremos que demuestre. Para
\emph{expresar} una relación necesitamos una fórmula con el número
requerido de variables libres. En la \emph{teoría de conjuntos} solo
tenemos $\in$ como símbolo de relación, pero nos permite expresar
$x \subseteq y$ mediante $\lforall[u][(u \in x \lif u \in y)]$. La
\emph{teoría de conjuntos de Zermelo-Fraenkel}~$\Log{ZFC}$ es, de hecho,
lo bastante fuerte tanto para expresar (casi) toda afirmación
matemática como para demostrar (casi) todo teorema matemático, usando un
puñado de axiomas y una cadena de definiciones cada vez más complicadas,
como la de~$\subseteq$.
''',
10: r'''Los \emph{sistemas de demostración} ofrecen métodos puramente
sintácticos para caracterizar la consecuencia y la compatibilidad entre
oraciones. El \emph{cálculo de secuentes} es uno de esos sistemas de
demostración. Una \emph{derivación} en él consiste en un árbol de
secuentes (un secuente $\Gamma \Sequent \Delta$ consta de dos secuencias
de fórmulas separadas por~$\Sequent$). Los secuentes situados más arriba
en !!a{derivation} son \emph{secuentes iniciales} de la forma
$!A \Sequent !A$. Todos los demás secuentes, para que la !!{derivation}
sea correcta, deben estar correctamente justificados por alguna de
varias \emph{reglas de inferencia}. Estas vienen por pares: para cada
conectiva y cada cuantificador, una regla para operar en el lado
izquierdo y otra para el lado derecho de un secuente. Por ejemplo, si un
secuente $\Gamma \Sequent \Delta, !A \lif !B$ está justificado por la
regla $\RightR{\lif}$, el secuente precedente (la \emph{premisa})
debe ser $!A, \Gamma \Sequent \Delta, !B$. Algunas reglas permiten también
modificar el orden o el número de las oraciones de un secuente; por
ejemplo, la regla \RightR{\Exchange} permite intercambiar dos fórmulas
del lado derecho de un secuente.

Si hay !!a{derivation} del secuente $\quad \Sequent !A$, decimos que $!A$
es un \emph{teorema} y escribimos~$\Proves !A$. Si hay !!a{derivation}
de $\Gamma_0 \Sequent !A$ en la que toda $!B$ de $\Gamma_0$ está
en~$\Gamma$, decimos que $!A$ es \emph{derivable a partir de}~$\Gamma$
y escribimos $\Gamma \Proves !A$. Si hay !!a{derivation} de
$\Gamma_0 \Sequent \quad$ en la que toda $!B$ de $\Gamma_0$ está
en~$\Gamma$, decimos que $\Gamma$ es \emph{inconsistente}; en caso
contrario, \emph{consistente}. Estas nociones están relacionadas entre
sí; por ejemplo, $\Gamma \Proves !A$ si y solo si
$\Gamma \cup \{\lnot !A\}$ es inconsistente. También están relacionadas
con las nociones semánticas correspondientes; por ejemplo, si
$\Gamma \Proves !A$, entonces $\Gamma \Entails !A$. Esta propiedad de
los sistemas de demostración ---lo que puede derivarse de $\Gamma$ es
con seguridad consecuencia lógica de~$\Gamma$--- se llama
\emph{corrección}. El \emph{teorema de corrección} se demuestra por
inducción sobre la longitud de las !!{derivation}s, mostrando que cada
inferencia individual preserva la validez del secuente conclusión
siempre que los secuentes premisa sean válidos.
''',
11: r'''Los \emph{sistemas de demostración} ofrecen métodos puramente
sintácticos para caracterizar la consecuencia y la compatibilidad entre
oraciones. La \emph{deducción natural} es uno de esos sistemas de
demostración. Una \emph{derivación} en ella consiste en un árbol de
fórmulas. Las fórmulas situadas más arriba en !!a{derivation} son
\emph{supuestos}. Todas las demás fórmulas, para que la !!{derivation}
sea correcta, deben estar correctamente justificadas por alguna de
varias \emph{reglas de inferencia}. Estas vienen por pares: una regla de
introducción y una de eliminación para cada conectiva y cada
cuantificador. Por ejemplo, si una fórmula~$!A$ está justificada por una
regla $\Elim{\lif}$, las fórmulas precedentes (las \emph{premisas})
deben ser $!B \lif !A$ y $!B$ (para alguna~$!B$). Algunas reglas de
inferencia permiten además \emph{descargar} supuestos. Por ejemplo, si
$!A \lif !B$ se infiere de $!B$ mediante $\Intro{\lif}$, cualquier
aparición de~$!A$ como supuesto en la !!{derivation} que lleva a la
premisa~$!B$ puede descargarse, y recibe una etiqueta que se anota
también en la inferencia.

Si hay !!a{derivation} con fórmula final~$!A$ y todos los supuestos
están descargados, decimos que $!A$ es un \emph{teorema} y
escribimos~$\Proves !A$. Si todos los supuestos no descargados están en
algún conjunto~$\Gamma$, decimos que $!A$ es \emph{derivable a partir
de}~$\Gamma$ y escribimos $\Gamma \Proves !A$. Si
$\Gamma \Proves \lfalse$, decimos que $\Gamma$ es
\emph{inconsistente}; en caso contrario, \emph{consistente}. Estas
nociones están relacionadas entre sí; por ejemplo, $\Gamma \Proves !A$
si y solo si $\Gamma \cup \{\lnot !A\}$ es inconsistente. También están
relacionadas con las nociones semánticas correspondientes; por ejemplo,
si $\Gamma \Proves !A$, entonces $\Gamma \Entails !A$. Esta propiedad de
los sistemas de demostración ---lo que puede derivarse de $\Gamma$ es
con seguridad consecuencia lógica de~$\Gamma$--- se llama
\emph{corrección}. El \emph{teorema de corrección} se demuestra por
inducción sobre la longitud de las !!{derivation}s, mostrando que cada
inferencia individual preserva que su conclusión sea consecuencia
lógica de los supuestos abiertos, siempre que sus premisas sean
consecuencia lógica de sus supuestos no descargados.
''',
12: r'''El \emph{teorema de completitud} es el recíproco del \emph{teorema de
  corrección}. En una de sus formas afirma que si $\Gamma \Entails !A$,
entonces $\Gamma \Proves !A$; en otra, que si $\Gamma$ es consistente,
entonces es satisfacible. Demostramos la segunda forma (y derivamos la
primera a partir de la segunda). La demostración es complicada y
requiere varios pasos. Partimos de un conjunto consistente~$\Gamma$.
Primero añadimos infinitos símbolos de constante nuevos~$c_i$, así como
fórmulas de la forma $\lexists[x][!A(x)] \lif !A(c)$, donde cada
fórmula~$!A(x)$ con una variable libre del lenguaje ampliado se empareja
con una de las constantes nuevas. El resultado es un conjunto
consistente \emph{saturado} de oraciones que contiene a~$\Gamma$. Sigue
siendo consistente. Ahora tomamos ese conjunto y lo ampliamos hasta un
\emph{conjunto completo y consistente}. Un conjunto completo y
consistente tiene la agradable propiedad de que, para cualquier
oración~$!A$, o bien $!A$ o bien $\lnot !A$ está en el conjunto (pero
nunca ambas). Como partimos de un conjunto saturado, tenemos ahora un
conjunto de oraciones~$\Gamma^*$ saturado, completo y consistente que
incluye a~$\Gamma$. A partir de este conjunto es posible definir una
estructura~$\Struct{M}$ tal que $\Sat{M(\Gamma^*)}{!A}$ si y solo si
$!A \in \Gamma^*$. En particular, $\Sat{M(\Gamma^*)}{\Gamma}$, es decir,
$\Gamma$ es satisfacible. Si está presente $=$, la construcción es algo
más compleja.

Del teorema de completitud se siguen dos corolarios importantes. El
\emph{teorema de compacidad} afirma que $\Gamma \Entails !A$ si y solo
si $\Gamma_0 \Entails !A$ para algún $\Gamma_0 \subseteq \Gamma$ finito.
Una formulación equivalente es que $\Gamma$ es satisfacible si y solo si
todo $\Gamma_0 \subseteq \Gamma$ finito es satisfacible. El teorema de
compacidad es útil para demostrar la existencia de estructuras con
ciertas propiedades. Por ejemplo, podemos usarlo para mostrar que hay
modelos infinitos de toda teoría que tenga modelos finitos
arbitrariamente grandes. Esto significa, en particular, que la finitud
no puede expresarse en la lógica de primer orden. El segundo corolario,
el \emph{teorema de L\"owenheim-Skolem}, afirma que todo $\Gamma$
satisfacible tiene un modelo numerable. Muestra a su vez que la no
numerabilidad no puede expresarse en la lógica de primer orden.
''',
14: r'''Una \emph{máquina de Turing} es una especie de mecanismo de computación
idealizado. Consta de una \emph{cinta} infinita en un solo sentido,
dividida en casillas, cada una de las cuales puede contener un
\emph{símbolo} de un alfabeto fijado de antemano. La máquina funciona
moviendo un \emph{cabezal de lectura y escritura} a lo largo de la
cinta. Puede además estar en uno de un número fijado de antemano de
\emph{estados}. Las acciones del cabezal de lectura y escritura están
determinadas por un conjunto de instrucciones; cada instrucción depende
de que la máquina esté en un estado determinado y lea un símbolo
determinado, y especifica qué símbolo escribirá la máquina en la casilla
actual, si moverá el cabezal de lectura y escritura una casilla a la
izquierda, a la derecha o lo dejará donde está, y a qué estado pasará.
Si la cinta contiene una determinada \emph{entrada}, representada como
una secuencia de símbolos en la cinta, y se pone la máquina en el
estado inicial designado con el cabezal de lectura y escritura leyendo
la casilla situada más a la izquierda de la entrada, el conjunto de
instrucciones determinará paso a paso una secuencia de
\emph{configuraciones} de la máquina: contenido de la cinta, posición
del cabezal de lectura y escritura y estado de la máquina. Si la máquina
llega a una configuración en la que el conjunto de instrucciones no
contiene ninguna instrucción para la combinación actual de símbolo leído
y estado, la máquina \emph{se detiene}, y el contenido de la cinta es la
\emph{salida}.

Los números pueden representarse muy fácilmente como secuencias de
trazos en la cinta de una máquina de Turing. Decimos que una función
$\Nat \to \Nat$ es \emph{computable por Turing} si hay una máquina de
Turing que, siempre que se pone en marcha con la representación unaria
de~$n$ como entrada, acaba deteniéndose con la representación unaria
de~$f(n)$ en la cinta como salida. Se muestra con facilidad (o no con
tanta facilidad) que muchas funciones aritméticas conocidas son
computables por Turing. Se han propuesto muchos otros modelos de
computación además de las máquinas de Turing; y siempre ha resultado
que las funciones aritméticas computables en ellos son también
computables por Turing. Esto se considera un apoyo a la \emph{tesis de
Church-Turing}, según la cual toda función aritmética que puede
computarse efectivamente es computable por Turing.
''',
15: r'''Las máquinas de Turing están determinadas por sus conjuntos de
instrucciones, que son conjuntos finitos de quíntuplas (para cada estado
y símbolo leído, especifican el nuevo estado, el símbolo escrito y el
movimiento del cabezal). Los conjuntos finitos de quíntuplas son
numerables, de modo que hay una manera de asociar un número a cada
conjunto de instrucciones de una máquina de Turing. El \emph{índice} de
una máquina de Turing es el número asociado a su conjunto de
instrucciones según un esquema fijo de ese tipo. De esta manera podemos
«hablar de» las máquinas de Turing indirectamente, hablando de sus
índices.

Un problema importante sobre el comportamiento de las máquinas de
Turing es si acaban deteniéndose. Sea $h(e, n)$ la función que vale
$1$ si la máquina de Turing de índice~$e$ se detiene cuando se pone en
marcha con la entrada~$n$, y $0$ en caso contrario. Se llama la
\emph{función de parada}. La cuestión de si la función de parada es ella
misma computable por Turing se llama el \emph{problema de la parada}.
La respuesta es no: el problema de la parada es irresoluble. Esto se
establece mediante un argumento diagonal.

El problema de la parada es solo un ejemplo de una clase más amplia de
problemas de la forma «¿puede lograrse $X$ con máquinas de Turing?».
Otro problema central de la lógica es el \emph{problema de decisión de
la lógica de primer orden}: ¿hay una máquina de Turing que pueda decidir
si una oración dada es válida o no? Este famoso problema también se
resolvió negativamente: el problema de decisión es irresoluble. Esto se
establece mediante un argumento de reducción: podemos asociar a cada
máquina de Turing~$M$ y a cada entrada~$w$ una oración de primer
orden~$T(M, w) \lif E(M, w)$ que es válida si y solo si $M$ se detiene
cuando se pone en marcha con la entrada~$w$. Si el problema de decisión
fuera resoluble, podríamos usarlo, por tanto, para resolver el problema
de la parada.
''',
}

GLOSSARY_TEX = r'''\newglossaryentry{dtheorem}{
  name = {teorema de deducción},
  description = {Relaciona la consecuencia lógica y la derivabilidad de
    una oración a partir de un supuesto con las del condicional
    correspondiente. En su forma semántica
    (\olref[fol][syn][sem]{thm:sem-deduction}), afirma que
    $\Gamma \cup \{!A\} \Entails !B$ si y solo si $\Gamma \Entails !A
    \lif !B$. En su forma de teoría de la demostración, afirma que
    $\Gamma \cup \{!A\} \Proves !B$ si y solo si
    $\Gamma \Proves !A \lif !B$}}

\newglossaryentry{set-extensionality} {
  name={extensionalidad (de los conjuntos)},
  description={Los conjuntos $A$ y~$B$ son idénticos, $A = B$, si y solo
    si todo elemento de~$A$ es también elemento de~$B$, y viceversa
    (véase \olref[sfr][set][bas]{sec})}}

\newglossaryentry{sat-extensionality}{
        name = {extensionalidad (de la satisfacción)},
        description = {Que una fórmula~$!A$ se satisfaga o no depende
        solo de las asignaciones a los símbolos no lógicos y a las
        variables libres que efectivamente aparecen en~$!A$}}

\newglossaryentry{set} {
  name=conjunto,
  description={Una colección de objetos, considerada con independencia
    del modo en que se especifica, del orden de los objetos en el
    conjunto y de su multiplicidad (véase \olref[sfr][set][bas]{sec})} }

\newglossaryentry{symmetric} {
  name=simétrica,
  description={$R$ es simétrica si y solo si, siempre que $Rxy$, también
    $Ryx$ (véase \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{cp} {
  name=producto cartesiano,
  symbol = {\ensuremath{A \times B}},
  description={Conjunto de todos los pares de elementos de $A$ y $B$;
    $A \times B = \Setabs{\tuple{x, y}}{x \in A \text{ e } y \in B}$
    (véase \olref[sfr][set][pai]{sec})} }

\newglossaryentry{subset} {
  name=subconjunto,
  symbol = {\ensuremath{A \subseteq B}},
  description = {Un conjunto cada uno de cuyos elementos es elemento de
    un conjunto dado~$B$ (véase \olref[sfr][set][sub]{sec})}  }

\newglossaryentry{finsequence} {
  name = {secuencia (finita)},
  symbol = {\ensuremath{A^*}},
  description = {Una cadena finita de elementos de~$A$; un elemento de
    $A^n$ para algún $n$ (véase \olref[sfr][set][imp]{sec})}}

\newglossaryentry{infsequence} {
  name = {secuencia (infinita)},
  symbol = {\ensuremath{A^\omega}},
  description = {Una secuencia sin huecos y sin fin de elementos de~$A$;
    formalmente, una función $s\colon \PosInt \to A$ (véase
    \olref[sfr][set][imp]{sec})}}

\newglossaryentry{ps} {
  name=conjunto potencia,
  symbol = {\ensuremath{\Pow{A}}},
  description={El conjunto formado por todos los \glspl{subset} de un
    conjunto~$A$, $\Pow{A} = \Setabs{x}{x \subseteq A}$ (véase
    \olref[sfr][set][sub]{sec})} }

\newglossaryentry{union} {
  name=unión,
  symbol = {\ensuremath{A \cup B}},
  description={El conjunto de todos los elementos de $A$ y de $B$
    juntos: $A \cup B = \Setabs{x}{x \in A \lor x\in B}$ (véase
    \olref[sfr][set][uni]{sec})} }

\newglossaryentry{intersection} {
  name=intersección,
  symbol = {\ensuremath{A \cap B}},
  description={El conjunto de todas las cosas que son elementos tanto de
    $A$ como de~$B$: $A \cap B = \Setabs{x}{x \in A \land x\in B}$
    (véase \olref[sfr][set][uni]{sec})} }

\newglossaryentry{difference} {
  name=diferencia,
  symbol = {\ensuremath{A \setminus B}},
  description={el conjunto de todos los elementos de $A$ que no son
  también elementos de~$B$: $A \setminus B = \Setabs{x}{x \in A
    \text{ y } x \notin B}$ (véase \olref[sfr][set][uni]{sec})} }

\newglossaryentry{disjoint}{
  name=disjuntos,
  description={dos conjuntos sin elementos en común (véase
    \olref[sfr][set][uni]{sec})}}

\newglossaryentry{composition} {
  name=composición,
  symbol = {\ensuremath{g \circ f}},
  description={La función que resulta de «encadenar» $f$ y $g$;
    $(g \circ f)(x) = g(f(x))$ (véase \olref[sfr][fun][cmp]{sec})} }

\newglossaryentry{function} {
  name=función,
  plural=funciones,
  symbol = {\ensuremath{f \colon A \to B}},
  description={Una asignación a cada elemento de un \gls{fdomain}~$A$ de
    un elemento del codominio~$B$ (véase \olref[sfr][fun][bas]{sec})} }

\newglossaryentry{fdomain} {
  name = {dominio (de una función)},
  symbol = {\ensuremath{\dom{f}}},
  description = {El conjunto de objetos para los que está definida una
    función (parcial) (véase \olref[sfr][fun][bas]{sec})}}

\newglossaryentry{range}{
  name = imagen,
  symbol = {\ensuremath{\ran{f}}},
  description = {el subconjunto del codominio formado por los valores
    que $f$ efectivamente da; $\ran{f} = \Setabs{y \in B}{f(x) = y
      \text{ para algún $x \in A$}}$ (véase \olref[sfr][fun][bas]{sec})}}

\newglossaryentry{graph} {
  name=grafo (de una función),
  description={la relación $R_f \subseteq A \times B$ definida por
    $R_f = \Setabs{\tuple{x,y}}{f(x) = y}$, si $f\colon A \pto B$
    (véase \olref[sfr][fun][rel]{sec})} }

\newglossaryentry{inverse} {
  name=función inversa,
  description={Si $f\colon A \to B$ es una \gls{bijection},
    $f^{-1} \colon B \to A$ es la función tal que $f^-1(y)$ es el único
    $x \in A$ tal que $f(x) = y$ (véase \olref[sfr][fun][inv]{sec})} }

\newglossaryentry{pf} {
  name=función parcial,
    symbol = {\ensuremath{f \colon A \pto B}},
  description={Una función parcial es una asignación que asigna a cada
    elemento de~$A$ a lo sumo un elemento de~$B$. Si $f$ asigna un
    elemento de~$B$ a $x \in A$, $f(x)$ está definida, y en caso
    contrario no está definida (véase \olref[sfr][fun][par]{sec})} }

\newglossaryentry{tc} {
  name=clausura transitiva,
  symbol = {\ensuremath{R^+}},
  description={la menor relación \gls{transitive} que contiene a~$R$
    (véase \olref[sfr][rel][ops]{sec})} }

\newglossaryentry{ir} {
  name=relación inversa,
  symbol = {\ensuremath{R^{-1}}},
  description={La relación $R$ «dada la vuelta»;
    $R^{-1} = \Setabs{\tuple{y, x}}{\tuple{x, y} \in R}$ (véase
    \olref[sfr][rel][ops]{sec})} }

\newglossaryentry{preorder} {
  name=preorden,
  description={Una relación \gls{reflexive} y \gls{transitive} (véase
    \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{po} {
  name=orden parcial,
  description={Una relación \gls{reflexive}, \gls{anti-symmetric} y
    \gls{transitive} (véase \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{to} {
  name=orden total,
  description={véase \gls{lo}}}

\newglossaryentry{irreflexive} {
  name=irreflexiva,
  description={$R$ es irreflexiva si para ningún $x \in A$ se da $Rxx$
    (véase \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{asymmetric} {
  name=asimétrica,
  description={$R$ es asimétrica si no hay ningún par $x,y\in A$ tal que
    $Rxy$ y $Ryx$ (véase \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{so} {
  name=orden estricto,
  description={Una relación \gls{irreflexive}, \gls{asymmetric} y
    \gls{transitive} (véase \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{slo} {
  name=orden lineal estricto,
  description={Un \gls{so} conexo (véase
    \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{lo} {
  name=orden lineal,
  description={Un \gls{po} conexo (véase
    \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{br} {
  name=relación binaria,
  description={Un subconjunto de~$A^{2}$; escribimos $Rxy$ (o $xRy$) por
    $\tuple{x, y} \in R$ (véase \olref[sfr][rel][set]{sec})} }

\newglossaryentry{reflexive} {
  name=reflexiva,
  description={$R$ es reflexiva si y solo si, para todo $x \in A$, $Rxx$
    (véase \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{transitive} {
  name=transitiva,
  description={$R$ es transitiva si y solo si, siempre que $Rxy$ y $Ryz$,
    también $Rxz$ (véase \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{anti-symmetric} {
  name=antisimétrica,
  description={$R$ es antisimétrica si y solo si, siempre que $Rxy$ y
    $Ryx$, $x=y$; dicho de otro modo: si $x\neq y$, entonces no $Rxy$ o
    no $Ryx$ (véase \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{connected} {
  name=conexa,
  description={$R$ es conexa si para todos los $x, y\in A$ con
    $x \neq y$, o bien $Rxy$ o bien~$Ryx$ (véase
    \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{er} {
  name={relación de equivalencia},
  description={una relación reflexiva, simétrica y transitiva (véase
    \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{sf} {
  name={sobreyectiva},
  description={$f \colon A \to B$ es sobreyectiva si y solo si la imagen
    de~$f$ es todo~$B$, es decir, para todo $y \in B$ hay al menos un
    $x \in A$ tal que~$f(x) = y$ (véase \olref[sfr][fun][kin]{sec})} }

\newglossaryentry{if} {
  name={inyectiva},
  description={$f \colon A \to B$ es inyectiva si y solo si para cada
    $y \in B$ hay a lo sumo un $x \in A$ tal que~$f(x) = y$; de manera
    equivalente, si siempre que $x \neq x'$, entonces $f(x) \neq f(x')$
    (véase \olref[sfr][fun][kin]{sec})} }

\newglossaryentry{bijection} {
  name={biyección},
  description={Una función que es a la vez sobreyectiva e inyectiva
    (véase \olref[sfr][fun][kin]{sec})} }

\newglossaryentry{enumeration} {
  name=enumeración,
  description={Una lista, posiblemente infinita, de todos los elementos
    de un conjunto~$A$; formalmente, una función sobreyectiva
    $f\colon \Nat \to A$ (véase \olref[sfr][siz][enm]{sec})} }

\newglossaryentry{equinumerous} {
  name=equinumerosos,
  description={$A$ y $B$ son equinumerosos si y solo si hay una biyección
    total de $A$ en $B$ (véase \olref[sfr][siz][equ]{sec})} }

\newglossaryentry{finitely satisfiable} {
  name={finitamente satisfacible},
  description={$\Gamma$ es finitamente satisfacible si y solo si todo
    $\Gamma_0 \subseteq \Gamma$ finito es satisfacible (véase
    \olref[fol][com][com]{sec})} }

\newglossaryentry{mcs} {
  name=conjunto completo y consistente,
  description={Un conjunto de oraciones es completo y consistente si y
    solo si es consistente y, para toda oración~$!A$, o bien $!A$ o bien
    $\lnot !A$ está en el conjunto (véase \olref[fol][com][ccs]{sec})} }

\newglossaryentry{mos} {
  name=modelo,
  description={Una estructura en la que es verdadera toda oración
    de~$\Gamma$ es un modelo de~$\Gamma$ (véase
    \olref[fol][mat][exs]{sec})} }

\newglossaryentry{closed} {
  name=cerrado,
  description={Un conjunto de oraciones~$\Gamma$ es cerrado si y solo si,
    siempre que $\Gamma \Entails !A$, $!A \in \Gamma$. El conjunto
    $\Setabs{!A}{\Gamma \Entails !A}$ es la clausura de~$\Gamma$ (véase
    \olref[fol][mat][int]{sec})} }

\newglossaryentry{derivability} {
  name=derivabilidad,
  symbol = {\ensuremath{\Gamma \Proves !A}},
  description={En el cálculo de secuentes, $!A$ es derivable a partir
    de~$\Gamma$ si hay una \gls{derivation} de un \gls{sequent}
    $\Gamma_0 \Sequent !A$ en el que $\Gamma_0 \subseteq \Gamma$ es una
    secuencia finita de oraciones de~$\Gamma$ (véase
    \olref[fol][seq][ptn]{sec}). En la deducción natural, $!A$ es
    derivable a partir de~$\Gamma$ si hay una derivación con fórmula
    final~$!A$ en la que todo supuesto está descargado o está
    en~$\Gamma$ (véase \olref[fol][ntd][ptn]{sec})} }

\newglossaryentry{theorem} {
  name={teorema},
  symbol = {\ensuremath{\Proves !A}},
  description={En el cálculo de secuentes, una fórmula~$!A$ es un
    teorema (de la lógica) si hay una derivación del secuente
    $\Sequent !A$ (véase \olref[fol][seq][ptn]{sec}). En la deducción
    natural, una fórmula~$!A$ es un teorema si hay una derivación de
    $!A$ con todos los supuestos \gls{discharged} (véase
    \olref[fol][ntd][ptn]{sec}). Decimos también que $!A$ es un teorema
    de una teoría~$\Gamma$ si $\Gamma \Proves !A$} }

\newglossaryentry{consistent} {
  name=consistente,
  description={En el cálculo de secuentes, un conjunto de
    oraciones~$\Gamma$ es consistente si y solo si no hay ninguna
    \gls{derivation} de un \gls{sequent} $\Gamma_0 \Sequent \quad$ con
    $\Gamma_0 \subseteq \Gamma$ (véase \olref[fol][seq][ptn]{sec}). En
    la deducción natural, $\Gamma$ es consistente si y solo si
    $\Gamma \Proves/ \lfalse$ (véase \olref[fol][ntd][ptn]{sec}). Si
    $\Gamma$ no es consistente, es inconsistente.} }

\newglossaryentry{inconsistent} {
  name=inconsistente,
  description = {véase \gls{consistent}}}

\newglossaryentry{derivation} {
  name=derivación,
  plural=derivaciones,
  description={En el cálculo de secuentes, un árbol de secuentes en el
    que cada secuente es un secuente inicial o se sigue de los
    secuentes situados inmediatamente encima de él por una regla de
    inferencia (véase \olref[fol][seq][rul]{sec}). En la deducción
    natural, un árbol de fórmulas en el que cada fórmula es un supuesto
    o se sigue de las fórmulas situadas inmediatamente encima de ella
    por una regla de inferencia (véase \olref[fol][ntd][rul]{sec})} }

\newglossaryentry{eigenvariable}{
  name = variable propia,
  description = {En el cálculo de secuentes, un símbolo de constante
    especial en una premisa de una inferencia $\LeftR{\lexists}$ o
    $\RightR{\lforall}$ que no puede aparecer en la conclusión (véase
    \olref[fol][seq][rul]{sec}). En la deducción natural, un símbolo de
    constante especial en una premisa de una inferencia
    $\Elim{\lexists}$ o $\Intro{\lforall}$ que no puede aparecer en la
    conclusión ni en ningún supuesto \gls{undischarged} (véase
    \olref[fol][ntd][rul]{sec})}}

\newglossaryentry{discharged}{
  name = {descargado},
  description = {Un \gls{assumption} de una derivación puede ser
    descargado por una regla de inferencia situada debajo de él (a la
    regla y al supuesto se les asigna entonces una etiqueta
    coincidente, por ejemplo, $[!A]^2$). Si no está descargado, se dice
    que es no descargado (véase \olref[fol][ntd][rul]{sec})}}

\newglossaryentry{undischarged}{
  name = {no descargado},
  description = {véase \gls{discharged}}}

\newglossaryentry{assumption}{
  name = {supuesto},
  description = {Una fórmula situada en lo más alto de una derivación,
    llamada también fórmula inicial. Puede estar \gls{discharged} o no
    descargado (véase \olref[fol][ntd][rul]{sec})}}

\newglossaryentry{soundness} {
  name=corrección,
  description={Propiedad de un sistema de derivación: es correcto si,
    siempre que $\Gamma \Proves !A$, $\Gamma \Entails !A$ (véase
    \olref[fol][seq][sou]{sec} y \olref[fol][ntd][sou]{sec})} }

\newglossaryentry{sequent}{
  name=secuente,
  description = {Una expresión de la forma $\Gamma \Sequent \Delta$,
    donde $\Gamma$ y $\Delta$ son secuencias finitas de oraciones (véase
    \olref[fol][seq][rul]{sec})} }


\newglossaryentry{sentence} {
  name=oración,
  plural=oraciones,
  description={Una fórmula sin ninguna variable \gls{free}. (véase
    \olref[fol][syn][fvs]{sec})} }

\newglossaryentry{variable assignment} {
  name=asignación de variables,
  plural=asignaciones de variables,
  description={Una \gls{function} que asigna a cada variable un elemento
    de~$\Domain M$ (véase \olref[fol][syn][sat]{sec})} }

\newglossaryentry{$x$-variant} {
  name=$x$-variante,
  sort={x-variante},
  description={Dos \glspl{variable assignment} son $x$-variantes,
    $s \sim_x s'$, si difieren a lo sumo en lo que asignan a~$x$ (véase
    \olref[fol][syn][sat]{sec})} }

\newglossaryentry{valid} {
  name=válida,
  symbol = {\ensuremath{\Entails !A}},
  description={Una oración $!A$ es \emph{válida} si y solo si
    $\Sat{M}{!A}$ para toda \gls{structure}~$\Struct M$ (véase
    \olref[fol][syn][sem]{sec})} }

\newglossaryentry{entailment} {
  name=consecuencia lógica,
  symbol = {\ensuremath{\Gamma \Entails !A}},
  description={Una oración~$!A$ es consecuencia lógica de un conjunto de
    oraciones~$\Gamma$ si y solo si para toda \gls{structure}~$\Struct M$
    con $\Sat{M}{\Gamma}$, $\Sat{M}{!A}$ (véase
    \olref[fol][syn][sem]{sec})} }

\newglossaryentry{satisfiable} {
  name=satisfacible,
  description={Un conjunto de oraciones~$\Gamma$ es satisfacible si
    $\Sat{M}{\Gamma}$ para alguna \gls{structure}~$\Struct M$; en caso
    contrario, es insatisfacible (véase \olref[fol][syn][sem]{sec})} }

\newglossaryentry{cs} {
    name=cubierta,
    description={Una \gls{structure} en la que todo elemento del dominio
      es el valor de algún término cerrado (véase
      \olref[fol][syn][str]{sec})} }

\newglossaryentry{subformula} {
  name={subfórmula},
  description={Parte de una fórmula que es ella misma una fórmula (véase
    \olref[fol][syn][sbf]{sec})} }

\newglossaryentry{free for} {
  name=libre para,
  description={Un término~$t$ es libre para $x$ en $!A$ si ninguna de
    las apariciones \gls{free} de~$x$ en $!A$ está en el alcance de un
    cuantificador que liga una variable de~$t$ (véase
    \olref[fol][syn][sub]{sec})} }

\newglossaryentry{church-turing thesis} {
  name=tesis de Church-Turing,
  description={afirma que todo lo que es computable mediante un
    procedimiento efectivo es computable por Turing (véase
    \olref[tur][mac][ctt]{sec})} }

\newglossaryentry{completeness} {
  name=completitud,
  description={Propiedad de un sistema de derivación: es completo si,
    siempre que $!A$ es consecuencia lógica de $\Gamma$, hay también una
    derivación que establece $\Gamma \Proves !A$; de manera equivalente,
    si y solo si todo conjunto \gls{consistent} de oraciones es
    \gls{satisfiable} (véase \olref[fol][com][int]{sec})} }

\newglossaryentry{formula} {
  name={fórmula},
  description={Expresiones de un lenguaje de primer orden~$\Lang L$ que
    expresan relaciones o propiedades, o que son verdaderas o falsas
    (véase \olref[fol][syn][frm]{sec})} }

\newglossaryentry{structure} {
  name={estructura},
  symbol = {\ensuremath{\Struct{M}}},
  description={Una interpretación de un lenguaje de primer orden,
    formada por un \gls{sdomain} y por asignaciones a los símbolos de
    constante, de predicado y de función del lenguaje (véase
    \olref[fol][syn][str]{sec})} }

\newglossaryentry{sdomain} {
  name = {dominio (de una estructura)},
  symbol = {\ensuremath{\Domain{M}}},
  description = {Conjunto no vacío del que una \gls{structure} toma las
    asignaciones y los valores de las variables (véase
    \olref[fol][syn][str]{sec})}}

\newglossaryentry{halting problem} {
  name=problema de la parada,
  description={El problema de determinar (para cualesquiera $e$, $n$) si
    la máquina de Turing~$M_e$ se detiene con una entrada de~$n$ trazos
    (véase \olref[tur][und][hal]{sec})} }

\newglossaryentry{bound} {
  name=ligada,
  description={Aparición de una variable dentro del alcance de un
    cuantificador que usa la misma variable (véase
    \olref[fol][syn][fvs]{sec})}
}

\newglossaryentry{free} {
  name=libre,
    description={Una aparición de una variable que no es \gls{bound}
    (véase \olref[fol][syn][fvs]{sec})}
}

\newglossaryentry{compactness theorem} {
  name = {teorema de compacidad},
  description = {Afirma que todo conjunto de oraciones
    \gls{finitely satisfiable} es satisfacible (véase
    \olref[fol][com][com]{sec})}}

\newglossaryentry{ls}{
  name = {teorema de L\"owenheim-Skolem},
  description = {Afirma que todo conjunto satisfacible de oraciones
    tiene un modelo numerable (véase \olref[fol][com][dls]{sec})}}

\newglossaryentry{Church-Turing Theorem}{
  name = {teorema de Church-Turing},
  description = {Afirma que no hay ninguna máquina de Turing que decida si
    una oración dada de la lógica de primer orden es \gls{valid} o no
    (véase \olref[tur][und][uns]{sec})}}

\newglossaryentry{decision problem}{
  name = {problema de decisión},
  description = {Problema de decidir si una oración dada de la lógica de
    primer orden es \gls{valid} o no (véase \gls{Church-Turing
    Theorem})}}

\newglossaryentry{completeness-theorem}{
  name = {teorema de completitud},
  description = {Afirma que la lógica de primer orden es completa: todo
    conjunto \gls{consistent} de oraciones es \gls{satisfiable}}}
'''

README = r'''# Conjuntos, lógica, computación

_Conjuntos, lógica, computación_ es la traducción al español de
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_, el libro
de texto de introducción a la metalógica de Richard Zach. Trata la teoría
ingenua de conjuntos, la lógica de primer orden, el cálculo de secuentes y
la deducción natural, los teoremas de completitud, de compacidad y de
Löwenheim-Skolem, las máquinas de Turing y la indecidibilidad del problema
de la parada y de la lógica de primer orden. Está pensado para estudiantes
de grado con alguna formación en lógica formal, por ejemplo la que ofrece
_[forall x](https://forallx.openlogicproject.org)_.

La traducción la hizo inteligencia artificial y ningún ser humano la ha
revisado. El prefacio, los resúmenes de los capítulos y el glosario de este
libro los tradujo Claude Opus 5.5 de Anthropic, con esfuerzo máximo; los
capítulos son los de la [traducción al español del Open Logic
Project](../../README.md) (colección KokunoYumeto), en cuyo README se indican
los modelos que los tradujeron.

Este directorio contiene solo los archivos LaTeX y las ilustraciones
propios del libro. El resto del material está en el
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ y en su
traducción al español.

Para compilarlo:

- Descargue el _Open Logic Text_ de
  [GitHub](https://github.com/OpenLogicProject/OpenLogic/), con las
  [fotografías](https://github.com/OpenLogicProject/photos) en
  `assets/photos` y los [retratos](https://github.com/OpenLogicProject/portraits)
  en `assets/portraits`.
- Clone la traducción al español como `locale/es` de esa copia.
- En `locale/es/textbooks/sets-logic-computation/`, ejecute
  `latexmk -r ../../latexmkrc slc-screen.tex`, o simplemente `make`.

Con git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-es.git es
cd es/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` produce la versión en color para leer en pantalla
(`slc-screen-es.pdf`), y `slc-print.tex` la versión en blanco y negro
para imprimir (`slc-print-es.pdf`). Ambas cargan `slc.tex`, que contiene
el libro propiamente dicho; este a su vez incluye los textos traducidos
de `locale/es/content/`.

[![Licencia Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.es)

_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_, de
[Richard Zach](https://richardzach.org/), se distribuye bajo una
[licencia Creative Commons Atribución 4.0
Internacional](https://creativecommons.org/licenses/by/4.0/deed.es); esta
traducción también. Los retratos de la cubierta y de las ilustraciones
son de Matthew Leadbeater, bajo licencia CC BY-NC 4.0; las fotografías
tienen sus propias condiciones, indicadas en los créditos fotográficos.

---
title: 'Conjuntos, lógica, computación: una introducción abierta a la metalógica'
lang: es-ES
author:
- Richard Zach
- Open Logic Project
description: |
  Traducción al español, hecha por inteligencia artificial, de Sets, Logic, Computation, el libro de texto abierto de metalógica de Richard Zach: teoría de la demostración y de modelos de la lógica de primer orden, teorema de completitud, computabilidad mediante máquinas de Turing e indecidibilidad de la lógica de primer orden
---
'''
