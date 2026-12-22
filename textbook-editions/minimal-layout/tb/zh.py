# 集合、逻辑、计算：Richard Zach 教科书的简体中文自有文本
# （人工智能翻译：Gemini 4 Neon，Google，极高努力度 / extra high effort）

LANGCODE = 'zh-Hans'
SUMMARY = '小结'
APPENDICES = '附录'
FIG = '图'
GLOSSARY = '术语表'
TITLE = '集合、逻辑、计算'
TITLE_SHORT = r'集合、逻辑、\\ 计算'
SUBTITLE = '元逻辑开放导论'
VERSION = ('2025 年秋季', 'F25')  # 22 Dec 2026, fork 1: his season translated, as in the other books and Pedro Lima's Portuguese
KEYWORDS = ['元逻辑', '一阶逻辑', '集合论', '图灵机']
REMIXED = r'改编者：\OLPauthor'
AILINE = '人工智能翻译（KokunoYumeto 译丛）'
AICOLOPHON = ('简体中文译文由人工智能完成，未经人工审校（KokunoYumeto 译丛）。本书的前言、'
              '各章小结与术语表由 Gemini 4 Neon（Google，极高努力度，extra high effort）翻译；'
              '翻译各章正文所用的模型见本译本的 README。')
TOKENS = ''
README_LINE = ('**教科书:** 《[集合、逻辑、计算](textbooks/sets-logic-computation)》，Richard Zach 所著 _Sets, Logic, Computation_ 的简体中文译本：'
  '[屏幕版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-screen-zh.pdf)、'
  '[打印版（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-print-zh.pdf)、'
  '[封面（PDF）](https://github.com/KokunoYumeto/open-logic-zh-hans-cn/releases/latest/download/slc-print-cover-zh.pdf)。')

PREFACE = r'''\chapter{前言}

本书是一部元逻辑导论，尤其面向计算机科学与哲学专业的学生。之所以称为“元逻辑”，
是因为它是研究逻辑本身的学科。狭义的逻辑关注有效推理的准则，而其符号形式或
形式化版本借助形式语言（例如命题逻辑与一阶逻辑的语言）来呈现这些准则。元逻辑
则研究这些语言以及使用这些语言的正确推理准则的性质。它所研究的主题包括：如何
赋予这些形式语言的表达式以精确意义、如何为有效推理的准则提供辩护，以及各种
!!{derivation}系统具有哪些性质（包括它们的计算性质）。这些问题本身既重要又
有趣，因为所研究的语言与!!{derivation}系统应用于许多不同领域——尤其是数学、
哲学、计算机科学与语言学——同时它们也作为范例，展示一般而言应当如何研究形式
系统。我们在这里研究的逻辑语言并非人们唯一感兴趣的语言。例如，语言学家与哲学家
对远比命题逻辑和一阶逻辑语言复杂得多的语言感兴趣，而计算机科学家则对完全不同
\emph{种类}的语言感兴趣，例如编程语言。我们所讨论的方法——如何为形式语言给出
语义、如何证明关于形式语言的结论、如何研究形式语言的性质——在这些情形下同样
适用。

如同任何学科一样，元逻辑既有一批结论或事实，也有一套方法与技术，本书对两者均有
涵盖。许多学生在这门课程之外未必需要掌握我们讨论的所有结论，但他们将会需要并
运用我们用来确立这些结论的方法。譬如，勒文海姆--斯科伦定理在计算机科学中并不常
出现，但我们用来证明它的方法却经常出现。另一方面，我们讨论的许多结论确实与某些
争论相关，例如科学哲学与形而上学中的争论。哲学专业的学生在这门课程之外也许不必
能够证明这些结论，但他们确实需要理解这些结论说的是什么——而只有当你认真思考过
确立这些结论所需的定义与证明时，你才算真正\emph{理解}了它们。在某种程度上，
这正是本书所涵盖的结论与方法被推荐——在有些情况下甚至被规定为必修——供计算机
科学与哲学专业学生学习的原因。

全书内容分为三个部分。\Olref[sfr][][]{part}讨论集合论。历史上，逻辑与元逻辑
同所谓的“数学基础”联系极为紧密。数学基础处理的问题是：整数、有理数与实数、
函数、空间等数学对象归根结底应当如何理解。集合论给出了一种回答（还有其他回答），
因此集合论与逻辑长期以来一直并行研究。集合、关系与函数在任何形式研究中都无处
不在，不仅在数学中如此，在计算机科学以及哲学中某些较为技术性的领域也是如此。
当然，为了表述和证明关于逻辑的语义与证明论以及可计算性基础的结论，拥有一套用来
展开论述的术语体系是必不可少的。例如，我们将谈论表达式集合、后承关系与可推导性
关系、谓词符号的解释（它们其实是关系）、可计算函数，以及它们之间的各种关系和
利用它们所作的构造。为这些对象引入简写符号，并深入思考集合、关系与函数的一般
性质，将会大有助益。如果你还不习惯数学思维以及撰写数学证明，不妨把讲述集合论的
第一部分当作训练场：所有基本定义都会给出，我们将利用这些定义一步步给出越来越
复杂的证明。请注意，理解这些证明——并且能够自己寻找并写出这些证明——也许比理解
结论本身更重要，在第一部分中尤其如此。如果数学思维对你来说还是新鲜事物，那么
认真思考例题与习题就显得尤为重要。

不过，在第一部分中我们仍将确立一项重要结论。这一结论——康托尔定理——依赖于整个
科学界所能见到的最引人注目的概念分析范例之一，即康托尔对无穷的分析。数个世纪
以来，无穷一直令数学家与哲学家同样困惑。在康托尔之前，没有人知道该如何恰当地
思考无穷。许多人甚至认为去思考无穷本身就是错误的，并相信“无穷汇集”这一概念自身
就是不连贯的。康托尔使无穷成为了我们可以连贯地加以研究的主题，并发展出了一整套
关于无穷汇集的理论——以及可以用来衡量无穷汇集大小的无穷数理论。他证明了无穷有
不同的层级。这套关于“超限”数的理论优美而精巧，我们不会深入太多；但我们将能够
证明无穷确实有不同的层级，具体来说，存在“可枚举”与“不可枚举”的无穷层级。这一
结论既有重要应用，同时也是任何称职的数学家、计算机科学家与哲学家都应当知晓的
成果。

在\olref[fol][][]{part}中，我们转向一阶逻辑。我们将定义一阶逻辑的语言及其语义，
也就是说，什么是一阶结构，以及一阶逻辑的句子何时在一个结构中为真。这将使我们
能够完成两件重要的事：(1)~我们可以以数学的精确性定义，一个句子何时是另一个句子
的逻辑后承。(2)~我们还可以考察，构成一阶结构的那些关系如何由在其中为真的句子
所描述——也就是所刻画。这尤其会引导我们讨论公理化方法，即用一阶语言的句子来
刻画特定种类的结构。接下来我们将研究证明论，考察格哈德·根岑在 20 世纪 30 年代
所定义的相继式演算与自然演绎的原始版本。（你的任课教师可能会选择只讲其中一种；
那样的话，凡提及“!!{derivation}”与“!!{derivability}”之处，指的都是教师所选的
那一系统。）后承这一语义概念与!!{derivability}这一句法概念，为我们提供了两种
截然不同的方式，来把“一个句子可以从另一些句子推出”这一想法精确化。可靠性定理与
完备性定理把这两种刻画联系在一起。特别地，我们将证明哥德尔完备性定理：它断言，
每当一个句子是另一些句子的语义后承时，它也同样从那些句子!!{derivable}。一种
等价的表述是：如果一组句子是一致的——也就是说，不能从它们中证明出任何矛盾——
那么就存在一个使它们全部为真的结构。

完备性定理的第二种表述也许更令人惊讶。大约在哥德尔证明这一结论的时期（1929 年），
德国数学家大卫·希尔伯特提出了一个著名观点：一致性（即无矛盾性）就是数学存在性
所要求的全部条件。换言之，只要数学家能够连贯地描述一个结构或一类结构，他们就
应当有权相信这类结构确实存在。在当时，许多人认为这个想法荒谬无比：仅仅因为你能
不自相矛盾地描述一个结构，当然推不出这样的结构真的存在。然而，哥德尔完备性定理
所说的恰恰就是这一点。除了这一看似悖谬——无疑在哲学上也颇具吸引力——的方面外，
完备性定理还有两项重要应用，使我们能够进一步证明关于“使给定句子为真的结构之
存在性”的结论。这就是紧致性定理与勒文海姆--斯科伦定理。

在\olref[tur][][]{part}中，我们把逻辑与可计算性联系起来。这里同样有一段历史
渊源：大卫·希尔伯特曾提出一个逻辑学的根本问题——寻找一种机械方法，能够对任意
给定的逻辑句子判定它是否存在证明。对于命题逻辑，这样的方法当然是存在的：只需
检查所有真值表即可，而由于真值表只有有限多个，这一方法最终总能给出正确答案。
对于一阶逻辑，如此直接的方法是行不通的，因为可能的结构有无穷多个（而且结构本身
也可能是无限的）。多年来，逻辑学家一直在努力寻找更巧妙的方法。阿隆佐·邱奇与
艾伦·图灵最终确立了这样的方法并不存在。为了做到这一点，首先必须精确定义一般
意义上的“机械方法”究竟是什么。假若有人提出了一个判定程序，大家大概都会承认
它是一种能行方法。但要证明不存在任何能行方法，就必须先定义“能行方法”，并在此
定义的基础上给出不可能性证明。这正是图灵所做的：他提出了图灵机\footnote{图灵
本人当然并没有这样称呼它。}的构想，作为刻画机械过程在原则上所能做之事的数学
模型。这是借助数学工具对非形式概念进行\emph{概念分析}的又一典范；它对计算机
科学的重要性，或许与康托尔对无穷的分析之于数学同等重要。我们最后一项主要任务是
证明两个不可能性定理：我们将证明所谓的“停机问题”无法由图灵机解决，并最终证明
希尔伯特的（逻辑）“判定问题”同样无法由图灵机解决。

本书是数学性的，这体现在我们讨论数学定义并以数学方式证明我们的结论。但它又不是
那种要求读者具备广泛数学背景知识的数学书。本书的任何内容都不需要代数、三角或
微积分知识。我们也特别努力，使本书不要求读者事先熟悉数学的运作方式：事实上，
本书的部分目的正是\emph{培养}理解和证明我们各项结论所需的推理方式与证明技能。
全书的组织遵循数学惯例，原因只有一个：这些惯例之所以形成，是因为清晰与精确尤为
重要——例如，分清某句话是作为论证的结论而断言、作为另一事物的理由而提出，还是
旨在引入新术语，这一点至关重要。因此，我们遵循数学惯例：凡用来引入新术语或新
符号的段落，均标为“定义”；凡记录一项结果或发现的段落，均标为“定理”“命题”
“引理”或“推论”。除了这些惯例之外，我们将运用你可能已在逻辑入门课中熟悉的逻辑
证明方法，并大量使用\emph{归纳法}来证明结论。附录中有两章专门介绍这些证明方法。

\paragraph{教师说明} 本书内容适合作为一学期的形式逻辑进阶课程教材。我在卡尔加里
大学讲授的 Logic~II 课程中用 12 周讲完这些内容，不过并不会像书中那样面面俱到地
讲授每个细节。例如，我通常只讲自然演绎，而略去含等同的完备性的详细证明。学生们
此前已修过 Logic~I，该课程通常使用
\emph{\href{https://forallx.openlogicproject.org}{forall x: Calgary}} 授课；
该教材使用相同的自然演绎规则，只是采用菲奇格式。

本书最新版本的 PDF 可在
\href{https://slc.openlogicproject.org}{slc.openlogicproject.org} 获取，但
内容更新频繁。CC BY 许可协议赋予您自行下载和分发本书的权利。为确保所有学生在您
使用本书的整个学期里都拿到同一版本，建议您亲自这样做：将决定采用的 PDF 上传至
您的学习管理系统（LMS），而不要仅仅把链接发给学生。您也可以自由委托学校书店印制
PDF，不过有些书店可以直接采购并备货 Amazon 上出售的平装本。

一阶逻辑的句法、语义与证明系统均得到由 Graham Leach-Krouse 开发的免费在线逻辑
教学软件应用 \emph{Carnap}（\href{https://carnap.io}{carnap.io}）的支持。
该应用支持提交并自动批改各类练习，包括自然演绎与相继式演算的!!{derivation}、为
简单理论给出结构，以及符号化练习。此外，在
\href{https://turing.openlogicproject.org}{turing.openlogicproject.org} 还有
一个图灵机模拟器，可用于演示\olref[tur][][]{part}中的内容。该部分中的示例均已
预加载在模拟器中。
'''

SUMMARIES = {
1: r'''\emph{集合}是若干对象的汇集，这些对象就是集合的元素。若 $x$~是~$A$ 的元素，
则记作 $x \in A$。集合具有\emph{外延性}——它们完全由其元素决定。集合可以通过
显式地\emph{列举}元素来给出，也可以通过给出元素所共有的某个性质来给出
（\emph{抽象式}）。外延性意味着，列举或给出集合元素的次序和方式无关紧要。要
证明 $A$ 与~$B$ 是同一个集合（$A = B$），就必须证明~$X$ 的每个元素都是~$Y$ 的
元素，并且反之亦然。

重要的集合包括自然数集（$\Nat$）、整数集（$\Int$）、有理数集（$\Rat$）与实数集
（$\Real$），也包括由对象构成的\emph{串}（$X^*$）和无穷\emph{序列}（$X^\omega$）。
如果 $A$ 的每个元素也都是~$B$ 的元素，则称 $A$~是 $B$ 的\emph{子集}，记作
$A \subseteq B$。集合~$B$ 的所有子集的汇集本身也是一个集合，称为~$B$ 的
\emph{幂集}~$\Pow{B}$。我们可以构成集合的\emph{并集} $A \cup B$ 与\emph{交集}
$A \cap B$。\emph{有序对}~$\tuple{x, y}$ 由两个对象 $x$ 与~$y$ 按这一特定次序
组成。有序对 $\tuple{x, y}$ 与 $\tuple{y, x}$ 是不同的有序对（除非 $x = y$）。
所有满足 $x \in A$ 且 $y \in B$ 的有序对 $\tuple{x, y}$ 组成的集合称为 $A$ 与
$B$ 的\emph{笛卡尔积}~$A \times B$。我们把 $A \times A$ 记作 $A^2$；例如，
$\Nat^2$ 就是自然数有序对的集合。
''',
2: r'''集合~$A$ 上的\emph{关系}~$R$ 是联系~$A$ 中元素的一种方式。若该关系在 $x$ 与~$y$
之间\emph{成立}，就记作 $Rxy$。形式上，可以把 $R$ 看作由所有使~$Rxy$ 成立的
有序对 $\tuple{x,y} \in A^2$ 组成的集合。小于、大于、等于、整除、等长、作为子集
以及等大，都是关系的重要例子（分别定义在数集、串集或集合的集合上）。\emph{图}是
直观表示关系的一般方式。但图也可以看作一个二元关系（\emph{边}关系）连同底层的
\emph{顶点}集。

有些关系共有某些特征，因而特别有趣或有用。若每个对象都与自身满足~$R$，则称
关系~$R$ 是\emph{自反的}；若对任意 $x$ 和 $y$，只要 $Rxy$ 成立就有 $Ryx$ 成立，
则称它是\emph{对称的}；若 $Rxy$ 与 $Ryz$ 保证~$Rxz$ 成立，则称它是\emph{传递的}。
同时具有这三种性质的关系是\emph{等价关系}。若 $Rxy$ 与 $Ryx$ 保证~$x=y$，则称
该关系是\emph{反对称的}。\emph{偏序}是指自反、反对称且传递的关系。\emph{线序}
是满足如下条件的偏序：对任意 $x$ 与~$y$，或者 $Rxy$，或者 $x=y$，或者 $Ryx$。
（一般地，具有这一性质的关系称为\emph{连通的}。）

由于关系本身是（有序对的）集合，可以像对集合一样对它们施行运算（例如，可以构成
关系的并集与交集）。也可以把关系首尾相接（\emph{相对积}~$R \mid S$）。若将~$R$
与自身取任意多次相对积，便得到~$R$ 的\emph{传递闭包}~$R^+$。
''',
3: r'''\emph{函数}~$f\colon A \to B$ 把\emph{定义域}~$A$ 中的每个元素映到\emph{陪域}~$B$
中的唯一元素。若 $x \in A$，则称~$f$ 将 $x$ 映到的那个 $y$ 为 $f$~在\emph{自变量}~$x$
处的\emph{值}~$f(x)$。若 $A$ 是有序对的集合，就可以把函数~$f$ 看作取两个自变量。
$f$ 的\emph{值域}~$\ran{f}$ 是~$B$ 中由~$f$ 的所有值构成的子集。

若 $\ran{f} = B$，则称 $f$ 是\emph{满射}。值~$f(x)$ 是唯一的，这首先意味着 $f$
只把 $x$ 映到一个 $f(x)$，绝不会多于一个。如果 $f(x)$ 在如下意义上也是唯一的——
没有任何两个不同的自变量被映到同一个值——则称 $f$ 是\emph{单射}。同时为单射与
满射的函数称为\emph{双射}。

双射函数具有唯一的\emph{逆函数}~$f^{-1}$。函数也可以串联起来：函数 $(g \circ f)$
是 $f$ 与 $g$ 的\emph{复合}。单射函数的复合仍是单射，满射函数的复合仍是满射，而
$(f^{-1} \circ f)$ 是恒等函数。

如果放宽要求，不再要求 $f$ 对每个 $x \in A$ 都有值，就得到\emph{偏函数}的概念。
若 $f\colon A \pto B$ 是偏函数，且 $f$ 在自变量~$x$ 处有值，则称 $f(x)$
\emph{有定义}，记作 $f(x) \fdefined$；否则称 $f(x)$ \emph{未定义}，记作
$f(x) \fundefined$。任意（偏）函数~$f$ 都对应一个关系，即 $f$ 的\emph{图}~$R_f$，
该关系成立当且仅当 $f(x) = y$。
''',
4: r'''如果集合~$A$ 是有限的，其大小可以用一个自然数来衡量，并且可以通过比较这些数来
比较集合的大小。如果集合是无限的，情况就更复杂了。无穷的第一个层级是\emph{可列}
集合的层级。如果集合~$A$ 的元素可以排列成一个\emph{枚举}（即单向无限列表），
也就是说，当存在满射函数~$f\colon \PosInt \to A$ 时，就称它是可枚举的。如果它
可枚举但并非有限，它就是可列的。康托尔的\emph{之字形法}表明，可列集合中元素
有序对所成的集合也是可枚举的；这可用来证明，甚至有理数集~$\Rat$ 也是可枚举的。

然而，存在不可枚举的无限集：这类集合称为\emph{不可枚举}集合。证明一个集合不可
枚举有两种方法：直接用\emph{对角线论证}，或通过\emph{归约}。给出对角线论证时，
我们先假设所讨论的集合~$A$ 可枚举，再利用假想的枚举定义一个~$A$ 的元素，使其依
定义方式必然不同于该枚举中的每个元素。由此可知，该枚举归根结底不可能是整个~$A$
的枚举，于是我们就证明了~$A$ 不可能存在枚举。归约则通过把~$A$ 的每个元素以满射
方式关联到某个已知不可枚举集合~$B$ 的元素，来证明 $A$ 不可枚举。如果这能够做到，
那么 $A$ 的一个假想枚举就会给出~$B$ 的一个枚举。由于 $B$ 不可枚举，所以~$A$
不可能存在枚举。

一般而言，无限集可以按大小比较：若 $A$ 与 $B$ 之间存在双射，则它们大小相同，
或者说\emph{等势}。我们也可以规定：若存在从 $A$ 到~$B$ 的单射函数，则 $A$ 不大于~$B$
（$\cardle{A}{B}$）。由施罗德-伯恩斯坦定理，这确实为无限集提供了按大小排列的序。
最后，\emph{康托尔定理}断言，对任意 $A$ 都有 $\cardless{A}{\Pow{A}}$。这是我们
关于 $\Pow{\PosInt}$ 不可枚举这一结论的推广，表明无穷并非只有两个层级，而是有
无穷多个层级。
''',
6: r'''\emph{一阶语言}由\emph{常元符号}、\emph{函数符号}与\emph{谓词符号}组成。函数
符号与常元符号各取规定数目的自变量。例如，在\emph{算术语言}中，我们有一个常元
符号~$\Obj 0$、一个一元函数符号 $\prime$、两个二元函数符号~$+$ 与 $\times$，
以及一个二元谓词符号~$<$。我们由\emph{变元}、常元符号与函数符号构成语言的
\emph{项}。再由语言的项连同其谓词符号以及\emph{等号谓词}~$\eq$，构成\emph{原子
公式}。进而由原子公式借助逻辑联结词 $\lnot$、$\lor$、$\land$、$\lif$、$\liff$
以及量词 $\lforall$ 和 $\lexists$，构成该语言的公式。由于我们在构造项与公式的
过程中始终注意加上必要的括号，每个公式都恰好只有一种读法。这使得我们可以按公式
的结构用归纳法来定义概念。

变元在公式中的出现有时受相应量词的管辖：如果一个变元出现在某个量词的\emph{辖域}
内，就认为它是\emph{受约束的}，否则是\emph{自由的}。这些概念都具有归纳定义，
我们同样用归纳法定义在公式中用一个项\emph{代入}一个变元的运算。不含自由变元
出现的公式称为\emph{句子}。
''',
7: r'''一阶语言的\emph{语义}由该语言的一个\emph{结构}给出。结构包含一个\emph{论域}，
并且为每个常元符号指派该论域中的元素。函数符号由论域上的函数解释，关系符号由
论域上的关系解释。从变元集到论域的函数称为\emph{变元赋值}。\emph{满足}关系把
结构、变元赋值与公式联系起来；$\Sat{M}{!A}[s]$ 按~$!A$ 的结构归纳定义。
$\Sat{M}{!A}[s]$ 只取决于~$!A$ 中实际出现的符号的解释，特别地，若 $!A$ 不含
自由变元，则它不依赖于 $s$。因此，若 $!A$ 是句子，只要对任意（或所有）~$s$ 有
$\Sat{M}{!A}[s]$，就有 $\Sat{M}{!A}$。

满足关系是一切语义概念的基础。若句子在每个结构中都得到满足，则称它是\emph{有效的}，
记作 $\Sat{{}}{!A}$。句子 $!A$ 是句子集~$\Gamma$ 的\emph{语义后承}
（$\Gamma \Entails !A$），当且仅当对所有满足~$\Gamma$ 中每个句子的 $\Struct{M}$，
都有 $\Sat{M}{!A}$。集合~$\Gamma$ 是\emph{可满足的}，当且仅当存在某个结构满足~$\Gamma$
中的每个句子；否则称它是\emph{不可满足的}。这些概念相互关联，例如，$\Gamma \Entails !A$
当且仅当 $\Gamma \cup \{\lnot !A\}$ 不可满足。
''',
8: r'''句子集在某种意义上描述了使其同时为真的那些结构；这些结构就是它们的\emph{模型}。
反过来，若从一个结构或一组结构出发，我们可能关心它们作为模型的那些句子组成的集合，
这就是该结构或这组结构的\emph{理论}。任何这样的句子集都具有如下性质：凡是它们
语义后承的句子都已经在该集合中；它们是\emph{闭合的}。更一般地，如果集合 $\Gamma$
对语义后承闭合，就称它为一个理论；如果 $\Gamma$ 由~$\Delta$ 语义后承的所有句子
组成，就称 $\Gamma$ 由~$\Delta$ \emph{公理化}。

数学提供了许多理论的例子，例如线序理论、群论，以及算术理论（如由皮亚诺公理公理化
的理论）。但其他学科中也有许多重要理论的例子，例如，关系数据库可以看作理论，而
形而上学则关注可以公理化的部分关系理论。

在建立一个理论以供研究时，一个重要问题是其语言是否具有足够的表达力，使我们能够
表述我们希望该理论谈论的一切；另一个问题是它是否足够强，能够证明我们希望它证明的
结论。为了\emph{表达}一个关系，我们需要一个带有相应数目自由变元的公式。在\emph{集合论}
中，我们只有 $\in$ 这一个关系符号，但它使我们能够用 $\lforall[u][(u \in x \lif u \in y)]$
来表达 $x \subseteq y$。事实上，\emph{策梅洛--弗兰克尔集合论}~$\Log{ZFC}$ 足够
强大，仅凭寥寥几条公理以及一连串越来越复杂的定义（如~$\subseteq$ 的定义），就足以
表达（几乎）每一条数学陈述，并（几乎）证明每一个数学定理。
''',
10: r'''\emph{证明系统}提供了纯句法的方法，用来刻画句子之间的后承与相容性。\emph{相继式
演算}就是这样一种证明系统。其中的\emph{推导}由一棵相继式树构成（相继式
$\Gamma \Sequent \Delta$ 由两个用~$\Sequent$ 分隔的公式序列组成）。位于!!a{derivation}
最顶端的相继式是形如 $!A \Sequent !A$ 的\emph{初始相继式}。为使该!!{derivation}
正确，所有其他相继式都必须由若干条\emph{推理规则}之一正确推出。这些规则成对出现：
对每个联结词与量词，各有一条作用于相继式左侧的规则和一条作用于右侧的规则。例如，
若相继式 $\Gamma \Sequent \Delta, !A \lif !B$ 由规则 $\RightR{\lif}$ 推出，则其
前一个相继式（即\emph{前提}）必须是 $!A, \Gamma \Sequent \Delta, !B$。还有一些
规则允许调整相继式中句子的次序或数目，例如 \RightR{\Exchange} 规则允许交换相继式
右侧的两个公式。

若存在相继式 $\quad \Sequent !A$ 的!!a{derivation}，就称 $!A$ 是一个\emph{定理}，
记作~$\Proves !A$。若存在 $\Gamma_0 \Sequent !A$ 的!!a{derivation}，其中 $\Gamma_0$
中的每个 $!B$ 都属于~$\Gamma$，就称 $!A$ \emph{可由}~$\Gamma$ \emph{推导}，记作
$\Gamma \Proves !A$。若存在 $\Gamma_0 \Sequent \quad$ 的!!a{derivation}，其中
$\Gamma_0$ 中的每个 $!B$ 都属于~$\Gamma$，就称 $\Gamma$ \emph{不一致}，否则称它
\emph{一致}。这些概念相互关联，例如，$\Gamma \Proves !A$ 当且仅当
$\Gamma \cup \{\lnot !A\}$ 不一致。它们也与相应的语义概念相关联，例如，若
$\Gamma \Proves !A$，则 $\Gamma \Entails !A$。证明系统的这一性质——凡可由 $\Gamma$
推导出的，必为~$\Gamma$ 的语义后承——称为\emph{可靠性}。\emph{可靠性定理}通过对
!!{derivation}的长度作归纳来证明，表明只要前提相继式有效，每一步单个推理都会保持
结论相继式的有效性。
''',
11: r'''\emph{证明系统}提供了纯句法的方法，用来刻画句子之间的后承与相容性。\emph{自然
演绎}就是这样一种证明系统。其中的\emph{推导}由一棵公式树构成。位于!!a{derivation}
最顶端的公式是\emph{假设}。为使该!!{derivation}正确，所有其他公式都必须由若干条
\emph{推理规则}之一正确推出。这些规则成对出现：对每个联结词与量词，各有一条引入
规则和一条消去规则。例如，若公式~$!A$ 由规则 $\Elim{\lif}$ 推出，则其前面的公式
（即\emph{前提}）必须是 $!B \lif !A$ 与 $!B$（对某个~$!B$）。有些推理规则还允许
\emph{解除}假设。例如，若使用 $\Intro{\lif}$ 从 $!B$ 推出 $!A \lif !B$，则在通向
前提~$!B$ 的!!{derivation}中，任何作为假设出现的~$!A$ 都可以被解除，并赋予一个
同时记录在该次推理旁的标号。

若存在终公式为~$!A$ 且所有假设均已解除的!!a{derivation}，就称 $!A$ 是一个
\emph{定理}，记作~$\Proves !A$。若所有未解除假设都属于某个集合~$\Gamma$，就称
$!A$ \emph{可由}~$\Gamma$ \emph{推导}，记作 $\Gamma \Proves !A$。若
$\Gamma \Proves \lfalse$，就称 $\Gamma$ \emph{不一致}，否则称它\emph{一致}。
这些概念相互关联，例如，$\Gamma \Proves !A$ 当且仅当 $\Gamma \cup \{\lnot !A\}$
不一致。它们也与相应的语义概念相关联，例如，若 $\Gamma \Proves !A$，则
$\Gamma \Entails !A$。证明系统的这一性质——凡可由 $\Gamma$ 推导出的，必为~$\Gamma$
的语义后承——称为\emph{可靠性}。\emph{可靠性定理}通过对!!{derivation}的长度作
归纳来证明，表明只要各前提是其未解除假设的语义后承，每一步单个推理都会保持其结论
是开放假设的语义后承。
''',
12: r'''\emph{完备性定理}是\emph{可靠性定理}的逆命题。它的一种形式断言：若
$\Gamma \Entails !A$，则 $\Gamma \Proves !A$；另一种形式断言：若 $\Gamma$ 一致，
则它可满足。我们证明了第二种形式（并由第二种形式推出第一种形式）。这一证明颇为
复杂，需要若干步骤。我们从一个一致集~$\Gamma$ 出发。首先加入无穷多个新的常元
符号~$c_i$，以及形如 $\lexists[x][!A(x)] \lif !A(c)$ 的公式，其中扩充语言中每个
含一个自由变元的公式~$!A(x)$ 都与一个新常元配对。这样就得到了一个包含~$\Gamma$
的\emph{饱和}一致句子集。它仍然一致。接着我们取该集合并将其扩张为一个\emph{完备
一致集}。完备一致集具有一个很好的性质：对任意句子~$!A$，要么 $!A$ 属于该集合，
要么 $\lnot !A$ 属于该集合（但绝不同时属于）。由于我们是从饱和集出发的，现在便
得到了一个包含~$\Gamma$ 的饱和、完备、一致句子集~$\Gamma^*$。由这个集合可以定义
一个结构~$\Struct{M}$，使得 $\Sat{M(\Gamma^*)}{!A}$ 当且仅当 $!A \in \Gamma^*$。
特别地，$\Sat{M(\Gamma^*)}{\Gamma}$，也就是说 $\Gamma$ 是可满足的。若语言中含有
$=$，则构造会稍复杂一些。

由完备性定理可以得出两条重要推论。\emph{紧致性定理}断言：$\Gamma \Entails !A$
当且仅当存在有限的 $\Gamma_0 \subseteq \Gamma$ 使得 $\Gamma_0 \Entails !A$。
等价地表述就是：$\Gamma$ 可满足，当且仅当每个有限的 $\Gamma_0 \subseteq \Gamma$
都可满足。紧致性定理可用于证明具有某些性质的结构的存在性。例如，我们可以用它证明，
任何具有任意大有限模型的理论都有无限模型。这特别意味着，有限性不能在一阶逻辑中
表达。第二条推论是\emph{勒文海姆--斯科伦定理}，它断言每个可满足的 $\Gamma$ 都有
一个可枚举模型。这反过来表明，不可枚举性不能在一阶逻辑中表达。
''',
14: r'''\emph{图灵机}是一种理想化的计算机制。它由一条单向无限的\emph{纸带}组成，纸带
划分为许多方格，每个方格都可以容纳一个来自预先确定字母表的\emph{符号}。机器通过
沿纸带移动一个\emph{读写头}来运作。它还可以处于预先确定数目个\emph{状态}之一。
读写头的动作由一组指令决定；每条指令取决于机器处于某个特定状态并读到某个特定符号，
并规定机器将在当前方格写入哪个符号、读写头向左移动一格、向右移动一格还是留在原处，
以及机器将切换至哪个状态。如果纸带上写有作为符号序列表示的某个\emph{输入}，并且
机器置于指定的初始状态、读写头读取输入的最左方格，那么指令集就会逐步决定机器的
一列\emph{配置}：纸带内容、读写头位置与机器状态。如果机器遇到一个配置，其中指令集
对当前所读符号与状态的组合没有给出指令，机器就\emph{停机}，此时纸带上的内容就是
\emph{输出}。

数可以非常容易地表示为图灵机纸带上的笔画序列。我们称一个函数 $\Nat \to \Nat$ 是
\emph{图灵可计算的}，如果存在一台图灵机，每当以~$n$ 的一进制表示作为输入启动时，
它最终总会停机，且纸带上留有~$f(n)$ 的一进制表示作为输出。许多熟悉的算术函数都
容易（或不那么容易）被证明是图灵可计算的。除了图灵机之外，人们还提出了许多其他
计算模型；结果始终表明，在这些模型中可计算的算术函数同样也是图灵可计算的。这被
视作对\emph{Church--Turing 论题}的支持，该论题断言：每个能够能行计算的算术函数
都是图灵可计算的。
''',
15: r'''图灵机由其指令集决定，而指令集是五元组的有限集合（对每个状态与所读符号，规定
新状态、写入符号及读写头移动方向）。五元组的有限集合是可枚举的，因此有办法为每个
图灵机指令集关联一个数。在固定的此类方案下，与一台图灵机的指令集相关联的那个数
就是该图灵机的\emph{指标}。这样一来，我们就可以通过谈论图灵机的指标，间接地
“谈论”图灵机。

关于图灵机行为的一个重要问题是它们最终是否会停机。设 $h(e, n)$ 为如下函数：如果
指标为~$e$ 的图灵机在以输入~$n$ 启动时停机，则其值为 $1$，否则为 $0$。它称为
\emph{停机函数}。停机函数本身是否图灵可计算这一问题称为\emph{停机问题}。答案是
否定的：停机问题不可解。这一结论通过一个对角线论证确立。

停机问题只是形如“能否用图灵机实现 $X$？”这一大类问题中的一个例子。逻辑学的另一
核心问题是\emph{一阶逻辑的判定问题}：是否存在一台图灵机，能够判定给定的句子是否
有效？这一著名问题同样得到了否定解答：判定问题不可解。这一结论通过一个归约论证
确立：我们可以为每台图灵机~$M$ 与输入~$w$ 关联一个一阶句子~$T(M, w) \lif E(M, w)$，
该句子有效当且仅当 $M$ 以输入~$w$ 启动时停机。因此，如果判定问题可解，我们就可以
利用它来解决停机问题。
''',
}

GLOSSARY_TEX = r'''\newglossaryentry{dtheorem}{
  name = {演绎定理},
  sort = {yanyidingli},
  description = {把一个句子从某个假设出发的语义后承与可推导性，同相应条件句的
    语义后承与可推导性联系起来。其语义形式（\olref[fol][syn][sem]{thm:sem-deduction}）
    断言：$\Gamma \cup \{!A\} \Entails !B$ 当且仅当 $\Gamma \Entails !A \lif
    !B$。其证明论形式断言：$\Gamma \cup \{!A\} \Proves !B$ 当且仅当
    $\Gamma \Proves !A \lif !B$}}

\newglossaryentry{set-extensionality} {
  name={外延性（集合的）},
  sort={waiyanxingjihe},
  description={集合 $A$ 与~$B$ 相同（$A = B$），当且仅当~$A$ 的每个元素也是~$B$
    的元素，并且反之亦然（见\olref[sfr][set][bas]{sec}）}}

\newglossaryentry{sat-extensionality}{
  name = {外延性（满足的）},
  sort = {waiyanxingmanzu},
  description = {公式~$!A$ 是否得到满足，只取决于对~$!A$ 中实际出现的非逻辑符号
    与自由变元所作的指派}}

\newglossaryentry{set} {
  name=集合,
  sort={jihe},
  description={若干对象的汇集，不考虑给出它的方式、集合中对象的次序以及对象的
    重复次数（见\olref[sfr][set][bas]{sec}）} }

\newglossaryentry{symmetric} {
  name=对称,
  sort={duichen},
  description={$R$ 是对称的，当且仅当只要 $Rxy$ 成立，也有 $Ryx$ 成立
    （见\olref[sfr][rel][prp]{sec}）} }

\newglossaryentry{cp} {
  name=笛卡尔积,
  sort={dikaerji},
  symbol = {\ensuremath{A \times B}},
  description={由 $A$ 与 $B$ 的元素构成的所有有序对组成的集合；$A
    \times B = \Setabs{\tuple{x, y}}{x \in A \text{ 且 } y \in B}$
    （见\olref[sfr][set][pai]{sec}）} }

\newglossaryentry{subset} {
  name=子集,
  plural=子集,
  sort={ziji},
  symbol = {\ensuremath{A \subseteq B}},
  description = {其每个元素都是给定集合~$B$ 的元素的集合
    （见\olref[sfr][set][sub]{sec}）} }

\newglossaryentry{finsequence} {
  name = {序列（有限）},
  sort = {xulieyouxian},
  symbol = {\ensuremath{A^*}},
  description = {由~$A$ 的元素组成的有限串；对某个 $n$ 而言属于 $A^n$ 的元素
    （见\olref[sfr][set][imp]{sec}）}}

\newglossaryentry{infsequence} {
  name = {序列（无穷）},
  sort = {xuliewuqiong},
  symbol = {\ensuremath{A^\omega}},
  description = {由~$A$ 的元素组成的无缺项、无止境的序列；形式上是一个函数
    $s\colon \PosInt \to A$（见\olref[sfr][set][imp]{sec}）}}

\newglossaryentry{ps} {
  name=幂集,
  sort={miji},
  symbol = {\ensuremath{\Pow{A}}},
  description={由集合~$A$ 的所有\glspl{subset}组成的集合，
    $\Pow{A} = \Setabs{x}{x \subseteq A}$（见\olref[sfr][set][sub]{sec}）} }

\newglossaryentry{union} {
  name=并集,
  sort={bingji},
  symbol = {\ensuremath{A \cup B}},
  description={把 $A$ 与 $B$ 的所有元素合在一起组成的集合：$A
    \cup B = \Setabs{x}{x \in A \lor x\in B}$（见\olref[sfr][set][uni]{sec}）} }

\newglossaryentry{intersection} {
  name=交集,
  sort={jiaoji},
  symbol = {\ensuremath{A \cap B}},
  description={同时作为 $A$ 与~$B$ 之元素的所有对象组成的集合：$A \cap B =
    \Setabs{x}{x \in A \land x\in B}$（见\olref[sfr][set][uni]{sec}）} }

\newglossaryentry{difference} {
  name=差集,
  sort={chaji},
  symbol = {\ensuremath{A \setminus B}},
  description={$A$ 中所有不同时属于~$B$ 的元素组成的集合：$A \setminus B =
    \Setabs{x}{x \in A \text{ 且 } x \notin B}$
    （见\olref[sfr][set][uni]{sec}）} }

\newglossaryentry{disjoint}{
  name=不相交,
  sort={buxiangjiao},
  description={没有共同元素的两个集合（见\olref[sfr][set][uni]{sec}）}}

\newglossaryentry{composition} {
  name=复合,
  sort={fuhe},
  symbol = {\ensuremath{g \circ f}},
  description={将 $f$ 与 $g$“串联起来”所得的函数；$(g \circ f)(x) = g(f(x))$
    （见\olref[sfr][fun][cmp]{sec}）} }

\newglossaryentry{function} {
  name=函数,
  plural=函数,
  sort={hanshu},
  symbol = {\ensuremath{f \colon A \to B}},
  description={把\gls{fdomain}~$A$ 中的每个元素映射到陪域~$B$ 中一个元素的映射
    （见\olref[sfr][fun][bas]{sec}）} }

\newglossaryentry{fdomain} {
  name = {定义域（函数的）},
  text = {定义域},
  sort = {dingyiyuhanshu},
  symbol = {\ensuremath{\dom{f}}},
  description = {使（偏）函数有定义的对象组成的集合
    （见\olref[sfr][fun][bas]{sec}）}}

\newglossaryentry{range}{
  name = 值域,
  sort = {zhiyu},
  symbol = {\ensuremath{\ran{f}}},
  description = {陪域中由 $f$ 实际输出的元素构成的子集；$\ran{f} =
    \Setabs{y \in B}{f(x) = y \text{ 对某个 $x \in A$ 成立}}$
    （见\olref[sfr][fun][bas]{sec}）}}

\newglossaryentry{graph} {
  name={图（函数的）},
  sort={tuhanshu},
  description={当 $f\colon A \pto B$ 时，由 $R_f = \Setabs{\tuple{x,y}}{f(x) = y}$
    定义的关系 $R_f \subseteq A \times B$（见\olref[sfr][fun][rel]{sec}）} }

\newglossaryentry{inverse} {
  name=逆函数,
  sort={nihanshu},
  description={若 $f\colon A \to B$ 是\gls{bijection}，则 $f^{-1} \colon
    B \to A$ 是满足如下条件的函数：$f^-1(y)$ 是使得 $f(x) = y$ 成立的那个
    唯一的 $x \in A$（见\olref[sfr][fun][inv]{sec}）} }

\newglossaryentry{pf} {
  name=偏函数,
  sort={pianhanshu},
  symbol = {\ensuremath{f \colon A \pto B}},
  description={偏函数是一种映射，它为~$A$ 的每个元素至多指定~$B$ 中的一个元素。
    若 $f$ 为 $x \in A$ 指定了~$B$ 中的一个元素，则 $f(x)$ 有定义，否则未定义
    （见\olref[sfr][fun][par]{sec}）} }

\newglossaryentry{tc} {
  name=传递闭包,
  sort={chuandibibao},
  symbol = {\ensuremath{R^+}},
  description={包含~$R$ 的最小\gls{transitive}关系
    （见\olref[sfr][rel][ops]{sec}）} }

\newglossaryentry{ir} {
  name=逆关系,
  sort={niguanxi},
  symbol = {\ensuremath{R^{-1}}},
  description={将关系 $R$“倒转”所得的关系；$R^{-1} =
    \Setabs{\tuple{y, x}}{\tuple{x, y} \in R}$（见\olref[sfr][rel][ops]{sec}）} }

\newglossaryentry{preorder} {
  name=预序,
  sort={yuxu},
  description={既\gls{reflexive}又\gls{transitive}的关系
    （见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{po} {
  name=偏序,
  sort={pianxu},
  description={\gls{reflexive}、\gls{anti-symmetric}且\gls{transitive}的关系
    （见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{to} {
  name=全序,
  sort={quanxu},
  description={见\gls{lo}}}

\newglossaryentry{irreflexive} {
  name=反自反,
  sort={fanzifan},
  description={$R$ 是反自反的，如果不存在 $x \in A$ 使 $Rxx$ 成立
    （见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{asymmetric} {
  name=非对称,
  sort={feiduichen},
  description={$R$ 是非对称的，如果不存在有序对 $x,y\in A$ 使 $Rxy$ 与 $Ryx$
    同时成立（见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{so} {
  name=严格序,
  sort={yangexu},
  description={\gls{irreflexive}、\gls{asymmetric}且\gls{transitive}的关系
    （见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{slo} {
  name=严格线序,
  sort={yangexianxu},
  description={连通的\gls{so}（见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{lo} {
  name=线序,
  sort={xianxu},
  description={连通的\gls{po}（见\olref[sfr][rel][ord]{sec}）} }

\newglossaryentry{br} {
  name=二元关系,
  sort={eryuanguanxi},
  description={$A^{2}$ 的一个子集；我们把 $\tuple{x, y} \in R$ 记作 $Rxy$
    （或 $xRy$）（见\olref[sfr][rel][set]{sec}）} }

\newglossaryentry{reflexive} {
  name=自反,
  sort={zifan},
  description={$R$ 是自反的，当且仅当对每个 $x \in A$ 都有 $Rxx$
    （见\olref[sfr][rel][prp]{sec}）} }

\newglossaryentry{transitive} {
  name=传递,
  sort={chuandi},
  description={$R$ 是传递的，当且仅当只要 $Rxy$ 与 $Ryz$ 成立，也有 $Rxz$ 成立
    （见\olref[sfr][rel][prp]{sec}）} }

\newglossaryentry{anti-symmetric} {
  name=反对称,
  sort={fanduichen},
  description={$R$ 是反对称的，当且仅当只要 $Rxy$ 与 $Ryx$ 同时成立，就有 $x=y$；
    换言之：若 $x\neq y$，则并非 $Rxy$ 或并非 $Ryx$
    （见\olref[sfr][rel][prp]{sec}）} }

\newglossaryentry{connected} {
  name=连通,
  sort={liantong},
  description={$R$ 是连通的，如果对所有满足 $x \neq y$ 的 $x, y\in A$，都有
    $Rxy$ 或~$Ryx$（见\olref[sfr][rel][prp]{sec}）} }

\newglossaryentry{er} {
  name={等价关系},
  sort={dengjiaguanxi},
  description={自反、对称且传递的关系（见\olref[sfr][rel][prp]{sec}）} }

\newglossaryentry{sf} {
  name={满射},
  sort={manshe},
  description={$f \colon A \to B$ 是满射，当且仅当~$f$ 的值域是整个~$B$，即对每个
    $y \in B$ 至少存在一个 $x \in A$ 使~$f(x) = y$
    （见\olref[sfr][fun][kin]{sec}）} }

\newglossaryentry{if} {
  name={单射},
  sort={danshe},
  description={$f \colon A \to B$ 是单射，当且仅当对每个 $y \in B$ 至多存在一个
    $x \in A$ 使~$f(x) = y$；等价地，只要 $x \neq x'$ 就有 $f(x) \neq f(x')$
    （见\olref[sfr][fun][kin]{sec}）} }

\newglossaryentry{bijection} {
  name={双射},
  sort={shuangshe},
  description={既是满射又是单射的函数（见\olref[sfr][fun][kin]{sec}）} }

\newglossaryentry{enumeration} {
  name=枚举,
  sort={meiju},
  description={集合~$A$ 中所有元素的一个（可能无穷的）列表；形式上是一个满射函数
    $f\colon \Nat \to A$（见\olref[sfr][siz][enm]{sec}）} }

\newglossaryentry{equinumerous} {
  name=等势,
  sort={dengshi},
  description={$A$ 与 $B$ 等势，当且仅当存在从 $A$ 到 $B$ 的全双射
    （见\olref[sfr][siz][equ]{sec}）} }

\newglossaryentry{finitely satisfiable} {
  name={有限可满足},
  sort={youxiankemanzu},
  description={$\Gamma$ 有限可满足，当且仅当每个有限子集 $\Gamma_0 \subseteq \Gamma$
    都可满足（见\olref[fol][com][com]{sec}）} }

\newglossaryentry{mcs} {
  name=完备一致集,
  sort={wanbeiyizhiji},
  description={一个句子集是完备且一致的，当且仅当它一致，且对每个句子~$!A$，要么
    $!A$ 属于该集合，要么 $\lnot !A$ 属于该集合
    （见\olref[fol][com][ccs]{sec}）} }

\newglossaryentry{mos} {
  name=模型,
  sort={moxing},
  description={使~$\Gamma$ 中每个句子都为真的结构称为~$\Gamma$ 的模型
    （见\olref[fol][mat][exs]{sec}）} }

\newglossaryentry{closed} {
  name=闭合,
  sort={bihe},
  description={句子集~$\Gamma$ 是闭合的，当且仅当只要 $\Gamma \Entails !A$ 就有
    $!A \in \Gamma$。集合 $\Setabs{!A}{\Gamma \Entails !A}$ 称为~$\Gamma$ 的
    闭包（见\olref[fol][mat][int]{sec}）} }

\newglossaryentry{derivability} {
  name=可推导性,
  sort={ketuidaoxing},
  symbol = {\ensuremath{\Gamma \Proves !A}},
  description={在相继式演算中，$!A$ 可由~$\Gamma$ 推导，如果存在\gls{sequent}
    $\Gamma_0 \Sequent !A$ 的一个\gls{derivation}，其中 $\Gamma_0 \subseteq \Gamma$
    是由~$\Gamma$ 中句子组成的有限序列（见\olref[fol][seq][ptn]{sec}）。在自然
    演绎中，$!A$ 可由~$\Gamma$ 推导，如果存在终公式为~$!A$ 且其中每个假设要么
    已解除、要么属于~$\Gamma$ 的推导（见\olref[fol][ntd][ptn]{sec}）} }

\newglossaryentry{theorem} {
  name={定理},
  sort={dingli},
  symbol = {\ensuremath{\Proves !A}},
  description={在相继式演算中，公式~$!A$ 是（逻辑）定理，如果存在相继式
    $\Sequent !A$ 的推导（见\olref[fol][seq][ptn]{sec}）。在自然演绎中，公式~$!A$
    是定理，如果存在所有假设均\gls{discharged}的 $!A$ 的推导
    （见\olref[fol][ntd][ptn]{sec}）。若 $\Gamma \Proves !A$，我们也称 $!A$ 是
    理论~$\Gamma$ 的定理} }

\newglossaryentry{consistent} {
  name=一致,
  sort={yizhi},
  description={在相继式演算中，句子集~$\Gamma$ 是一致的，当且仅当不存在满足
    $\Gamma_0 \subseteq \Gamma$ 的\gls{sequent} $\Gamma_0 \Sequent \quad$ 的
    \gls{derivation}（见\olref[fol][seq][ptn]{sec}）。在自然演绎中，$\Gamma$ 是
    一致的，当且仅当 $\Gamma \Proves/ \lfalse$
    （见\olref[fol][ntd][ptn]{sec}）。若 $\Gamma$ 不一致，则称它为不一致的。} }

\newglossaryentry{inconsistent} {
  name=不一致,
  sort={buyizhi},
  description = {见\gls{consistent}}}

\newglossaryentry{derivation} {
  name=推导,
  plural=推导,
  sort={tuidao},
  description={在相继式演算中，是一棵相继式树，其中每个相继式要么是初始相继式，
    要么由紧邻其上方的相继式依某条推理规则推出（见\olref[fol][seq][rul]{sec}）。
    在自然演绎中，是一棵公式树，其中每个公式要么是假设，要么由紧邻其上方的公式依
    某条推理规则推出（见\olref[fol][ntd][rul]{sec}）} }

\newglossaryentry{eigenvariable}{
  name = 特征变元,
  sort = {tezhengbianyuan},
  description = {在相继式演算中，是 $\LeftR{\lexists}$ 或 $\RightR{\lforall}$
    推理前提中的一个特殊常元符号，它不得出现在结论中（见\olref[fol][seq][rul]{sec}）。
    在自然演绎中，是 $\Elim{\lexists}$ 或 $\Intro{\lforall}$ 推理前提中的一个特殊
    常元符号，它不得出现在结论或任何\gls{undischarged}假设中
    （见\olref[fol][ntd][rul]{sec}）}}

\newglossaryentry{discharged}{
  name = {已解除},
  sort = {yijiechu},
  description = {!!a{derivation}中的一个\gls{assumption}可由其下方的某条推理规则
    解除（此时为该规则与该假设赋予相匹配的标号，例如 $[!A]^2$）。若未被解除，则
    称为未解除（见\olref[fol][ntd][rul]{sec}）}}

\newglossaryentry{undischarged}{
  name = {未解除},
  sort = {weijiechu},
  description = {见\gls{discharged}}}

\newglossaryentry{assumption}{
  name = {假设},
  sort = {jiashe},
  description = {位于!!a{derivation}最顶端的公式，也称为初始公式。它可以是
    \gls{discharged}的，也可以是未解除的（见\olref[fol][ntd][rul]{sec}）}}

\newglossaryentry{soundness} {
  name=可靠性,
  sort={kekaoxing},
  description={!!a{derivation}系统的性质：如果只要 $\Gamma \Proves !A$ 就有
    $\Gamma \Entails !A$，则该系统可靠（见\olref[fol][seq][sou]{sec}与
    \olref[fol][ntd][sou]{sec}）} }

\newglossaryentry{sequent}{
  name=相继式,
  sort={xiangjishi},
  description = {形如 $\Gamma \Sequent \Delta$ 的表达式，其中 $\Gamma$ 与
    $\Delta$ 是有限的句子序列（见\olref[fol][seq][rul]{sec}）} }

\newglossaryentry{sentence} {
  name=句子,
  plural=句子,
  sort={juzi},
  description={不含\gls{free}变元的公式。（见\olref[fol][syn][fvs]{sec}）} }

\newglossaryentry{variable assignment} {
  name=变元赋值,
  plural=变元赋值,
  sort={bianyuanfuzhi},
  description={把每个变元映到~$\Domain M$ 中一个元素的\gls{function}
    （见\olref[fol][syn][sat]{sec}）} }

\newglossaryentry{$x$-variant} {
  name=$x$-变体,
  sort={xbianti},
  description={两个\glspl{variable assignment}是 $x$-变体（$s \sim_x s'$），
    如果它们至多只在对~$x$ 的指派上不同（见\olref[fol][syn][sat]{sec}）} }

\newglossaryentry{valid} {
  name=有效,
  sort={youxiao},
  symbol = {\ensuremath{\Entails !A}},
  description={句子 $!A$ 是\emph{有效的}，当且仅当对每个\gls{structure}~$\Struct M$
    都有 $\Sat{M}{!A}$（见\olref[fol][syn][sem]{sec}）} }

\newglossaryentry{entailment} {
  name=语义后承,
  sort={yuyihoucheng},
  symbol = {\ensuremath{\Gamma \Entails !A}},
  description={句子集~$\Gamma$ 语义后承句子~$!A$，当且仅当对每个满足
    $\Sat{M}{\Gamma}$ 的\gls{structure}~$\Struct M$，都有 $\Sat{M}{!A}$
    （见\olref[fol][syn][sem]{sec}）} }

\newglossaryentry{satisfiable} {
  name=可满足,
  sort={kemanzu},
  description={句子集~$\Gamma$ 是可满足的，如果存在某个\gls{structure}~$\Struct M$
    使 $\Sat{M}{\Gamma}$；否则它是不可满足的（见\olref[fol][syn][sem]{sec}）} }

\newglossaryentry{cs} {
  name={由闭项覆盖},
  sort={youbixiangfugai},
  description={一个\gls{structure}，其论域中的每个元素都是某个闭项的值
    （见\olref[fol][syn][str]{sec}）} }

\newglossaryentry{subformula} {
  name={子公式},
  sort={zigongshi},
  description={公式中本身也是公式的一部分（见\olref[fol][syn][sbf]{sec}）} }

\newglossaryentry{free for} {
  name=可自由代入,
  sort={keziyoudairu},
  description={项~$t$ 对 $x$ 在 $!A$ 中可自由代入，如果~$x$ 在 $!A$ 中的\gls{free}
    出现都不处于任何约束~$t$ 中变元的量词辖域内（见\olref[fol][syn][sub]{sec}）} }

\newglossaryentry{church-turing thesis} {
  name={Church--Turing 论题},
  sort={churchturinglunti},
  description={断言任何能通过能行过程计算的东西都是图灵可计算的
    （见\olref[tur][mac][ctt]{sec}）} }

\newglossaryentry{completeness} {
  name=完备性,
  sort={wanbeixing},
  description={!!a{derivation}系统的性质：如果只要 $\Gamma$ 语义后承 $!A$，就也
    存在一个确立 $\Gamma \Proves !A$ 的推导，则该系统完备；等价地，当且仅当每个
    \gls{consistent}的句子集都是\gls{satisfiable}的
    （见\olref[fol][com][int]{sec}）} }

\newglossaryentry{formula} {
  name={公式},
  sort={gongshi},
  description={一阶语言~$\Lang L$ 中表达关系或性质、或者为真或为假的表达式
    （见\olref[fol][syn][frm]{sec}）} }

\newglossaryentry{structure} {
  name={结构},
  sort={jiegou},
  symbol = {\ensuremath{\Struct{M}}},
  description={一阶语言的一种解释，由一个\gls{sdomain}以及对该语言的常元符号、
    谓词符号与函数符号的指派组成（见\olref[fol][syn][str]{sec}）} }

\newglossaryentry{sdomain} {
  name = {论域（结构的）},
  text = {论域},
  sort = {lunyujiegou},
  symbol = {\ensuremath{\Domain{M}}},
  description = {\gls{structure}从中选取指派对象以及变元值的非空集合
    （见\olref[fol][syn][str]{sec}）}}

\newglossaryentry{halting problem} {
  name=停机问题,
  sort={tingjiwenti},
  description={（对任意 $e$、$n$）判定图灵机~$M_e$ 对由~$n$ 笔组成的输入是否停机
    的问题（见\olref[tur][und][hal]{sec}）} }

\newglossaryentry{bound} {
  name=受约束,
  sort={shouyueshu},
  description={变元在使用同一变元的量词辖域内的出现
    （见\olref[fol][syn][fvs]{sec}）}
}

\newglossaryentry{free} {
  name=自由,
  sort={ziyou},
  description={并非\gls{bound}的变元出现（见\olref[fol][syn][fvs]{sec}）}
}

\newglossaryentry{compactness theorem} {
  name = {紧致性定理},
  sort = {jinzhixingdingli},
  description = {断言每个\gls{finitely satisfiable}的句子集都是可满足的
    （见\olref[fol][com][com]{sec}）}}

\newglossaryentry{ls}{
  name = {勒文海姆--斯科伦定理},
  sort = {lewenhaimusikelundingli},
  description = {断言每个可满足的句子集都有一个可枚举模型
    （见\olref[fol][com][dls]{sec}）}}

\newglossaryentry{Church-Turing Theorem}{
  name = {Church--Turing 定理},
  sort = {churchturingdingli},
  description = {断言不存在能够判定给定的一阶逻辑句子是否\gls{valid}的图灵机
    （见\olref[tur][und][uns]{sec}）}}

\newglossaryentry{decision problem}{
  name = {判定问题},
  sort = {pandingwenti},
  description = {判定给定的一阶逻辑句子是否\gls{valid}的问题（见 \gls{Church-Turing
    Theorem}）}}

\newglossaryentry{completeness-theorem}{
  name = {完备性定理},
  sort = {wanbeixingdingli},
  description = {断言一阶逻辑是完备的：每个\gls{consistent}的句子集都是
    \gls{satisfiable}的}}
'''

README = r'''# 集合、逻辑、计算

《集合、逻辑、计算》是 Richard Zach 所著元逻辑导论教科书
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ 的简体中文
译本。内容涵盖朴素集合论、一阶逻辑、相继式演算与自然演绎、完备性定理、紧致性
定理与勒文海姆--斯科伦定理、图灵机，以及停机问题与一阶逻辑的不可判定性。本书
面向具备一定形式逻辑基础的本科生，例如修习过
_[forall x](https://forallx.openlogicproject.org)_ 类似课程的学生。

本译文由人工智能完成，未经人工审校。本书的前言、各章小结与术语表由 Gemini 4
Neon（Google，极高努力度，extra high effort）翻译；各章正文取自[《开放逻辑
文本》简体中文译本](../../README.md)（KokunoYumeto 译丛），翻译各章所用的
模型见其 README。

本目录仅包含本书自有的 LaTeX 文件与插图。其余内容位于
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ 及其
简体中文译本中。

编译方法：

- 从 [GitHub](https://github.com/OpenLogicProject/OpenLogic/) 下载 _Open
  Logic Text_，并将[照片](https://github.com/OpenLogicProject/photos)放入
  `assets/photos`，将[肖像](https://github.com/OpenLogicProject/portraits)
  放入 `assets/portraits`。
- 将简体中文译本克隆到该副本的 `locale/zh`。
- 在 `locale/zh/textbooks/sets-logic-computation/` 中运行
  `latexmk -r ../../latexmkrc slc-screen.tex`，或直接运行 `make`。需要较新的
  TeX 发行版，包括 XeLaTeX、xeCJK 与 latexmk。

使用 git：
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-zh-hans-cn.git zh
cd zh/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` 生成适合屏幕阅读的彩色版（`slc-screen-zh.pdf`），
`slc-print.tex` 生成适合打印的黑白版（`slc-print-zh.pdf`）。两者均加载包含
全书内容的 `slc.tex`，该文件再引入 `locale/zh/content/` 中的译文。

[![知识共享许可协议](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)

[Richard Zach](https://richardzach.org/) 所著
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ 依[知识共享
署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
发布；本译本亦依同一许可协议发布。封面与章节插图中的肖像由 Matthew Leadbeater
创作，依 CC BY-NC 4.0 许可协议使用；照片另有各自的使用条件，见书末的图片来源。

---
title: '集合、逻辑、计算：元逻辑开放导论'
lang: zh-Hans
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zach 所著元逻辑开放教科书 Sets, Logic, Computation 的简体中文人工智能译本：涵盖一阶逻辑的证明论与模型论、完备性定理、图灵机可计算性以及一阶逻辑的不可判定性
---
'''

RELNOTE = r'''简体中文完整版与教科书，基于修订号 [`{SHORT}`]({URL}) 排版生成，采用 OpenLogic 译本的目录结构。

- 《集合、逻辑、计算》（Richard Zach 所著 *Sets, Logic, Computation* 的译本）：`slc-screen-{ID}.pdf`（屏幕版）、`slc-print-{ID}.pdf` 与 `slc-print-cover-{ID}.pdf`（打印版）
- 完整版：`open-logic-complete-{ID}.pdf`

本版新增内容：位于 `textbooks/sets-logic-computation` 的教科书，包含已译出的前言、各章小结与术语表；各章正文采用本译本的对应章节。

原文由 [Open Logic Project](https://openlogicproject.org/) 及其贡献者撰写。翻译与排版均由人工智能完成，未经人工审校：教科书自身的前言、各章小结与术语表由 Gemini 4 Neon（Google，极高努力度，extra high effort）翻译；各章正文由 [README](https://github.com/KokunoYumeto/open-logic-zh-hans-cn#致谢与许可) 中列出的模型翻译。许可协议：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)；照片另有各自的使用条件，见各卷书末的图片来源。
'''

# Suspected slips in Richard Zach's English texts, kept faithful in the translation
# (formulas, references, and substantive slips unchanged; purely English grammar slips
# translated by their evident meaning)
NOTES = [
    r"preface: 'Meta-logic' (line 9) is hyphenated once, whereas 'Metalogic'/'metalogic' is unhyphenated elsewhere.",
    r"preface: 'Logic and metalogic is historically connected' (plural subject: 'are').",
    r"preface: 'link these two characterization' ('characterizations').",
    r"preface: 'to find a more ingenious methods' ('a more ingenious method' or 'more ingenious methods').",
    r"preface: 'Graham Leach-Krouses's' (surname is Leach-Krouse: 'Leach-Krouse's').",
    r"summary-1: 'every element of~$X$ is an element of~$Y$' where $A$ and $B$ are meant; kept as $X$ and $Y$.",
    r"summary-2: 'we can consider $R$ as the sets of pairs' ('the set of pairs'); 'certain features which makes them' ('make'); extra full stop after closing parenthesis '(Generally, a relation with this property is \emph{connected}).'.",
    r"summary-3: 'the notion of a \emph{partial functions}' ('a partial function').",
    r"summary-4: 'the sets of pairs of elements of countably infinite sets is also countable' ('the set ... is'); 'If this is possible, than' ('then').",
    r"summary-6: 'Function and constant symbols take a specified number of arguments': constant symbols take no arguments (function and predicate symbols are meant); kept as written.",
    r"summary-7: 'relation symbols by relation on the domain' ('relations'; called 'predicate symbols' elsewhere); 'is \emph{entailed} by set of sentences' ('by a set of sentences').",
    r"summary-8: '$\Gamma$ is \emph{axiomatized} by~$\Delta$ is $\Gamma$ consists of' ('if $\Gamma$ consists of'); 'to (almost) prove every mathematical theorem' (parallel to 'express (almost) every mathematical claim', probably 'prove (almost) every mathematical theorem').",
    r"summary-10: '\RightR{\Exchange}' is outside '$...$', unlike '$\RightR{\lif}$' in the preceding sentence; kept as written.",
    r"summary-11: 'consists of a tree formulas' ('a tree of formulas'); 'any occurrences of~$!A$ as assumptions ... may be discharged, and is given a label' ('are given').",
    r"summary-12: introduces the structure as '$\Struct{M}$', then writes '$\Sat{M(\Gamma^*)}{!A}$' and '$\Sat{M(\Gamma^*)}{\Gamma}$' without naming $\Struct{M(\Gamma^*)}$ first; formulas kept.",
    r"summary-14: 'on the Tape of a Turing machine' ('tape'); 'a function $\Nat \to \Nat$' is later referred to as $f$ ($f(n)$) without having been named; kept.",
    r"summary-15: the two questions 'can $X$ be accomplished using Turing machines.' and 'is there a Turing machine that can decide if a given sentence is valid or not.' end with a period instead of a question mark.",
    r"glossary inverse: '$f^-1(y) =$' lacks braces around '-1' ($f^{-1}(y)$ is meant) and ends the formula with '='; '$f^-1(y)$' kept.",
    r"glossary graph: cites \olref[sfr][fun][rel]{sec} with '$f\colon A \pto B$' (partial function), whereas the graph of a partial function is defined in sfr/fun/par; reference kept.",
    r"glossary enumeration: 'a surjective function $f\colon \Nat \to A$', whereas the cited section sfr/siz/enm and summary-4 define enumeration with $\PosInt$ (equivalence with $\Nat$ is a corollary in sfr/siz/enm); formula kept.",
    r"glossary irreflexive, asymmetric: both cite \olref[sfr][rel][ord]{sec}, whereas their definitions are in sfr/rel/prp; references kept.",
    r"glossary connected: 'if for all $x, y\in A$ with $x \neq y$, then either $Rxy$ or~$Ryx$' (mixed 'if ... then').",
    r"glossary derivability (sequent calculus): '$\Gamma_0 \subseteq \Gamma$ is a finite sequence of sentences in~$\Gamma$' calls a subset a sequence (the cited section fol/seq/ptn distinguishes a finite subset $\Gamma_0$ and a sequence $\Gamma_0'$ of its sentences); kept.",
    r"glossary eigenvariable: cites fol/seq/rul and fol/ntd/rul, whereas eigenvariables are defined in fol/seq/qrl and fol/ntd/qrl; references kept.",
    r"glossary sentence: 'no \gls{free} variable. (see \olref[fol][syn][fvs]{sec})' has a period before the parenthetical reference; kept.",
    r"glossary cs (covered): cites \olref[fol][syn][str]{sec}, whereas covered structures are defined in fol/syn/cov; reference kept.",
]
