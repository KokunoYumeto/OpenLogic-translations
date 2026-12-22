# French translations (Claude Opus 5.5 at effort max, 20 Dec 2026) of Richard Zach's editorial notes in
# OpenLogic 0c87d6b9, numbered as in fr_notes_en.json, and of three lambda-calculus sections of 0c87d6b9
# that the French had rewritten (term-revisited, parallel-beta-reduction, arithmetical-functions).
NOTES = {
0: r"""Cette partie contient des ébauches expérimentales sur quelques applications de la logique modale, comme les logiques temporelles et épistémiques.""",
1: r"""Ce chapitre traite de la métathéorie des logiques épistémiques. Il est structuré de manière semblable aux notes d'Aldo Antonelli sur la logique modale de base classique, mais il a été réécrit par Audrey Yap afin d'y ajouter des éléments sur la bisimulation et les logiques épistémiques dynamiques.""",
2: r"""Ce chapitre traite des logiques temporelles.""",
3: r"""Cette partie s'appuie sur les notes de Jeremy Avigad sur la théorie de la calculabilité. Les deux chapitres contiennent des exercices, et l'ensemble gagnerait à être enrichi de motivations, d'exemples, de détails et d'exercices.""",
4: r"""Le contenu de ce chapitre devrait être revu et développé. En particulier, il ne contient encore aucun exercice.""",
5: r"""Il s'agit des notes de Jeremy Avigad sur les fonctions récursives, révisées et développées par Richard Zach. Ce chapitre contient bien quelques exercices et peut être inclus indépendamment pour servir de base à une présentation de l'arithmétisation de la syntaxe.""",
6: r"""Cette partie traite de la métathéorie de la logique du premier ordre jusqu'à la complétude. Pour l'instant, elle ne s'appuie pas sur un traitement séparé de la logique propositionnelle : tout y est démontré. Si l'étiquette «~FOL~» est fausse, les fichiers sources excluent le contenu relatif aux quantificateurs (et remplacent «~!!{structure}~» par «~!!{valuation}~», $\Struct{M}$ par $\pAssign{v}$, etc.). En fait, l'essentiel du contenu de la partie sur la logique propositionnelle n'est autre que le contenu sur le premier ordre avec l'étiquette «~FOL~» désactivée. Si la partie sur la logique propositionnelle est incluse, il en résulte beaucoup de répétitions. Il est toutefois prévu de permettre à cette partie de tenir compte du contenu sur la logique propositionnelle (et d'exclure ce qui y est déjà traité, ainsi que d'abréger les preuves par des renvois aux passages correspondants de la partie propositionnelle).""",
7: r"""Aucun effort n'a encore été fait pour que le contenu de ce chapitre respecte les diverses étiquettes qui indiquent quels connecteurs et quantificateurs sont primitifs ou définis : tous sont supposés primitifs, sauf $\liff$, qui est supposé défini. Si l'étiquette FOL est vraie, on produit une version avec quantificateurs, sinon une version sans.""",
8: r"""Ce chapitre, adapté des notes de logique de Jeremy Avigad, donne un très bref aperçu des autres systèmes logiques qui existent. Il est conçu comme un chapitre qui suggère d'autres sujets d'étude dans un cours qui ne les traite pas. Chacun des sujets mentionnés ici recevra, nous l'espérons, son propre traitement au niveau d'une partie dans l'Open Logic Project.""",
9: r"""Ce chapitre présente un système de déduction naturelle dans le style de Gentzen et Prawitz. Pour inclure ou exclure le contenu relatif à la déduction naturelle comme système de preuve, utilisez l'étiquette «~prfND~».""",
10: r"""Cette section rassemble les définitions de la relation de dérivabilité et de la cohérence pour la déduction naturelle.""",
11: r"""Ce chapitre rassemble des éléments généraux sur les systèmes de !!{derivation}. Un manuel qui utilise un système particulier peut insérer la section d'introduction, ainsi que la section de présentation correspondante, au début du chapitre qui introduit ce système.""",
12: r"""Cette section rassemble les définitions de la relation de dérivabilité et de la cohérence pour les tableaux.""",
13: r"""Ce chapitre présente un système de tableaux analytiques signés. Pour inclure ou exclure le contenu relatif à la déduction naturelle comme système de preuve, utilisez l'étiquette «~prfTab~».""",
14: r"""Ce chapitre reprend le prélude historique du texte \emph{Open Set Theory} de Tim Button.""",
15: r"""Le contenu de cette partie traite des théorèmes d'incomplétude. Il dépend du contenu des parties sur la logique du premier ordre (en particulier du système de preuve) et du contenu sur les fonctions récursives (dans la partie sur la calculabilité). Il s'appuie sur les notes de Jeremy Avigad, révisées par Richard Zach.""",
16: r"""Notez que l'arithmétisation n'est pas encore disponible pour les tableaux signés.""",
17: r"""Cette section devrait être réécrite.""",
18: r"""Ce chapitre dépend du contenu du chapitre sur la théorie de la calculabilité, mais il peut être omis si celui-ci n'a pas été traité. Il s'agit pour l'instant d'une simple conversion des notes de Jeremy Avigad ; il n'a pas été révisé et il lui manque des exercices.""",
19: r"""Les preuves de validité de propositions intuitionnistes au moyen de l'interprétation BHK prêtent à confusion ; il faut mieux les expliquer.""",
20: r"""Ce chapitre rassemble des définitions de sémantiques pour la logique intuitionniste. Pour l'instant, seules les sémantiques de Kripke et topologique sont traitées. Il n'y a encore aucun exemple, ni de la manière dont les modèles rendent des formules vraies, ni de preuves que des formules sont valides.""",
21: r"""La preuve de correction repose sur le fait que tous les axiomes sont intuitionnistement valides ; cela reste à démontrer, par exemple dans le chapitre sur la sémantique.""",
22: r"""Ce chapitre rassemble des résultats de correction et de complétude pour la logique intuitionniste propositionnelle. Il lui faut une introduction. La preuve de complétude utilise des faits sur la dérivabilité qui devraient être énoncés et démontrés explicitement quelque part.""",
23: r"""Ébauche de chapitre sur les tableaux préfixés pour la logique intuitionniste. Il faut davantage d'exemples, des preuves de complétude et une explication de la manière dont on peut trouver des contre-modèles à partir de recherches infructueuses de tableaux clos.""",
24: r"""Cette partie traite du lambda-calcul. Le chapitre d'introduction s'appuie sur les notes de Jeremy Avigad ; une partie en est désormais redondante et traitée dans des chapitres ultérieurs. Les chapitres sur la syntaxe, la propriété de Church--Rosser et la lambda-définissabilité ont été rédigés par Zesen Qian pendant son stage d'été Mitacs. Ils doivent encore être relus et révisés.""",
26: r"""Ce chapitre se compose des notes originales et concises de Jeremy sur le lambda-calcul. Les sections doivent être regroupées, et le contenu sur la lambda-définissabilité doit être fusionné avec celui du chapitre distinct, plus détaillé, consacré à la lambda-définissabilité.""",
29: r"""Ce chapitre est expérimental. Il demande davantage d'explications ; le contenu devrait être mieux structuré en définitions et en propositions avec preuves, et il faut davantage d'exemples.""",
31: r"""Cette partie contient des ébauches sur les logiques plurivalentes propositionnelles.""",
32: r"""Ceci est une courte «~ébauche~» de section sur la logique de G\"odel à une infinité de valeurs.""",
33: r"""Ceci est une courte «~ébauche~» de section sur la logique de \L ukasiewicz à une infinité de valeurs.""",
34: r"""Cette partie traite de questions générales et méthodologiques, notamment d'explications sur diverses méthodes de preuve qu'un étudiant non mathématicien peut ne pas connaître. Elle contient pour l'instant un chapitre sur la rédaction des preuves et un chapitre sur l'induction, mais des sections supplémentaires pour ceux-ci, des exercices et un chapitre sur la terminologie mathématique sont également prévus.""",
35: r"""Le contenu sur la théorie des modèles est incomplet et expérimental. Il s'agit pour l'instant d'une simple adaptation des notes d'Aldo Antonelli sur la théorie des modèles, sans les sujets traités dans la partie sur la logique du premier ordre (théories, complétude, compacité). Pour être utile à un manuel, il demande beaucoup plus d'introduction, de motivation et d'explications, ainsi que des exercices. Andy Arana prévoit de travailler spécifiquement sur cette partie (\gitissue{65}).""",
36: r"""Cette partie traite de la métathéorie des logiques modales normales. Elle se compose pour l'instant des notes d'Aldo Antonelli sur la théorie classique de la correspondance pour la logique modale de base.""",
37: r"""Ébauche de chapitre sur les calculs des séquents pour la logique modale. Il faut davantage d'exemples, ainsi que des preuves de correction et de complétude.""",
38: r"""Cette preuve de correction reprend la preuve de correction pour la logique propositionnelle classique, c'est-à-dire qu'elle démontre tout depuis le début. Cela convient si l'on veut une preuve de correction autonome. Si l'on a déjà vu la correction pour les tableaux ordinaires, ce sera répétitif. Il est prévu de permettre de choisir entre une version autonome et une version qui s'appuie sur le cas non modal.""",
39: r"""Ébauche de chapitre sur les tableaux préfixés pour la logique modale. Il faut davantage d'exemples, des preuves de complétude et une explication de la manière dont on peut trouver des contre-modèles à partir de recherches infructueuses de tableaux clos.""",
40: r"""Le contenu sur la théorie de la démonstration est incomplet et expérimental.""",
41: r"""Ceci est une ébauche \emph{très expérimentale} d'un chapitre sur la correspondance de Curry--Howard. Il demande davantage d'explications et de motivation, et il contient probablement des erreurs et des omissions. La preuve de normalisation devrait être revue et développée. Il n'y a pas d'exemples pour le type produit. Les conversions de permutation et de simplification ne sont pas traitées. Le chapitre prendra beaucoup plus de sens lorsqu'il existera aussi un contenu sur le lambda-calcul (typé), qui est essentiellement présupposé ici. À utiliser avec une extrême prudence.""",
42: r"""Cette partie contient du contenu sur la logique propositionnelle classique. Le premier chapitre est relativement rudimentaire et se contente d'énumérer des définitions et des résultats ; de nombreuses preuves ne sont pas effectuées mais laissées en exercice. Le contenu sur les systèmes de preuve et le théorème de complétude est repris de la partie sur la logique du premier ordre, avec l'étiquette «~FOL~» mise à faux. Cela laisse de côté tout ce qui concerne les prédicats, les termes et les quantificateurs, et remplace les mentions de !!{structure}s~$\Struct{M}$ par des mentions de !!{valuation}s~$\pAssign{v}$. Il est prévu de développer cette partie pour y inclure davantage de détails et d'y ajouter d'autres sujets et résultats, comme la complétude vérifonctionnelle.""",
43: r"""Il s'agit d'un résumé très rapide, qui ne contient que des définitions. Il devrait être développé pour offrir une introduction en douceur aux preuves par induction sur les formules, avec beaucoup plus d'exemples.""",
44: r"""Cette partie rassemble diverses listes d'alphabets, de notations, de définitions, de règles, etc., destinées à être incluses en annexe d'un manuel.""",
45: r"""Ceci est le début d'une partie sur la logique du second ordre.""",
46: r"""Cette section traite du codage des ensembles des parties et du continu en logique du second ordre. Les résultats sont énoncés, mais les preuves restent à écrire. Il n'y a pas encore d'exercices --- et les définitions et les résultats eux-mêmes peuvent poser des problèmes. À utiliser avec prudence ; signalez tout ce qui est faux ou peu clair.""",
47: r"""Seules la syntaxe et la sémantique de base de la logique du second ordre sont traitées pour l'instant. Pour un chapitre, c'est trop court. Il faut traiter la substitution des variables du second ordre pour pouvoir parler de systèmes de !!{derivation} pour la logique du second ordre, et cela soulève quelques questions délicates.""",
48: r"""Nous présentons la preuve lente si la \olref[nen]{sec} est présente, sinon une preuve plus rapide qui correspond à la \olref[nen-alt]{sec}.""",
49: r"""La preuve qui suit utilise la \olref[enm]{defn:enumerable} si la \olref[enm]{sec} est incluse, et la \olref[enm-alt]{defn:enumerable} sinon.""",
}

FULL = {}

FULL['lambda-calculus/syntax/term-revisited.tex'] = r"""% Part: lambda-calculus
% Chapter: syntax
% Section: term-revisited

\documentclass[../../../include/open-logic-section]{subfiles}

\begin{document}

\olfileid[fr]{lam}{syn}{tr}
\olsection{Les termes comme classes d'\texorpdfstring{$\alpha$}{α}-équivalence}

Désormais, nous considérerons les termes à $\alpha$-équivalence près.
Cela signifie que, quand nous écrivons un terme, nous entendons la
classe d'$\alpha$-équivalence à laquelle il appartient. Par exemple,
nous écrivons $\lambd[a][\lambd[b][a c]]$ pour l'ensemble de tous les
termes qui lui sont $\alpha$-équivalents, comme $\lambd[a][\lambd[b][a
    c]]$, $\lambd[b][\lambd[a][b c]]$, etc.

De plus, alors que dans les sections précédentes des lettres comme
$N, Q$ désignaient un terme, nous les utiliserons désormais pour
désigner une classe, et ce sont ces classes, et non des termes, qui
seront l'objet de notre étude dans la suite. Les lettres comme $x, y$
continuent de désigner une variable.

Nous adoptons aussi la notation $\rep{M}$ pour désigner un !!{element}
arbitraire de la classe~$M$, et $\rep{M}[0], \rep{M}[1], etc. $ s'il
nous en faut plusieurs.

Nous reprenons les notations des termes pour simplifier la
formulation. Nous avons la définition suivante sur les classes :
\begin{defn}
  \begin{enumerate}
  \item $\lambd[x][N]$ est définie comme la classe qui contient
    $\lambd[x][\rep{N}]$.
  \item $PQ$ est définie comme la classe qui contient $\rep{P}\rep{Q}$.
  \end{enumerate}
\end{defn}

Il n'est pas difficile de voir que ces classes sont bien définies,
car l'$\alpha$-conversion est compatible.

\begin{defn} \ollabel{def:fv}
  Les \emph{variables libres} d'une classe d'$\alpha$-équivalence~$M$,
  ou $FV(M)$, sont définies comme étant $FV(\rep{M})$.
\end{defn}

Cette définition est correcte, puisque $FV(\rep{M}[0]) =
FV(\rep{M}[1])$, comme le montre le \olref[alp]{thm:fv}.

Nous reprenons aussi la notation de la substitution pour les classes :
\begin{defn} \ollabel{def:sub}
  La \emph{substitution} de $R$ à $y$ dans $M$, ou $\Subst{M}{R}{y}$,
  est définie comme étant $\Subst{\rep{M}}{\rep{R}}{y}$, pour tous
  $\rep{M}$ et $\rep{R}$ qui rendent la substitution définie.
\end{defn}

Cette définition est elle aussi correcte, comme le montre le
\olref[alp]{cor:sub}.

Remarquons à quel point cette définition simplifie notre
raisonnement. Par exemple :
\begin{align}
  \Subst{\lambd[x][x]}{y}{x} & \ollabel{eq:1}\\
  &= \Subst{\lambd[z][z]}{y}{x} \ollabel{eq:2}\\
  &= \lambd[z][\Subst{z}{y}{x}] \\
  &= \lambd[z][z]
\end{align}

L'\olref{eq:1} n'est pas définie si on la considère encore comme une
substitution sur des termes ; mais, comme nous l'avons dit plus haut,
nous la considérons désormais comme une substitution sur des classes,
et c'est pourquoi le passage de l'\olref{eq:2} est possible : nous
pouvons remplacer $\lambd[x][x]$ par $\lambd[z][z]$, puisqu'ils
appartiennent à la même classe.

Pour la même raison, nous supposerons désormais que les représentants
que nous choisissons satisfont toujours les conditions nécessaires à
la substitution. Par exemple, devant $\Subst{\lambd[x][N]}{R}{y}$,
nous supposerons que le représentant $\lambd[x][N]$ est choisi de
sorte que $x \neq y$ et $x \notin FV(R)$.

Comme il est un peu étrange d'appeler $\lambd[x][x]$ une «~classe~»,
appelons désormais ces classes des $\Lambda$-termes (ou simplement des
«~termes~» dans la suite de cette partie), pour les distinguer des
$\lambda$-termes qui nous sont familiers.

\begin{editorial}
  Nous ne pouvons pas encore dire adieu aux termes : toute la
  définition des $\Lambda$-termes repose sur les $\lambda$-termes, et
  nous n'avons pas fourni de méthode pour définir des fonctions sur les
  $\Lambda$-termes ; toutes ces fonctions doivent donc d'abord être
  définies sur les $\lambda$-termes, puis «~projetées~» sur les
  $\Lambda$-termes, comme nous l'avons fait pour les substitutions.
  Nous supposons cependant que le lecteur peut comprendre
  intuitivement comment on peut définir des fonctions sur les
  $\Lambda$-termes.
\end{editorial}
\end{document}
"""

FULL['lambda-calculus/church-rosser/parallel-beta-reduction.tex'] = r"""% Part: lambda-calculus
% Chapter: church-rosser
% Section: parallel-beta-reduction

\documentclass[../../../include/open-logic-section]{subfiles}

\begin{document}

\olfileid[fr]{lam}{cr}{pb}

\olsection{Réduction~\texorpdfstring{$\beta$}{β} parallèle}

Nous introduisons la notion de \emph{réduction~$\beta$ parallèle}, et
nous démontrons qu'elle a la propriété de Church--Rosser.

\begin{defn}[réduction~$\beta$ parallèle, $\bredpar$] \ollabel{defn:bredpar}
  La réduction parallèle ($\bredpar$) des termes est définie
  inductivement comme suit :
  \begin{enumerate}
    \item \ollabel{defn:bredpar1} $x \bredpar x$.
    \item \ollabel{defn:bredpar2} Si $N \xrightarrow{\beta} N'$, alors $\lambd[x][N] \bredpar
      \lambd[x][N']$.
    \item \ollabel{defn:bredpar3} Si $P \bredpar P'$ et $Q \bredpar Q'$, alors $PQ \bredpar
      P'Q'$.
    \item \ollabel{defn:bredpar4} Si $N \bredpar N'$ et $Q \bredpar Q'$, alors
      $(\lambd[x][N])Q \bredpar \Subst{N'}{Q'}{x}$.
  \end{enumerate}
\end{defn}

La réduction~$\beta$ parallèle nous permet de réduire en une seule
étape un nombre quelconque de rédex d'un terme. Elle diffère de la
réduction~$\beta$ en ce sens que nous ne pouvons contracter que des
rédex qui figurent dans le terme initial, et non des rédex qui
apparaissent au cours de la réduction~$\beta$ parallèle. Par exemple,
le terme $(\lambd[f][fx])(\lambd[y][y])$ ne peut se réduire par
réduction~$\beta$ parallèle qu'à lui-même ou à $(\lambd[y][y])x$, et
non plus loin jusqu'à~$x$, bien qu'il se réduise à~$x$ par
réduction~$\beta$, car ce rédex n'apparaît qu'après une étape de
réduction~$\beta$ parallèle. Une deuxième étape de réduction~$\beta$
parallèle donne toutefois~$x$.

\begin{thm}\ollabel{thm:refl}
  $M \bredpar M$.
\end{thm}

\begin{proof}
  Exercice.
\end{proof}

\begin{prob}
  Démontrer le \olref[lam][cr][pb]{thm:refl}.
\end{prob}

\begin{defn}[développement~$\beta$ complet]\ollabel{defn:bcd}
  Le \emph{développement~$\beta$ complet}~$\bcd{M}$ de $M$ est défini
  inductivement comme suit :
  \begin{align}
    \bcd{x} &= x \ollabel{defn:bcd1} \\
    \bcd{(\lambd[x][N])} &= \lambd[x][\bcd{N}] \ollabel{defn:bcd2}\\
    \bcd{(PQ)} &= \bcd{P}\bcd{Q} && \text{si $P$ n'est pas une $\lambd$-abstraction}
    \ollabel{defn:bcd3} \\
    \bcd{((\lambd[x][N])Q)} &= \Subst{\bcd{N}}{\bcd{Q}}{x} \ollabel{defn:bcd4}
  \end{align}
\end{defn}

Comme son nom l'indique, le développement~$\beta$ complet d'un terme
est une «~réduction parallèle complète~». Alors que, pour la
réduction~$\beta$ parallèle, nous pouvons encore choisir de ne pas
contracter un rédex, pour le développement complet nous n'avons pas
d'autre choix que de les contracter tous. Ainsi, le développement
complet de $(\lambd[f][fx])(\lambd[y][y])$ est $(\lambd[y][y])x$, et
non le terme lui-même.

\begin{editorial}
  Cette définition pose un problème : nous n'avons pas présenté la
  manière de définir récursivement des fonctions sur les
  ($\lambd$-)termes. Ce sera corrigé à l'avenir.
\end{editorial}

\begin{lem}\ollabel{lem:comp}
  Si $M \bredpar M'$ et $R \bredpar R'$, alors $\Subst{M}{R}{y}
  \bredpar \Subst{M'}{R'}{y}$.
\end{lem}

\begin{proof}
  Par induction sur la !!{derivation} de $M \bredpar M'$.
  \begin{enumerate}
    \item La dernière étape est \olref{defn:bredpar1} : exercice.
    \item La dernière étape est \olref{defn:bredpar2} : alors $M$ est
      $\lambd[x][N]$ et $M'$ est $\lambd[x][N']$,
      où $N \bredpar N'$. Nous voulons démontrer que
      $\Subst{(\lambd[x][N])}{R}{y} \bredpar
      \Subst{(\lambd[x][N'])}{R'}{y}$, c'est-à-dire
      $\lambd[x][\Subst{N}{R}{y}] \bredpar
      \lambd[x][\Subst{N'}{R}{y}]$. Cela découle immédiatement de
      \olref{defn:bredpar2} et de l'hypothèse d'induction.
    \item La dernière étape est \olref{defn:bredpar3} : exercice.
    \item La dernière étape est \olref{defn:bredpar4} : $M$ est
      $(\lambd[x][N])Q$ et $M'$ est $\Subst{N'}{Q'}{x}$. Nous voulons
      démontrer que $\Subst{((\lambd[x][N])Q)}{R}{y} \bredpar
      \Subst{\Subst{N'}{Q'}{x}}{R'}{y}$, c'est-à-dire
      $(\lambd[x][\Subst{N}{R}{y}])\Subst{Q}{R}{y} \bredpar
      \Subst{\Subst{N'}{R'}{y}}{\Subst{Q'}{R'}{y}}{x}$. Cela découle
      de \olref{defn:bredpar4} et de l'hypothèse d'induction.
  \end{enumerate}
\end{proof}

\begin{prob}
  Compléter la preuve du \olref[lam][cr][pb]{lem:comp}.
\end{prob}

\begin{lem}\ollabel{lem:cont}
  Si $M \bredpar M'$, alors $M' \bredpar \bcd{M}$.
\end{lem}
\begin{proof}
  Par induction sur la !!{derivation} de $M \bredpar M'$.
  \begin{enumerate}
    \item La dernière règle est \olref{defn:bredpar1} : exercice.
    \item La dernière règle est \olref{defn:bredpar2} : $M$ est
      $\lambd[x][N]$ et $M'$ est $\lambd[x][N']$, avec
      $N \bredpar N'$. Nous voulons montrer que $\lambd[x][N'] \bredpar
      \bcd{(\lambd[x][N])}$, c'est-à-dire $\lambd[x][N'] \bredpar
      \lambd[x][\bcd{N}]$ par \olref{defn:bcd2}. Cela découle de
      \olref{defn:bredpar2} et de l'hypothèse d'induction.
    \item La dernière règle est \olref{defn:bredpar3} : $M$ est $PQ$ et $M'$
      est $P'Q'$ pour certains $P$, $Q$, $P'$ et $Q'$, avec $P \bredpar P'$
      et $Q \bredpar Q'$. Par l'hypothèse d'induction, nous avons $P'
      \bredpar \bcd{P}$ et $Q' \bredpar \bcd{Q}$.
      \begin{enumerate}
        \item Si $P$ est $\lambd[x][N]$ pour certains $x$ et $N$, alors
          $P'$ doit être $\lambd[x][N']$ pour un certain $N'$ tel que
          $N \bredpar N'$. Par l'hypothèse d'induction, nous avons $N' \bredpar \bcd{N}$ et
          $Q' \bredpar \bcd{Q}$. Alors $(\lambd[x][N'])Q' \bredpar
          \Subst{\bcd{N}}{\bcd{Q}}{x}$ par \olref{defn:bredpar4}.
        \item Si $P$ n'est pas une $\lambd$-abstraction, alors $P'Q' \bredpar
          \bcd{P}\bcd{Q}$ par \olref{defn:bredpar3}, et le membre de
          droite est $\bcd{PQ}$ par \olref{defn:bcd3}.
      \end{enumerate}
    \item La dernière règle est \olref{defn:bredpar4} : $M$ est
      $(\lambd[x][N])Q$ et $M'$ est $\Subst{N'}{Q'}{x}$ pour certains $x$,
      $N$, $Q$, $N'$ et~$Q'$, avec $N \bredpar N'$ et $Q \bredpar
      Q'$. Par l'hypothèse d'induction, nous savons que $N' \bredpar \bcd{N}$ et
      $Q' \bredpar \bcd{Q}$. Par le \olref{lem:comp}, nous avons
      $\Subst{N'}{Q'}{x} \bredpar \Subst{\bcd{N}}{\bcd{Q}}{x}$, dont le
      membre de droite est exactement $\bcd{((\lambd[x][N])Q)}$.
  \end{enumerate}
\end{proof}

\begin{prob}
  Compléter la preuve du \olref[lam][cr][pb]{lem:cont}.
\end{prob}

\begin{thm}\ollabel{thm:cr}
  $\bredpar$ a la propriété de Church--Rosser.
\end{thm}

\begin{proof}
  Immédiat d'après le \olref{lem:cont}.
\end{proof}

\end{document}
"""

FULL['lambda-calculus/lambda-definability/arithmetical-functions.tex'] = r"""% Part: lambda-calculus
% Chapter: lambda-definability
% Section: arithmetical-functions

\documentclass[../../../include/open-logic-section]{subfiles}

\begin{document}

\olfileid[fr]{lam}{rep}{arf}
\olsection{Fonctions arithmétiques \texorpdfstring{$\lambda$}{λ}-définissables}

\begin{prop}
  \ollabel{prop:succ-ld}
  La fonction successeur~$\Succ$ est $\lambda$-définissable.
\end{prop}

\begin{proof}
Un terme qui $\lambda$-définit la fonction successeur est
\begin{align*}
  \fn{Succ} & \ident \lambd[a][\lambd[fx][f ({a} f x)]].
  \intertext{Avec nos conventions, c'est une abréviation de}
  \fn{Succ} & \ident \lambd[a][\lambd[f][\lambd[x][(f (({a} f) x))]]].
  \intertext{$\fn{Succ}$ est une fonction qui prend pour argument un
    nombre~$a$ et qui a pour valeur une autre fonction, $\lambd[fx][f ({a}
      f x)]$. Cette fonction n'est pas elle-même un numéral de Church.
    Cependant, si l'argument $a$ est un numéral de Church, elle se
    réduit à un tel numéral. Considérons :}
   (\lambd[a][\lambd[fx][f ({a} f x)]])\,\num{n} & \redone
   \lambd[fx][f ({\num{n}} f x)].
   \intertext{Le terme $\num{n}fx$ qui y figure est un rédex, puisque
     $\num{n}$ est $\lambd[fx][f^nx]$. Donc $\num{n}fx \redone f^nx$,
     et donc, pour le terme entier, nous avons}
   \fn{Succ}\, \num n & \red \lambd[fx][f(f^n(x))],
\end{align*}
c'est-à-dire $\num{n+1}$.
\end{proof}

\begin{ex}
  Voyons ce qui se passe quand nous appliquons $\fn{Succ}$ à~$\num{0}$,
  c'est-à-dire à $\lambd[fx][x]$. Nous écrirons les termes en entier :
  \begin{align*}
    \fn{Succ}\, \num{0} & \ident (\lambd[a][\lambd[f][\lambd[x][(f (({a} f) x))]]])(\lambd[f][\lambd[x][x]])\\
    & \redone \lambd[f][\lambd[x][(f (({(\lambd[f][\lambd[x][x]])} f) x))]] \\
    & \redone \lambd[f][\lambd[x][(f ({(\lambd[x][x])} x))]] \\
    & \redone \lambd[f][\lambd[x][(f x)]] \ident \num{1}\\
  \end{align*}
\end{ex}

\begin{prob}
  Le terme
  \begin{align*}
    \fn{Succ}' & \ident \lambd[{n}][\lambd[fx][{n} f (f x)]]
  \end{align*}
  $\lambda$-définit la fonction successeur. Expliquer pourquoi.
\end{prob}

\begin{prop}
  \ollabel{prop:add-ld}
  La fonction d'addition~$\Add$ est $\lambda$-définissable.
\end{prop}

\begin{proof}
L'addition est $\lambda$-définie par les termes
\begin{align*}
  \fn{Add} & \ident \lambd[{a}{b}][\lambd[fx][{a} f ({b} f x)]]
\intertext{ou, autrement,}
  \fn{Add}' & \ident \lambd[{a}{b}][{a}\, \fn{Succ} \, {b}].
\intertext{La première addition fonctionne ainsi : $\fn{Add}$ prend
  d'abord deux nombres ${a}$ et ${b}$. Le résultat est une fonction qui
  prend $f$ et $x$ et renvoie $af(bfx)$. Si $a$ et $b$ sont des numéraux
  de Church $\num{n}$ et $\num{m}$, cela se réduit à $f^{n+m}(x)$, qui
  est identique à $f^{n}(f^{m}(x))$. Ou, lentement :}
  (\lambd[{a}{b}][\lambd[fx][{a} f ({b} f x)]])\num n\,\num m & \redone
  \lambd[fx][\num{n}\, f (\num {m}\, f x)] \\
  & \redone \lambd[fx][\num{n}\, f (f^m x)] \\
  & \redone \lambd[fx][f^n (f^m x)] \ident \num {n+m}.
\intertext{La seconde représentation de l'addition, $\fn{Add'}$,
  fonctionne différemment : appliquée à deux numéraux de Church
  $\num{n}$ et $\num{m}$,}
\fn{Add}' \num n \,\num m
& \redone \num{n}\, \fn{Succ}\, \num{m}.
\intertext{Mais $\num{n} f x$ se réduit toujours à $f^n(x)$. Donc}
  \num{n}\,  \fn{Succ}\, \num{m} & \red \fn{Succ}^n(\num{m}).
\end{align*}
Et puisque $\fn{Succ}$ $\lambda$-définit la fonction successeur, et que
la fonction successeur appliquée $n$ fois à~$m$ donne $n+m$, ce terme
se réduit à son tour à~$\num{n+m}$.
\end{proof}

\begin{prop}
  \ollabel{prop:mult-ld}
  La multiplication est $\lambda$-définissable par le terme
  \[
  \fn{Mult} \ident \lambd[ab][\lambd[fx][a (b f) x]]
  \]
\end{prop}

\begin{proof}
  Pour voir comment cela fonctionne, supposons que nous appliquions
  $\fn{Mult}$ à des numéraux de Church $\num{n}$ et $\num{m}$ :
  $\fn{Mult} \, \num{n} \, \num{m}$ se réduit à
  $\lambd[fx][\num{n}(\num{m}\, f)x]$. Le terme $\num{m} f$ définit une
  fonction qui applique $f$ à son argument $m$ fois. Par conséquent,
  $\num{n} (\num{m} f) x$ applique la fonction «~appliquer $f$ $m$
  fois~» elle-même $n$ fois à~$x$. Autrement dit, nous appliquons $f$ à
  $x$, $n\cdot m$ fois. Mais le terme normal obtenu n'est autre que le
  numéral de Church $\num{nm}$.
\end{proof}

\begin{editorial}
On peut en fait simplifier encore ce terme par $\eta$-réduction :
\[
  \fn{Mult} \ident \lambd[ab][\lambd[f][a (b f)]].
\]

Mais il faut alors d'abord expliquer l'$\eta$-réduction.
\end{editorial}

\begin{prop}\ollabel{prop:mult-exp-ld}
La multiplication et l'exponentiation peuvent être $\lambda$-définies
par les termes
\begin{align*}
  \fn{Mult}' & \ident \lambd[ab][a (\fn{Add}\, b) \num{0}] \text{ et}\\
  \fn{Exp}'  & \ident \lambd[be][e (\fn{Mult}\, b) \num{1}].
\end{align*}
\end{prop}

\begin{proof}
  Exercice.
\end{proof}

\begin{prob}
  Expliquer pourquoi les définitions de la multiplication et de
  l'exponentiation données dans la \olref{prop:mult-exp-ld}
  conviennent.
\end{prob}

\begin{editorial}
Une définition étonnamment simple de l'exponentiation comme
$\lambd$-terme est :
\[
  \fn{Exp} \ident \lambd[be][e b].
\]
Le premier argument $b$ est la base et le second,~$e$, l'exposant.
Intuitivement, $e b$ est $b^e$ du fait de notre codage des nombres.
Sans $\eta$-réduction, cela ne fonctionne toutefois pas pour
l'exposant~$0$.
\end{editorial}

Le prédécesseur et la soustraction sur les numéraux de Church ne sont
pas aussi faciles à définir qu'on pourrait le croire : cela demande un
codage des couples.

\end{document}
"""
