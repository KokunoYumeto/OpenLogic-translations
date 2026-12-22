# Kümeler, Mantık, Hesaplama: Richard Zach'ın ders kitabının kendi Türkçe metinleri
# (yapay zekâ çevirisi: Gemini 4 Neon, Google, ekstra yüksek çaba düzeyinde)

LANGCODE = 'tr'
SUMMARY = 'Özet'
APPENDICES = 'Ekler'
FIG = 'Şek.'
GLOSSARY = 'Sözlük'
TITLE = 'Kümeler, Mantık, Hesaplama'
TITLE_SHORT = r'Kümeler, Mantık\rlap{,}\\ Hesaplama'
SUBTITLE = 'Metamantığa Açık Bir Giriş'
VERSION = ('Sonbahar 2025', 'F25')  # 22 Dec 2026, fork 1: his season translated, as in the other books and Pedro Lima's Portuguese
KEYWORDS = ['metamantık', 'birinci dereceden mantık', 'küme kuramı', 'Turing makineleri']
REMIXED = r'Yeniden düzenleyen: \OLPauthor'
AILINE = 'Yapay zekâ çevirisi (KokunoYumeto koleksiyonu)'
AICOLOPHON = ('Türkçe çeviri yapay zekâ tarafından yapılmış olup bir insan tarafından gözden geçirilmemiştir '
              '(KokunoYumeto koleksiyonu). Bu kitabın önsözü, bölüm özetleri ve sözlüğü Gemini 4 Neon '
              '(Google) tarafından ekstra yüksek çaba düzeyinde çevrilmiştir; bölümleri çeviren modeller '
              'çevirinin README dosyasında belirtilmektedir.')
TOKENS = ''
README_LINE = ('**Ders kitabı:** _[Kümeler, Mantık, Hesaplama](textbooks/sets-logic-computation)_, Richard Zach\'ın _Sets, Logic, Computation_ kitabının çevirisi: '
  '[ekran sürümü (PDF)](https://github.com/KokunoYumeto/OpenLogic-tr/releases/latest/download/slc-screen-tr.pdf), '
  '[baskı sürümü (PDF)](https://github.com/KokunoYumeto/OpenLogic-tr/releases/latest/download/slc-print-tr.pdf), '
  '[kapak (PDF)](https://github.com/KokunoYumeto/OpenLogic-tr/releases/latest/download/slc-print-cover-tr.pdf).')

PREFACE = r'''\chapter{Önsöz}

Bu kitap, özellikle bilgisayar bilimi ve felsefe öğrencilerini hedefleyen
bir metamantık girişidir. ``Metamantık'' adını, mantığın kendisini inceleyen
disiplin olmasından alır. Asıl anlamıyla mantık geçerli çıkarım ilkeleriyle
ilgilenir; simgesel ya da biçimsel biçimi ise bu ilkeleri önerme mantığı ve
birinci dereceden mantık dilleri gibi biçimsel diller kullanarak sunar.
Metamantık bu dillerin ve onları kullanan doğru çıkarım ilkelerinin
özelliklerini araştırır. Bu biçimsel dillerin ifadelerine nasıl kesin bir
anlam verileceği, geçerli çıkarım ilkelerinin nasıl gerekçelendirileceği ve
hesaplama özellikleri de dâhil olmak üzere çeşitli !!{derivation}
sistemlerinin hangi özelliklere sahip olduğu gibi konuları inceler. Bu
sorular kendi başlarına önemli ve ilginçtir; çünkü incelenen diller ve
!!{derivation} sistemleri pek çok farklı alanda---özellikle matematik,
felsefe, bilgisayar bilimi ve dilbilimde---uygulanır; ayrıca genel olarak
biçimsel sistemlerin nasıl inceleneceğine de örnek oluştururlar. Burada
incelediğimiz mantık dilleri insanların ilgilendiği tek diller değildir.
Örneğin dilbilimciler ve filozoflar önerme mantığı ile birinci dereceden
mantığın dillerinden çok daha karmaşık dillerle ilgilenir; bilgisayar
bilimcileri ise programlama dilleri gibi bambaşka dil \emph{türleriyle}
ilgilenir. Ele aldığımız yöntemler---biçimsel dillere nasıl semantik
verileceği, biçimsel diller hakkında sonuçların nasıl ispatlanacağı,
biçimsel dillerin özelliklerinin nasıl araştırılacağı---bu durumlarda da
uygulanabilir.

Her disiplin gibi metamantığın da hem bir sonuçlar ya da olgular bütünü hem
de bir yöntemler ve teknikler dağarcığı vardır ve bu metin her ikisini de
kapsar. Pek çok öğrencinin ele aldığımız sonuçların tamamını bu dersin
dışında bilmesi gerekmeyecektir; ancak bu sonuçları ortaya koymak için
kullandığımız yöntemlere gereksinim duyacak ve bunları kullanacaklardır.
Örneğin Löwenheim--Skolem teoremi bilgisayar biliminde sık karşımıza çıkmaz,
ama onu ispatlamak için kullandığımız yöntemler çıkar. Öte yandan ele
aldığımız sonuçların birçoğu, örneğin bilim felsefesi ve metafizikteki
belirli tartışmalarla ilgilidir. Felsefe öğrencilerinin bu dersin dışında bu
sonuçları ispatlayabilmeleri gerekmeyebilir; ancak sonuçların ne söylediğini
anlamaları gerekir---ve bu sonuçları gerçekten \emph{anlamak}, ancak onları
ortaya koymak için gereken tanımlar ve ispatlar üzerine derinlemesine
düşünmekle mümkündür. Bu metinde ele alınan sonuçların ve yöntemlerin
bilgisayar bilimi ve felsefe öğrencileri için önerilen---hatta bazı
durumlarda zorunlu tutulan---çalışma konuları olmasının nedenleri kısmen
bunlardır.

Malzeme üç kısma ayrılmıştır. \Olref[sfr][][]{part} küme kuramını ele alır.
Mantık ve metamantık tarihsel olarak ``matematiğin temelleri'' denen alanla
çok yakından bağlantılıdır. Matematiğin temelleri; tam sayılar, rasyonel ve
gerçel sayılar, fonksiyonlar, uzaylar vb. matematiksel nesnelerin nihai
olarak nasıl anlaşılması gerektiğiyle ilgilenir. Küme kuramı buna bir yanıt
sunar (başka yanıtlar da vardır) ve bu yüzden küme kuramı ile mantık uzun
zamandır yan yana incelenmektedir. Kümeler, bağıntılar ve fonksiyonlar aynı
zamanda yalnızca matematikte değil, bilgisayar biliminde ve felsefenin daha
teknik köşelerinde de her türlü biçimsel araştırmada her yerdedir. Elbette
mantığın semantiği ve ispat kuramı ile hesaplanabilirliğin temelleri
hakkındaki sonuçları formülleştirmek ve ispatlamak için bunu yapabileceğimiz
bir terminolojiye sahip olmak zorunludur. Örneğin ifadeler kümelerinden,
mantıksal sonuç ve ispatlanabilirlik bağıntılarından, yüklem simgelerinin
yorumlarından (ki bunlar bağıntı çıkar), hesaplanabilir fonksiyonlardan ve
bunlar arasındaki çeşitli bağıntılar ile bunları kullanan kuruluşlardan söz
edeceğiz. Bunlar için kısa simgelere sahip olmak ve kümelerin, bağıntıların
ve fonksiyonların genel özellikleri üzerine derinlemesine düşünmek yararlı
olacaktır. Matematiksel düşünmeye ve matematiksel ispatlar kurmaya alışkın
değilseniz, küme kuramı üzerine olan ilk kısmı bir alıştırma alanı olarak
düşünün: bütün temel tanımlar verilecek ve bunları kullanarak giderek daha
karmaşık ispatlar yapacağız. Özellikle ilk kısımda bu ispatları
anlamanın---ve bunları kendiniz bulup formülleştirebilmenin---sonuçları
anlamaktan belki de daha önemli olduğunu unutmayın. Matematiksel düşünme
sizin için yeniyse, örnekler ve alıştırmalar üzerinde derinlemesine
düşünmeniz önemlidir.

Yine de ilk kısımda önemli bir sonucu ortaya koyacağız. Bu sonuç---Cantor
teoremi---bilimlerin herhangi bir alanında bulunabilecek en çarpıcı kavramsal
çözümleme örneklerinden birine, yani Cantor'un sonsuzluk çözümlemesine
dayanır. Sonsuzluk yüzyıllar boyunca hem matematikçileri hem de filozofları
şaşırtmıştır. Cantor'a kadar hiç kimse bunun hakkında doğru biçimde nasıl
düşüneceğini bilmiyordu. Pek çok kişi bunu düşünmenin kendisini bile bir
hata sayıyor, sonsuz bir topluluk kavramının kendi içinde tutarsız olduğuna
inanıyordu. Cantor sonsuzluğu tutarlı bir biçimde üzerinde çalışabileceğimiz
bir konuya dönüştürdü ve sonsuz topluluklar---ve sonsuz toplulukların
büyüklüklerini ölçebileceğimiz sonsuz sayılar---hakkında eksiksiz bir kuram
geliştirdi. Farklı sonsuzluk düzeyleri olduğunu gösterdi. Bu ``sonlu ötesi''
sayılar kuramı güzel ve inceliklidir; bu kuramda çok fazla ilerlemeyeceğiz,
ama farklı sonsuzluk düzeyleri olduğunu, özellikle de ``sayılabilir'' ve
``sayılamaz'' sonsuzluk düzeylerinin bulunduğunu gösterebileceğiz. Bu
sonucun önemli uygulamaları vardır; ama aynı zamanda kendine saygısı olan
her matematikçinin, bilgisayar bilimcisinin ve filozofun bilmesi gereken
türden bir sonuçtur.

\Olref[fol][][]{part} içinde birinci dereceden mantığa geçeriz. Birinci
dereceden mantığın dilini ve semantiğini, yani birinci dereceden yapıların
ne olduğunu ve birinci dereceden mantığın bir tümcesinin bir yapıda ne zaman
doğru olduğunu tanımlayacağız. Bu, iki önemli şey yapmamızı sağlayacaktır:
(1)~Bir tümcenin bir başkasının mantıksal sonucu ne zaman olduğunu
matematiksel kesinlikle tanımlayabiliriz. (2)~Birinci dereceden bir yapıyı
oluşturan bağıntıların, o yapıda doğru olan tümceler tarafından nasıl
betimlendiğini---karakterize edildiğini---de ele alabiliriz. Bu özellikle
bizi, birinci dereceden dillerin tümcelerinin belirli türden yapıları
karakterize etmek için kullanıldığı aksiyomatik yöntemin tartışılmasına
götürür. Ardından ispat kuramıyla ilgilenecek ve 1930'larda Gerhard Gentzen
tarafından tanımlandığı biçimiyle sekant hesabının ve doğal tümdengelimin
özgün sürümlerini inceleyeceğiz. (Eğitmeniniz yalnızca birini işlemeyi
seçebilir; bu durumda ``!!{derivation}s'' ve ``!!{derivability}''
göndermelerinin her biri onun seçtiği sistemi ifade edecektir.) Semantik
sonuç kavramı ile sözdizimsel !!{derivability} kavramı, bir tümcenin başka
tümcelerden çıkması düşüncesini kesinleştirmenin iki tümüyle farklı yolunu
verir. Sağlamlık ve tamlık teoremleri bu iki karakterizasyonu birbirine
bağlar. Özellikle, bir tümcenin başka tümcelerin semantik sonucu olduğu her
durumda onlardan !!{derivable} olduğunu da ifade eden Gödel'in tamlık
teoremini ispatlayacağız. Eşdeğer bir ifade şudur: bir tümceler topluluğu
tutarlıysa---yani onlardan çelişkili hiçbir şey ispatlanamıyorsa---hepsini
doğru kılan bir yapı vardır.

Tamlık teoreminin ikinci ifadesi belki de daha şaşırtıcıdır. Gödel'in bu
sonucu ispatladığı sıralarda (1929'da), Alman matematikçi David Hilbert
tutarlılığın (yani çelişkiden arınmış olmanın) matematiksel varoluş için
gereken tek şey olduğu görüşünü savunmasıyla tanınıyordu. Başka bir deyişle,
bir matematikçi bir yapıyı ya da yapılar sınıfını tutarlı biçimde
betimleyebildiğinde, bu tür yapıların varlığına inanmaya hakkı olmalıdır. O
dönemde pek çok kişi bu düşünceyi saçma bulmuştu: bir yapıyı kendinizle
çelişmeden betimleyebilmenizden, böyle bir yapının gerçekten var olduğu
elbette çıkmazdı. Ne var ki Gödel'in tamlık teoreminin söylediği tam olarak
budur. Bu paradoksal---ve kesinlikle felsefi bakımdan merak uyandıran---yönüne
ek olarak, tamlık teoreminin verilen tümceleri doğru kılan yapıların varlığı
hakkında daha başka sonuçlar ispatlamamızı sağlayan iki önemli uygulaması da
vardır. Bunlar tıkızlık ve Löwenheim--Skolem teoremleridir.

\Olref[tur][][]{part} içinde mantığı hesaplanabilirlikle ilişkilendiririz.
Burada da tarihsel bir bağlantı vardır: David Hilbert, verilen bir mantık
tümcesinin bir ispatı olup olmadığına karar verecek mekanik bir yöntem
bulmayı mantığın temel bir problemi olarak ortaya koymuştu. Böyle bir yöntem
elbette önerme mantığı için vardır: tüm doğruluk tablolarını denetlemek
yeterlidir ve bunlardan yalnızca sonlu sayıda olduğu için yöntem sonunda
doğru bir yanıt verir. Birinci dereceden mantık için bu kadar doğrudan bir
yöntem mümkün değildir; çünkü olası yapıların sayısı sonsuzdur (ve yapıların
kendileri de sonsuz olabilir). Mantıkçılar yıllarca daha ustaca yöntemler
bulmak için çalıştılar. Sonunda Alonzo Church ve Alan Turing böyle bir
yöntemin bulunmadığını ortaya koydular. Bunu yapabilmek için önce genel
olarak mekanik bir yöntemin ne olduğuna ilişkin kesin bir tanım vermek
gerekti. Bir karar yordamı önerilmiş olsaydı, büyük olasılıkla etkili bir
yöntem olarak kabul edilirdi. Etkili bir yöntemin var olmadığını ispatlamak
için ise önce ``etkili yöntem''i tanımlamak ve bu tanım temelinde bir
olanaksızlık ispatı vermek gerekir. Turing'in yaptığı da budur: mekanik bir
yordamın ilkece yapabileceklerinin matematiksel bir modeli olarak Turing
makinesi\footnote{Turing elbette buna kendisi bu adı vermemiştir.}
düşüncesini önerdi. Bu, biçimsel olmayan bir kavramın matematiksel aygıtlar
kullanılarak yapılan bir başka \emph{kavramsal çözümleme} örneğidir ve
bilgisayar bilimi için belki de Cantor'un sonsuzluk çözümlemesinin matematik
için taşıdığı ölçüde önem taşır. Son büyük girişimimiz iki olanaksızlık
teoreminin ispatı olacaktır: ``durma problemi'' diye adlandırılan problemin
Turing makineleriyle çözülemeyeceğini ve son olarak Hilbert'in (mantık için)
``karar problemi''nin de çözülemeyeceğini göstereceğiz.

Bu metin, matematiksel tanımları ele almamız ve sonuçlarımızı matematiksel
olarak ispatlamamız anlamında matematikseldir. Ancak kapsamlı bir matematik
ön bilgisine gereksinim duymanız anlamında matematiksel değildir. Bu
metindeki hiçbir şey cebir, trigonometri ya da analiz bilgisi gerektirmez.
Matematiğin işleyiş biçimine dair herhangi bir aşinalık gerektirmemek için
de özel bir çaba gösterdik: aslında amaçlardan biri, sonuçlarımızı anlamak
ve ispatlamak için gereken akıl yürütme türlerini ve ispat becerilerini
\emph{geliştirmektir}. Metnin düzeni tek bir nedenden dolayı matematiksel
uzlaşımları izler: bu uzlaşımlar açıklık ve kesinlik özellikle önemli olduğu
için geliştirilmiştir; dolayısıyla örneğin bir şeyin bir argümanın sonucu
olarak mı ileri sürüldüğünü, başka bir şey için gerekçe olarak mı
sunulduğunu, yoksa yeni bir sözcük dağarcığı mı tanıttığını bilmek son
derece önemlidir. Bu nedenle matematiksel uzlaşımları izliyor ve yeni
terminoloji ya da simgeler tanıtmak için kullanılan parçaları ``tanım''; bir
sonucu ya da bulguyu kaydettiğimiz parçaları ise ``teorem'', ``önerme'',
``lemma'' ya da ``sonuç'' olarak etiketliyoruz. Bu uzlaşımların dışında,
ilk mantık dersinden aşina olabileceğiniz mantıksal ispat yöntemlerini
kullanacak ve sonuçları ispatlamak için \emph{tümevarım} yönteminden de
geniş ölçüde yararlanacağız. Eklerin iki bölümü bu ispat yöntemlerine
ayrılmıştır.

\paragraph{Eğitmenler için notlar} Bu kitaptaki malzeme, bir dönemlik ikinci
bir biçimsel mantık dersi için uygundur. Bu kitaptaki kadar ayrıntıya
girmesem de, ben bunu Calgary Üniversitesi'nde verilen Logic~II dersinde 12
haftada işliyorum. Örneğin genellikle yalnızca doğal tümdengelimden söz
ediyor ve özdeşlik için ayrıntılı tamlık ispatlarını dışarıda bırakıyorum.
Öğrenciler, genellikle Fitch biçiminde olması dışında aynı doğal tümdengelim
kurallarını kullanan
\emph{\href{https://forallx.openlogicproject.org}{forall x: Calgary}} ile
okutulan Logic~I dersini almış olurlar.

Bu kitabın en güncel sürümü PDF olarak
\href{https://slc.openlogicproject.org}{slc.openlogicproject.org} adresinde
bulunabilir, ancak sık sık değişmektedir. CC BY lisansı size kitabı kendiniz
indirip dağıtma hakkı verir. Kitabı kullandığınız dönem boyunca tüm
öğrencilerinizin kitabın aynı sürümüne sahip olmasını sağlamak için bunu
yapmalısınız: öğrencilerinize yalnızca bağlantıyı vermek yerine kullanmaya
karar verdiğiniz PDF'yi öğrenme yönetim sisteminize (LMS) yükleyin.
PDF'leri kitabevinize bastırmakta da özgürsünüz; ancak bazı kitabevleri
Amazon'da bulunan karton kapaklı kitapları satın alıp stoklayabilecektir.

Birinci dereceden mantığın sözdizimi, semantiği ve ispat sistemleri, Graham
Leach-Krouse'un ücretsiz, çevrim içi mantık öğretim yazılımı uygulaması
\emph{Carnap} (\href{https://carnap.io}{carnap.io}) tarafından
desteklenmektedir. Bu uygulama, doğal tümdengelim ve sekant hesabı
!!{derivation}s{}i, basit kuramlar için yapılar verme ve simgeleştirme
alıştırmaları gibi alıştırmaların teslim edilmesine ve otomatik olarak
notlandırılmasına olanak tanır. Ayrıca \olref[tur][][]{part} içindeki
malzemeyi örneklendirmek için kullanılabilecek bir Turing makinesi
simülatörü de
\href{https://turing.openlogicproject.org}{turing.openlogicproject.org}
adresinde bulunmaktadır. Oradaki örnekler simülatörde önceden yüklenmiş
olarak hazırdır.
'''

SUMMARIES = {
1: r'''Bir \emph{küme}, kümenin elemanları olan nesnelerden oluşan bir
topluluktur. $x$,~$A$'nın bir elemanıysa $x \in A$ yazarız. Kümeler
\emph{kaplamsal}dır---elemanları tarafından tümüyle belirlenirler. Kümeler,
elemanları açıkça \emph{listeleyerek} veya elemanların paylaştığı bir
özelliği vererek (\emph{soyutlama}) belirtilir. Kaplamsallık, bir kümenin
elemanlarını listeleme ya da belirtme sırasının veya biçiminin önemli
olmadığı anlamına gelir. $A$ ve~$B$'nin aynı küme olduğunu ($A = B$)
ispatlamak için,~$X$'in her elemanının~$Y$'nin bir elemanı olduğunu ve bunun
tersinin de geçerli olduğunu ispatlamak gerekir.

Önemli kümeler arasında doğal ($\Nat$), tam ($\Int$), rasyonel ($\Rat$) ve
gerçel ($\Real$) sayılar bulunur; ayrıca nesnelerden oluşan \emph{dizgiler}
($X^*$) ve sonsuz \emph{diziler} ($X^\omega$) de önemli kümelerdir. $A$'nın
her elemanı aynı zamanda~$B$'nin de bir elemanıysa,~$A$, $B$'nin bir
\emph{alt kümesidir}, $A \subseteq B$. Bir~$B$ kümesinin bütün alt
kümelerinin topluluğu da kendi başına bir kümedir: $B$'nin \emph{kuvvet
kümesi}~$\Pow{B}$. Kümelerin \emph{birleşimini}~$A \cup B$ ve
\emph{kesişimini}~$A \cap B$ oluşturabiliriz. Bir \emph{sıralı ikili}
$\tuple{x, y}$, $x$ ve~$y$ olmak üzere iki nesneden, ancak tam o belirli sırada
oluşur. $\tuple{x, y}$ ve $\tuple{y, x}$ ikilileri farklı ikililerdir
($x = y$ olmadığı sürece). $x \in A$ ve $y \in B$ koşulunu sağlayan bütün
$\tuple{x, y}$ ikililerinin kümesine $A$ ile $B$'nin \emph{Kartezyen
çarpımı}~$A \times B$ denir. $A \times A$ yerine $A^2$ yazarız; dolayısıyla
örneğin $\Nat^2$ doğal sayı ikililerinin kümesidir.
''',
2: r'''Bir~$A$ kümesi üzerindeki bir \emph{bağıntı}~$R$,~$A$'nın elemanlarını
ilişkilendirmenin bir yoludur. Bağıntı $x$ ile~$y$ arasında
\emph{geçerliyse} $Rxy$ yazarız. Biçimsel olarak $R$'yi,~$Rxy$ koşulunu
sağlayan $\tuple{x,y} \in A^2$ ikililerinin kümesi olarak düşünebiliriz.
Küçük olmak, büyük olmak, eşit olmak, kalansız bölmek, aynı uzunlukta olmak,
alt kümesi olmak ve aynı büyüklükte olmak (sayı, dizgi ya da küme kümeleri
üzerinde) önemli bağıntı örnekleridir. \emph{Çizgeler}, bağıntıları görsel
olarak göstermenin genel bir yoludur. Ancak bir çizge aynı zamanda, altında
yatan \emph{köşeler} kümesiyle birlikte bir ikili bağıntı (\emph{kenar}
bağıntısı) olarak da görülebilir.

Bazı bağıntılar, onları özellikle ilginç ya da yararlı kılan belirli
özellikleri paylaşır. Bir~$R$ bağıntısı, her şey kendisiyle $R$-bağıntılıysa
\emph{yansımalı}; herhangi $x$ ve $y$ için $Rxy$ ile birlikte $Ryx$ de
geçerliyse \emph{simetrik}; ve $Rxy$ ile $Ryz$ birlikte~$Rxz$'yi güvence
altına alıyorsa \emph{geçişli}dir. Bu üç özelliğin hepsine sahip bağıntılar
\emph{denklik bağıntıları}dır. Bir bağıntı, $Rxy$ ve $Ryx$ birlikte~$x=y$'yi
güvence altına alıyorsa \emph{ters simetrik}tir. \emph{Kısmi sıralamalar},
yansımalı, ters simetrik ve geçişli olan bağıntılardır. Bir \emph{doğrusal
sıralama}, herhangi $x$ ve~$y$ için ya $Rxy$, ya $x=y$ ya da $Ryx$ koşulunu
sağlayan herhangi bir kısmi sıralamadır. (Genel olarak bu özelliğe sahip bir
bağıntı \emph{bağlantılı}dır.)

Bağıntılar (ikililerden oluşan) kümeler olduğundan, üzerlerinde küme
işlemleri yapılabilir (örneğin bağıntıların birleşimini ve kesişimini
oluşturabiliriz). Ayrıca onları art arda zincirleyebiliriz (\emph{bağıntı
bileşkesi}~$R \mid S$). $R$'nin kendisiyle bağıntı bileşkesini keyfî sayıda
oluşturursak~$R$'nin \emph{geçişli kapanışını}~$R^+$ elde ederiz.
''',
3: r'''Bir \emph{fonksiyon}~$f\colon A \to B$, \emph{tanım kümesi}~$A$'nın her
elemanını \emph{değer kümesi}~$B$'nin tek bir elemanına eşler. $x \in A$ ise,
$f$'nin $x$'i eşlediği $y$'ye,~$f$'nin $x$~\emph{argümanı}ndaki
\emph{değeri}~$f(x)$ deriz. $A$ bir ikililer kümesiyse,~$f$ fonksiyonunu iki
argüman alıyor gibi düşünebiliriz. $f$'nin \emph{görüntü kümesi}~$\ran{f}$,
$B$'nin,~$f$'nin bütün değerlerinden oluşan alt kümesidir.

$\ran{f} = B$ ise $f$'ye \emph{örten} denir. $f(x)$ değeri, $f$'nin $x$'i
birden fazla değil yalnızca bir $f(x)$'e eşlemesi anlamında tektir. $f(x)$
ayrıca iki farklı argümanın aynı değere eşlenmemesi anlamında da tekse,
$f$'ye \emph{bire bir} denir. Hem bire bir hem de örten olan fonksiyonlara
\emph{bire bir örten} denir.

Bire bir örten fonksiyonların tek bir \emph{ters fonksiyonu}~$f^{-1}$ vardır.
Fonksiyonlar da art arda zincirlenebilir: $(g \circ f)$ fonksiyonu, $f$ ile
$g$'nin \emph{bileşkesi}dir. Bire bir fonksiyonların bileşkeleri bire bir,
örten fonksiyonların bileşkeleri örtendir ve $(f^{-1} \circ f)$ özdeşlik
fonksiyonudur.

$f$'nin her $x \in A$ için bir değere sahip olması koşulunu gevşetirsek,
\emph{kısmi fonksiyon} kavramını elde ederiz. $f\colon A \pto B$ kısmiyse,
$f$'nin~$x$ argümanı için bir değeri varsa $f(x)$'in \emph{tanımlı} olduğunu
söyler ve $f(x) \fdefined$ yazarız; aksi hâlde $f(x)$'in \emph{tanımsız}
olduğunu söyler ve $f(x) \fundefined$ yazarız. Her (kısmi)~$f$ fonksiyonu,
ancak ve ancak $f(x) = y$ olduğunda geçerli olan bağıntıyla, yani $f$'nin
\emph{grafiği}~$R_f$ ile ilişkilendirilir.
''',
4: r'''Bir~$A$ kümesi sonluysa büyüklüğü bir doğal sayıyla ölçülebilir ve
büyüklükler bu sayılar karşılaştırılarak karşılaştırılabilir. Kümeler
sonsuzsa işler daha karmaşıktır. İlk sonsuzluk düzeyi \emph{sayılabilir
sonsuz} kümelerin düzeyidir. Bir~$A$ kümesi, elemanları bir
\emph{numaralandırma}, yani tek yönlü sonsuz bir liste hâlinde
dizilebiliyorsa, başka bir deyişle örten bir $f\colon \PosInt \to A$
fonksiyonu varsa sayılabilirdir. Sayılabilir ama sonlu değilse sayılabilir
sonsuzdur. Cantor'un \emph{zikzak yöntemi}, sayılabilir sonsuz kümelerin
eleman ikililerinin kümesinin de sayılabilir olduğunu gösterir; bu da
rasyonel sayılar kümesi~$\Rat$'nin bile sayılabilir olduğunu göstermek için
kullanılabilir.

Bununla birlikte sayılabilir olmayan sonsuz kümeler vardır: bu kümelere
\emph{sayılamaz} denir. Bir kümenin sayılamaz olduğunu göstermenin iki yolu
vardır: doğrudan bir \emph{köşegen argümanı} kullanarak ya da \emph{indirgeme}
yoluyla. Bir köşegen argümanı vermek için, söz konusu~$A$ kümesinin
sayılabilir olduğunu varsayar ve varsayımsal bir numaralandırmayı kullanarak,
tanımlama biçimimiz gereği numaralandırmadaki her elemandan farklı olması
güvence altında olan bir~$A$ elemanı tanımlarız. Dolayısıyla numaralandırma
bütün~$A$'nın bir numaralandırması olamaz ve~$A$'nın hiçbir
numaralandırmasının var olamayacağını göstermiş oluruz. İndirgeme ise,~$A$'nın
her elemanını sayılamaz olduğu bilinen bir~$B$ kümesinin bir elemanıyla
örten biçimde ilişkilendirerek $A$'nın sayılamaz olduğunu gösterir. Bu
mümkünse, $A$'nın varsayımsal bir numaralandırması~$B$'nin bir
numaralandırmasını verir. $B$ sayılamaz olduğundan,~$A$'nın hiçbir
numaralandırması var olamaz.

Genel olarak sonsuz kümeler büyüklük bakımından karşılaştırılabilir: aralarında
bir bire bir örten fonksiyon varsa, $A$ ve $B$ aynı büyüklükte, yani
\emph{eş güçlüdür}. Ayrıca $A$'dan~$B$'ye bire bir bir fonksiyon varsa,
$A$'nın~$B$'den daha büyük olmadığını ($\cardle{A}{B}$) tanımlayabiliriz.
Schröder--Bernstein Teoremi uyarınca bu gerçekten sonsuz kümelerin büyüklük
bakımından bir sıralamasını sağlar. Son olarak, \emph{Cantor teoremi} her $A$
için $\cardless{A}{\Pow{A}}$ olduğunu söyler. Bu, $\Pow{\PosInt}$ kümesinin
sayılamaz olduğu sonucumuzun bir genelleştirmesidir ve yalnızca iki değil,
sonsuz sayıda sonsuzluk düzeyi bulunduğunu gösterir.
''',
6: r'''Bir \emph{birinci dereceden dil}; \emph{sabit}, \emph{fonksiyon} ve
\emph{yüklem} simgelerinden oluşur. Fonksiyon ve sabit simgeleri belirli
sayıda argüman alır. Örneğin \emph{aritmetiğin dilinde} tek bir sabit
simgesi~$\Obj 0$, bir tane bir yerli fonksiyon simgesi $\prime$, iki tane iki
yerli fonksiyon simgesi~$+$ ve $\times$, ve bir tane iki yerli yüklem
simgesi~$<$ vardır. \emph{Değişkenlerden}, sabit ve fonksiyon
simgelerinden bir dilin \emph{terimleri}ni oluştururuz. Bir dilin
terimlerinden, yüklem simgeleri ve \emph{özdeşlik simgesi}~$\eq$ ile birlikte
\emph{atomik formülleri} oluştururuz. Bunlardan da $\lnot$, $\lor$, $\land$,
$\lif$, $\liff$ mantıksal bağlaçlarını ve $\lforall$, $\lexists$
niceleyicilerini kullanarak dilin formüllerini oluştururuz. Terimleri ve
formülleri oluşturma sürecinde gerekli parantezleri her zaman koymaya özen
gösterdiğimizden, bir formülü okumanın her zaman tam olarak bir yolu vardır.
Bu, formüllerin yapısı üzerinde tümevarımla tanımlar yapmamızı mümkün kılar.

Formüllerdeki değişken oluşumları kimi zaman karşılık gelen bir niceleyici
tarafından yönetilir: bir değişken bir niceleyicinin \emph{kapsamında}
geçiyorsa \emph{bağlı}, aksi hâlde \emph{serbest} sayılır. Bu kavramların
hepsinin tümevarımsal tanımları vardır; ayrıca bir formülde bir değişkenin
yerine bir terim koyma olan \emph{yerine koyma} işlemini de tümevarımsal
olarak tanımlarız. Serbest değişken oluşumu içermeyen formüllere
\emph{tümceler} denir.
''',
7: r'''Birinci dereceden bir dilin \emph{semantiği}, o dil için bir
\emph{yapı} tarafından verilir. Bu yapı bir \emph{evren}den oluşur ve her
sabit simgesine bu evrenin elemanları atanır. Fonksiyon simgeleri
fonksiyonlarla, bağıntı simgeleri ise evren üzerindeki bağıntılarla
yorumlanır. Değişkenler kümesinden evrene giden bir fonksiyona \emph{değişken
ataması} denir. \emph{Sağlama} bağıntısı yapıları, değişken atamalarını ve
formülleri ilişkilendirir; $\Sat{M}{!A}[s]$,~$!A$'nın yapısı üzerinde
tümevarımla tanımlanır. $\Sat{M}{!A}[s]$ yalnızca~$!A$ içinde gerçekten geçen
simgelerin yorumuna bağlıdır ve özellikle $!A$ hiç serbest değişken
içermiyorsa $s$'ye bağlı değildir. Dolayısıyla $!A$ bir tümceyse, herhangi
bir (ya da her)~$s$ için $\Sat{M}{!A}[s]$ olduğunda $\Sat{M}{!A}$ olur.

Sağlama bağıntısı bütün semantik kavramların temelidir. Bir tümce, her yapıda
sağlanıyorsa \emph{geçerlidir}, $\Sat{{}}{!A}$. Bir $!A$ tümcesi, ancak ve
ancak~$\Gamma$'daki her tümceyi sağlayan bütün $\Struct{M}$ yapıları için
$\Sat{M}{!A}$ ise bir tümceler kümesi~$\Gamma$ tarafından \emph{mantıksal
olarak gerektirilir}, $\Gamma \Entails !A$. Bir~$\Gamma$ kümesi, ancak ve
ancak~$\Gamma$'daki her tümceyi sağlayan bir yapı varsa \emph{sağlanabilirdir},
aksi hâlde \emph{sağlanamazdır}. Bu kavramlar birbirleriyle ilişkilidir;
örneğin $\Gamma \Entails !A$ ancak ve ancak $\Gamma \cup \{\lnot !A\}$
sağlanamaz ise.
''',
8: r'''Tümceler kümeleri bir anlamda birlikte doğru oldukları yapıları
betimler; bu yapılar onların \emph{modelleridir}. Tersine, bir yapıdan ya da
bir yapılar kümesinden başlarsak, bunların modeli olduğu tümceler kümesiyle
ilgilenebiliriz; bu, söz konusu yapının ya da yapılar kümesinin
\emph{kuramı}dır. Bu türden her tümceler kümesi, kendisince mantıksal olarak
gerektirilen her tümcenin zaten kümede bulunması özelliğine sahiptir; bunlar
\emph{kapalıdır}. Daha genel olarak, mantıksal gerektirme altında kapalı olan
bir $\Gamma$ kümesine kuram der ve $\Gamma$,~$\Delta$ tarafından mantıksal
olarak gerektirilen bütün tümcelerden oluşuyorsa $\Gamma$'nın~$\Delta$
tarafından \emph{aksiyomlaştırıldığını} söyleriz.

Matematik pek çok kuram örneği sunar; örneğin doğrusal sıralamalar kuramı,
gruplar kuramı ya da Peano aksiyomlarıyla aksiyomlaştırılan kuram gibi
aritmetik kuramları. Ancak diğer disiplinlerde de pek çok önemli kuram
örneği vardır; örneğin ilişkisel veri tabanları kuramlar olarak
düşünülebilir ve metafizik, aksiyomlaştırılabilen parça olma kuramlarıyla
ilgilenir.

İnceleme amacıyla bir kuram oluştururken önemli bir soru, dilinin kuramın
hakkında konuşmasını istediğimiz her şeyi formülleştirmemize olanak verecek
kadar ifade gücüne sahip olup olmadığıdır; bir diğer soru ise ispatlamasını
istediğimiz şeyleri ispatlayacak kadar güçlü olup olmadığıdır. Bir bağıntıyı
\emph{ifade etmek} için gereken sayıda serbest değişkene sahip bir formüle
ihtiyaç duyarız. \emph{Küme kuramında} bağıntı simgesi olarak yalnızca $\in$
vardır, fakat bu simge $\lforall[u][(u \in x \lif u \in y)]$ kullanarak
$x \subseteq y$ bağıntısını ifade etmemize olanak tanır.
\emph{Zermelo--Fraenkel küme kuramı}~$\Log{ZFC}$, gerçekten de bir avuç
aksiyom ve~$\subseteq$ tanımı gibi giderek karmaşıklaşan bir tanımlar
zinciri kullanarak hem (neredeyse) her matematiksel iddiayı ifade etmeye hem
de (neredeyse) her matematiksel teoremi ispatlamaya yetecek kadar güçlüdür.
''',
10: r'''\emph{İspat sistemleri}, tümceler arasındaki mantıksal sonucu ve
bağdaşabilirliği karakterize etmek için tümüyle sözdizimsel yöntemler sağlar.
\emph{Sekant hesabı} böyle bir ispat sistemidir. Bu sistemde bir
\emph{türetim}, sekantlardan oluşan bir ağaçtır (bir $\Gamma \Sequent \Delta$
sekantı,~$\Sequent$ ile ayrılmış iki formül dizisinden oluşur). Bir
!!a{derivation} içindeki en üst sekantlar $!A \Sequent !A$ biçimindeki
\emph{başlangıç sekantları}dır. !!{derivation}{}in doğru olması için öteki
bütün sekantların bir dizi \emph{çıkarım kuralından} biriyle doğru biçimde
gerekçelendirilmesi gerekir. Bunlar çiftler hâlinde gelir: her bağlaç ve
niceleyici için bir sekantın sol tarafında ve sağ tarafında işlem yapan
birer kural vardır. Örneğin bir $\Gamma \Sequent \Delta, !A \lif !B$ sekantı
$\RightR{\lif}$ kuralıyla gerekçelendirilmişse, ondan önceki sekant
(\emph{öncül}) $!A, \Gamma \Sequent \Delta, !B$ olmalıdır. Bazı kurallar bir
sekanttaki tümcelerin sırasının ya da sayısının değiştirilmesine de olanak
verir; örneğin \RightR{\Exchange} kuralı bir sekantın sağ tarafındaki iki
formülün yerinin değiştirilmesine izin verir.

$\quad \Sequent !A$ sekantının bir !!a{derivation}{}i varsa, $!A$'nın bir
\emph{teorem} olduğunu söyler ve~$\Proves !A$ yazarız. $\Gamma_0$'daki her
$!B$'nin~$\Gamma$'da bulunduğu $\Gamma_0 \Sequent !A$ sekantının bir
!!a{derivation}{}i varsa, $!A$'nın~$\Gamma$'dan \emph{türetilebilir} olduğunu
söyler ve $\Gamma \Proves !A$ yazarız. $\Gamma_0$'daki her $!B$'nin~$\Gamma$'da
bulunduğu $\Gamma_0 \Sequent \quad$ sekantının bir !!a{derivation}{}i varsa,
$\Gamma$'nın \emph{tutarsız}, aksi hâlde \emph{tutarlı} olduğunu söyleriz.
Bu kavramlar birbirleriyle ilişkilidir; örneğin $\Gamma \Proves !A$ ancak ve
ancak $\Gamma \cup \{\lnot !A\}$ tutarsız ise. Ayrıca karşılık gelen
semantik kavramlarla da ilişkilidirler; örneğin $\Gamma \Proves !A$ ise
$\Gamma \Entails !A$. İspat sistemlerinin bu özelliği---$\Gamma$'dan
türetilebilenin~$\Gamma$ tarafından mantıksal olarak gerektirilmesinin
güvence altında olması---\emph{sağlamlık} olarak adlandırılır.
\emph{Sağlamlık teoremi}, öncül sekantların geçerli olması koşuluyla her
tekil çıkarımın sonuç sekantının geçerliliğini koruduğu gösterilerek
!!{derivation}s{}in uzunluğu üzerinde tümevarımla ispatlanır.
''',
11: r'''\emph{İspat sistemleri}, tümceler arasındaki mantıksal sonucu ve
bağdaşabilirliği karakterize etmek için tümüyle sözdizimsel yöntemler sağlar.
\emph{Doğal tümdengelim} böyle bir ispat sistemidir. Bu sistemde bir
\emph{türetim}, formüllerden oluşan bir ağaçtır. Bir !!a{derivation} içindeki
en üst formüller \emph{varsayımlar}dır. !!{derivation}{}in doğru olması için
öteki bütün formüllerin bir dizi \emph{çıkarım kuralından} biriyle doğru
biçimde gerekçelendirilmesi gerekir. Bunlar çiftler hâlinde gelir: her bağlaç
ve niceleyici için bir giriş ve bir giderme kuralı vardır. Örneğin bir~$!A$
formülü bir $\Elim{\lif}$ kuralıyla gerekçelendirilmişse, ondan önceki
formüller (\emph{öncüller}) (bir~$!B$ için) $!B \lif !A$ ve $!B$ olmalıdır.
Bazı çıkarım kuralları varsayımların \emph{kapatılmasına} da olanak verir.
Örneğin $!A \lif !B$, $\Intro{\lif}$ kullanılarak $!B$'den çıkarılırsa,~$!B$
öncülüne giden !!{derivation} içindeki~$!A$ varsayım oluşumlarının herhangi
biri kapatılabilir ve ona çıkarımda da kaydedilen bir etiket verilir.

Son formülü~$!A$ olan ve bütün varsayımları kapatılmış bir !!a{derivation}
varsa, $!A$'nın bir \emph{teorem} olduğunu söyler ve~$\Proves !A$ yazarız.
Kapatılmamış bütün varsayımlar bir~$\Gamma$ kümesindeyse, $!A$'nın~$\Gamma$'dan
\emph{türetilebilir} olduğunu söyler ve $\Gamma \Proves !A$ yazarız.
$\Gamma \Proves \lfalse$ ise $\Gamma$'nın \emph{tutarsız}, aksi hâlde
\emph{tutarlı} olduğunu söyleriz. Bu kavramlar birbirleriyle ilişkilidir;
örneğin $\Gamma \Proves !A$ ancak ve ancak $\Gamma \cup \{\lnot !A\}$
tutarsız ise. Ayrıca karşılık gelen semantik kavramlarla da ilişkilidirler;
örneğin $\Gamma \Proves !A$ ise $\Gamma \Entails !A$. İspat sistemlerinin bu
özelliği---$\Gamma$'dan türetilebilenin~$\Gamma$ tarafından mantıksal olarak
gerektirilmesinin güvence altında olması---\emph{sağlamlık} olarak
adlandırılır. \emph{Sağlamlık teoremi}, öncüllerinin kapatılmamış
varsayımları tarafından mantıksal olarak gerektirilmesi koşuluyla her tekil
çıkarımın sonucunun açık varsayımlardan mantıksal olarak gerektirilmesini
koruduğu gösterilerek !!{derivation}s{}in uzunluğu üzerinde tümevarımla
ispatlanır.
''',
12: r'''\emph{Tamlık teoremi}, \emph{sağlamlık teoreminin} karşıtıdır. Bir
biçiminde $\Gamma \Entails !A$ ise $\Gamma \Proves !A$ olduğunu, başka bir
biçiminde ise $\Gamma$ tutarlıysa sağlanabilir olduğunu belirtir. İkinci
biçimi ispatladık (ve birinciyi ikinciden türettik). İspat ayrıntılıdır ve
bir dizi adım gerektirir. Tutarlı bir~$\Gamma$ kümesiyle başlarız. Önce
sonsuz sayıda yeni sabit simgesi~$c_i$ ile birlikte $\lexists[x][!A(x)] \lif
!A(c)$ biçiminde formüller ekleriz; burada genişletilmiş dilde bir serbest
değişken içeren her~$!A(x)$ formülü yeni sabitlerden biriyle eşleştirilir.
Bu, $\Gamma$'yı içeren \emph{doygun} ve tutarlı bir tümceler kümesi verir.
Küme hâlâ tutarlıdır. Şimdi bu kümeyi alır ve bir \emph{tam ve tutarlı
kümeye} genişletiriz. Tam ve tutarlı bir küme, her~$!A$ tümcesi için ya $!A$
ya da $\lnot !A$ tümcesinin kümede bulunması (ama hiçbir zaman her ikisinin
birden bulunmaması) gibi güzel bir özelliğe sahiptir. Doygun bir kümeden
başladığımız için artık~$\Gamma$'yı içeren doygun, tam ve tutarlı bir~$\Gamma^*$
tümceler kümesine sahibiz. Artık bu kümeden, $\Sat{M(\Gamma^*)}{!A}$ ancak
ve ancak $!A \in \Gamma^*$ olacak biçimde bir~$\Struct{M}$ yapısı tanımlamak
mümkündür. Özellikle $\Sat{M(\Gamma^*)}{\Gamma}$, yani $\Gamma$
sağlanabilirdir. $=$ mevcutsa kuruluş biraz daha karmaşıktır.

Tamlık teoreminden iki önemli sonuç çıkar. \emph{Tıkızlık teoremi},
$\Gamma \Entails !A$ ancak ve ancak sonlu bir $\Gamma_0 \subseteq \Gamma$
için $\Gamma_0 \Entails !A$ ise olduğunu belirtir. Eşdeğer bir ifade,
$\Gamma$'nın ancak ve ancak her sonlu $\Gamma_0 \subseteq \Gamma$ sağlanabilir
ise sağlanabilir olduğudur. Tıkızlık teoremi, belirli özelliklere sahip
yapıların varlığını ispatlamak için yararlıdır. Örneğin bunu, keyfî ölçüde
büyük sonlu modelleri olan her kuramın sonsuz modellerinin de bulunduğunu
göstermek için kullanabiliriz. Bu özellikle sonluluğun birinci dereceden
mantıkta ifade edilemeyeceği anlamına gelir. İkinci sonuç olan
\emph{Löwenheim--Skolem Teoremi}, sağlanabilir her $\Gamma$'nın sayılabilir
bir modeli olduğunu belirtir. Bu da sayılamazlığın birinci dereceden mantıkta
ifade edilemeyeceğini gösterir.
''',
14: r'''Bir \emph{Turing makinesi}, idealleştirilmiş bir tür hesaplama
düzeneğidir. Her biri önceden belirlenmiş bir alfabeden bir \emph{simge}
içerebilen karelere bölünmüş, tek yönlü sonsuz bir \emph{şeritten} oluşur.
Makine bir \emph{okuma-yazma kafasını} şerit boyunca hareket ettirerek
çalışır. Ayrıca önceden belirlenmiş sayıda \emph{durumdan} birinde
bulunabilir. Okuma-yazma kafasının eylemleri bir yönerge kümesi tarafından
belirlenir; her yönerge makinenin belirli bir durumda olmasına ve belirli bir
simgeyi okumasına bağlıdır ve makinenin o anki kareye hangi simgeyi
yazacağını, okuma-yazma kafasını bir kare sola mı, sağa mı hareket ettireceğini
yoksa yerinde mi bırakacağını ve hangi duruma geçeceğini belirtir. Şerit,
şerit üzerinde bir simge dizisi olarak gösterilen belirli bir \emph{girdi}
içeriyorsa ve makine, okuma-yazma kafası girdinin en soldaki karesini
okuyacak biçimde belirlenmiş başlangıç durumuna getirilirse, yönerge kümesi
adım adım makinenin bir \emph{konfigürasyonlar} dizisini belirler: şeridin
içeriği, okuma-yazma kafasının konumu ve makinenin durumu. Makine, yönerge
kümesinin o anki okunan simge/durum birleşimi için hiçbir yönerge içermediği
bir konfigürasyonla karşılaşırsa makine \emph{durur} ve şeridin içeriği
\emph{çıktıdır}.

Sayılar, bir Turing makinesinin şeridi üzerinde çizgi dizileri olarak çok
kolayca gösterilebilir. Bir $\Nat \to \Nat$ fonksiyonunun, ne zaman~$n$'nin
tekli gösterimi girdi olarak verilerek başlatılsa sonunda şeridinde~$f(n)$'nin
tekli gösterimi çıktı olarak bulunacak biçimde duran bir Turing makinesi
varsa \emph{Turing hesaplanabilir} olduğunu söyleriz. Pek çok tanıdık
aritmetik fonksiyonun Turing hesaplanabilir olduğu kolayca (ya da pek de
kolay olmayarak) gösterilir. Turing makineleri dışında pek çok başka
hesaplama modeli önerilmiştir ve bunlarda hesaplanabilen aritmetik
fonksiyonların da her zaman Turing hesaplanabilir olduğu ortaya çıkmıştır.
Bu, etkili biçimde hesaplanabilen her aritmetik fonksiyonun Turing
hesaplanabilir olduğunu söyleyen \emph{Church--Turing Tezi} için bir destek
olarak görülür.
''',
15: r'''Turing makineleri, sonlu beşli kümeleri olan yönerge kümeleriyle
belirlenir (her durum ve okunan simge için yeni durumu, yazılan simgeyi ve
kafanın hareketini belirtirler). Beşlilerin sonlu kümeleri sayılabilirdir;
dolayısıyla her Turing makinesi yönerge kümesiyle bir sayıyı ilişkilendirmenin
bir yolu vardır. Bir Turing makinesinin \emph{indisi}, böyle sabit bir şema
altında yönerge kümesiyle ilişkilendirilen sayıdır. Bu yolla Turing makineleri
hakkında dolaylı olarak---indisleri hakkında konuşarak---``konuşabiliriz''.

Turing makinelerinin davranışına ilişkin önemli bir problem, sonunda durup
durmayacaklarıdır. $h(e, n)$, indisi~$e$ olan Turing makinesi~$n$ girdisinde
başlatıldığında duruyorsa~$1$, aksi hâlde~$0$ değerini alan fonksiyon olsun.
Buna \emph{durma fonksiyonu} denir. Durma fonksiyonunun kendisinin Turing
hesaplanabilir olup olmadığı sorusuna \emph{durma problemi} denir. Yanıt
hayırdır: durma problemi çözülemezdir. Bu, bir köşegen argümanı kullanılarak
ortaya konur.

Durma problemi, ``$X$, Turing makineleri kullanılarak başarılabilir mi?''
biçimindeki daha geniş bir problem sınıfının yalnızca bir örneğidir. Mantığın
bir başka merkezi problemi \emph{birinci dereceden mantığın karar
problemi}dir: verilen bir tümcenin geçerli olup olmadığına karar verebilen bir
Turing makinesi var mıdır? Bu ünlü problem de olumsuz olarak çözülmüştür:
karar problemi çözülemezdir. Bu, bir indirgeme argümanıyla ortaya konur: her
Turing makinesi~$M$ ve girdi~$w$ ile, ancak ve ancak $M$,~$w$ girdisinde
başlatıldığında durursa geçerli olan bir birinci dereceden
tümce~$T(M, w) \lif E(M, w)$ ilişkilendirebiliriz. Dolayısıyla karar problemi
çözülebilir olsaydı, onu durma problemini çözmek için kullanabilirdik.
''',
}

GLOSSARY_TEX = r'''\newglossaryentry{dtheorem}{
  name = {tümdengelim teoremi},
  sort = {tuzmdengelim teoremi},
  description = {Bir tümcenin bir varsayımdan mantıksal olarak gerektirilmesini
    ve ispatlanabilirliğini, karşılık gelen maddi koşulunkilerle ilişkilendirir.
    Semantik biçiminde (\olref[fol][syn][sem]{thm:sem-deduction}),
    $\Gamma \cup \{!A\} \Entails !B$ ancak ve ancak $\Gamma \Entails !A \lif !B$
    olduğunu belirtir. İspat kuramsal biçiminde ise
    $\Gamma \cup \{!A\} \Proves !B$ ancak ve ancak $\Gamma \Proves !A \lif !B$
    olduğunu belirtir}}

\newglossaryentry{set-extensionality} {
  name = {kaplamsallık (kümelerin)},
  sort = {kaplamsallik (kumelerin)},
  description = {$A$ ve~$B$ kümeleri ancak ve ancak~$A$'nın her elemanı aynı
    zamanda~$B$'nin de bir elemanıysa ve tersi de geçerliyse özdeştir, $A = B$
    (bkz.~\olref[sfr][set][bas]{sec})}}

\newglossaryentry{sat-extensionality}{
  name = {kaplamsallık (sağlamanın)},
  sort = {kaplamsallik (saglamanin)},
  description = {Bir~$!A$ formülünün sağlanıp sağlanmaması yalnızca~$!A$
    içinde gerçekten geçen mantıksal olmayan simgelere ve serbest değişkenlere
    yapılan atamalara bağlıdır}}

\newglossaryentry{set} {
  name = küme,
  sort = {kuzme},
  description = {Nasıl belirtildiğinden, içindeki nesnelerin sırasından ve
    tekrar sayılarından bağımsız olarak ele alınan nesneler topluluğu
    (bkz.~\olref[sfr][set][bas]{sec})}}

\newglossaryentry{symmetric} {
  name = simetrik,
  description = {$R$, ancak ve ancak $Rxy$ geçerli olduğunda $Ryx$ de
    geçerliyse simetriktir (bkz.~\olref[sfr][rel][prp]{sec})}}

\newglossaryentry{cp} {
  name = Kartezyen çarpım,
  sort = {kartezyen carpim},
  symbol = {\ensuremath{A \times B}},
  description = {$A$ ve $B$ elemanlarının bütün ikililerinin kümesi;
    $A \times B = \Setabs{\tuple{x, y}}{x \in A \text{ ve } y \in B}$
    (bkz.~\olref[sfr][set][pai]{sec})}}

\newglossaryentry{subset} {
  name = alt küme,
  plural = alt kümeler,
  sort = {alt kume},
  symbol = {\ensuremath{A \subseteq B}},
  description = {Her elemanı verilen bir~$B$ kümesinin elemanı olan küme
    (bkz.~\olref[sfr][set][sub]{sec})}}

\newglossaryentry{finsequence} {
  name = {dizi (sonlu)},
  symbol = {\ensuremath{A^*}},
  description = {$A$'nın elemanlarından oluşan sonlu bir dizgi; bir $n$ için
    $A^n$'nin bir elemanı (bkz.~\olref[sfr][set][imp]{sec})}}

\newglossaryentry{infsequence} {
  name = {dizi (sonsuz)},
  symbol = {\ensuremath{A^\omega}},
  description = {$A$'nın elemanlarından oluşan boşluksuz, sonu olmayan bir
    dizi; biçimsel olarak bir $s\colon \PosInt \to A$ fonksiyonu
    (bkz.~\olref[sfr][set][imp]{sec})}}

\newglossaryentry{ps} {
  name = kuvvet kümesi,
  sort = {kuvvet kumesi},
  symbol = {\ensuremath{\Pow{A}}},
  description = {Bir~$A$ kümesinin bütün \glspl{subset}inden oluşan küme,
    $\Pow{A} = \Setabs{x}{x \subseteq A}$ (bkz.~\olref[sfr][set][sub]{sec})}}

\newglossaryentry{union} {
  name = birleşim,
  sort = {birlesim},
  symbol = {\ensuremath{A \cup B}},
  description = {$A$ ve $B$'nin birlikte bütün elemanlarının kümesi:
    $A \cup B = \Setabs{x}{x \in A \lor x\in B}$
    (bkz.~\olref[sfr][set][uni]{sec})}}

\newglossaryentry{intersection} {
  name = kesişim,
  sort = {kesisim},
  symbol = {\ensuremath{A \cap B}},
  description = {Hem $A$'nın hem de~$B$'nin elemanı olan bütün şeylerin
    kümesi: $A \cap B = \Setabs{x}{x \in A \land x\in B}$
    (bkz.~\olref[sfr][set][uni]{sec})}}

\newglossaryentry{difference} {
  name = fark,
  symbol = {\ensuremath{A \setminus B}},
  description = {$A$'nın aynı zamanda~$B$'nin elemanı olmayan bütün
    elemanlarının kümesi:
    $A \setminus B = \Setabs{x}{x \in A \text{ ve } x \notin B}$
    (bkz.~\olref[sfr][set][uni]{sec})}}

\newglossaryentry{disjoint}{
  name = ayrık,
  sort = {ayrik},
  description = {ortak hiçbir elemanı olmayan iki küme
    (bkz.~\olref[sfr][set][uni]{sec})}}

\newglossaryentry{composition} {
  name = bileşke,
  sort = {bileske},
  symbol = {\ensuremath{g \circ f}},
  description = {$f$ ile $g$'nin ``art arda zincirlenmesi'' sonucunda oluşan
    fonksiyon; $(g \circ f)(x) = g(f(x))$ (bkz.~\olref[sfr][fun][cmp]{sec})}}

\newglossaryentry{function} {
  name = fonksiyon,
  plural = fonksiyonlar,
  symbol = {\ensuremath{f \colon A \to B}},
  description = {Bir \gls{fdomain}~$A$'nın her elemanını değer kümesi~$B$'nin
    bir elemanına eşleyen bir eşleme (bkz.~\olref[sfr][fun][bas]{sec})}}

\newglossaryentry{fdomain} {
  name = {tanım kümesi (bir fonksiyonun)},
  text = {tanım kümesi},
  sort = {tanim kumesi (bir fonksiyonun)},
  symbol = {\ensuremath{\dom{f}}},
  description = {Bir (kısmi) fonksiyonun tanımlı olduğu nesneler kümesi
    (bkz.~\olref[sfr][fun][bas]{sec})}}

\newglossaryentry{range}{
  name = görüntü kümesi,
  sort = {goruntu kumesi},
  symbol = {\ensuremath{\ran{f}}},
  description = {değer kümesinin $f$ tarafından gerçekten çıktı olarak verilen
    alt kümesi;
    $\ran{f} = \Setabs{y \in B}{f(x) = y \text{ (en az bir $x \in A$ için)}}$
    (bkz.~\olref[sfr][fun][bas]{sec})}}

\newglossaryentry{graph} {
  name = grafik (bir fonksiyonun),
  description = {$f\colon A \pto B$ ise $R_f = \Setabs{\tuple{x,y}}{f(x) = y}$
    eşitliğiyle tanımlanan $R_f \subseteq A \times B$ bağıntısı
    (bkz.~\olref[sfr][fun][rel]{sec})}}

\newglossaryentry{inverse} {
  name = ters fonksiyon,
  description = {$f\colon A \to B$ bir \gls{bijection} ise,
    $f^{-1} \colon B \to A$, $f^-1(y)$ değeri $f(x) = y$ koşulunu sağlayan tek
    $x \in A$ olan fonksiyondur (bkz.~\olref[sfr][fun][inv]{sec})}}

\newglossaryentry{pf} {
  name = kısmi fonksiyon,
  sort = {kismi fonksiyon},
  symbol = {\ensuremath{f \colon A \pto B}},
  description = {Bir kısmi fonksiyon,~$A$'nın her elemanına~$B$'nin en fazla
    bir elemanını atayan bir eşlemedir. $f$, $x \in A$ elemanına~$B$'nin bir
    elemanını atıyorsa $f(x)$ tanımlıdır, aksi hâlde tanımsızdır
    (bkz.~\olref[sfr][fun][par]{sec})}}

\newglossaryentry{tc} {
  name = geçişli kapanış,
  sort = {gecisli kapanis},
  symbol = {\ensuremath{R^+}},
  description = {$R$'yi içeren en küçük \gls{transitive} bağıntı
    (bkz.~\olref[sfr][rel][ops]{sec})}}

\newglossaryentry{ir} {
  name = ters bağıntı,
  sort = {ters baginti},
  symbol = {\ensuremath{R^{-1}}},
  description = {``Tersine çevrilmiş'' $R$ bağıntısı;
    $R^{-1} = \Setabs{\tuple{y, x}}{\tuple{x, y} \in R}$
    (bkz.~\olref[sfr][rel][ops]{sec})}}

\newglossaryentry{preorder} {
  name = ön sıralama,
  sort = {on siralama},
  description = {\Gls{reflexive} ve \gls{transitive} bir bağıntı
    (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{po} {
  name = kısmi sıralama,
  sort = {kismi siralama},
  description = {\Gls{reflexive}, \gls{anti-symmetric} ve \gls{transitive} bir
    bağıntı (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{to} {
  name = tam sıralama,
  sort = {tam siralama},
  description = {bkz.~\gls{lo}}}

\newglossaryentry{irreflexive} {
  name = yansımasız,
  sort = {yansimasiz},
  description = {$R$, hiçbir $x \in A$ için $Rxx$ geçerli değilse
    yansımasızdır (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{asymmetric} {
  name = asimetrik,
  description = {$R$, hiçbir $x,y\in A$ ikilisi için $Rxy$ ve $Ryx$ birlikte
    geçerli değilse asimetriktir (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{so} {
  name = sıkı sıralama,
  sort = {siki siralama},
  description = {\Gls{irreflexive}, \gls{asymmetric} ve \gls{transitive} bir
    bağıntı (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{slo} {
  name = sıkı doğrusal sıralama,
  sort = {siki dogrusal siralama},
  description = {Bağlantılı bir \gls{so} (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{lo} {
  name = doğrusal sıralama,
  sort = {dogrusal siralama},
  description = {Bağlantılı bir \gls{po} (bkz.~\olref[sfr][rel][ord]{sec})}}

\newglossaryentry{br} {
  name = ikili bağıntı,
  sort = {ikili baginti},
  description = {$A^{2}$'nin bir alt kümesi; $\tuple{x, y} \in R$ yerine $Rxy$
    (veya $xRy$) yazarız (bkz.~\olref[sfr][rel][set]{sec})}}

\newglossaryentry{reflexive} {
  name = yansımalı,
  sort = {yansimali},
  description = {$R$, ancak ve ancak her $x \in A$ için $Rxx$ geçerliyse
    yansımalıdır (bkz.~\olref[sfr][rel][prp]{sec})}}

\newglossaryentry{transitive} {
  name = geçişli,
  sort = {gecisli},
  description = {$R$, ancak ve ancak $Rxy$ ve $Ryz$ geçerli olduğunda $Rxz$ de
    geçerliyse geçişlidir (bkz.~\olref[sfr][rel][prp]{sec})}}

\newglossaryentry{anti-symmetric} {
  name = ters simetrik,
  description = {$R$, ancak ve ancak hem $Rxy$ hem de $Ryx$ geçerli olduğunda
    $x=y$ ise ters simetriktir; başka bir deyişle $x\neq y$ ise ya $Rxy$ değil
    ya da $Ryx$ değildir (bkz.~\olref[sfr][rel][prp]{sec})}}

\newglossaryentry{connected} {
  name = bağlantılı,
  sort = {baglantili},
  description = {$R$, $x \neq y$ olan bütün $x, y\in A$ için ya $Rxy$ ya
    da~$Ryx$ geçerliyse bağlantılıdır (bkz.~\olref[sfr][rel][prp]{sec})}}

\newglossaryentry{er} {
  name = {denklik bağıntısı},
  sort = {denklik bagintisi},
  description = {yansımalı, simetrik ve geçişli bir bağıntı
    (bkz.~\olref[sfr][rel][prp]{sec})}}

\newglossaryentry{sf} {
  name = {örten},
  sort = {orten},
  description = {$f \colon A \to B$, ancak ve ancak~$f$'nin görüntü kümesi
    bütün~$B$ ise, yani her $y \in B$ için~$f(x) = y$ olacak biçimde en az bir
    $x \in A$ varsa örtendir (bkz.~\olref[sfr][fun][kin]{sec})}}

\newglossaryentry{if} {
  name = {bire bir},
  description = {$f \colon A \to B$, ancak ve ancak her $y \in B$ için
    $f(x) = y$ olacak biçimde en fazla bir $x \in A$ varsa; eşdeğer olarak
    $x \neq x'$ olduğunda $f(x) \neq f(x')$ ise bire birdir
    (bkz.~\olref[sfr][fun][kin]{sec})}}

\newglossaryentry{bijection} {
  name = {bire bir örten fonksiyon},
  sort = {bire bir orten fonksiyon},
  description = {Hem örten hem de bire bir olan bir fonksiyon
    (bkz.~\olref[sfr][fun][kin]{sec})}}

\newglossaryentry{enumeration} {
  name = numaralandırma,
  sort = {numaralandirma},
  description = {Bir~$A$ kümesinin bütün elemanlarının sonsuz da olabilen bir
    listesi; biçimsel olarak örten bir $f\colon \Nat \to A$ fonksiyonu
    (bkz.~\olref[sfr][siz][enm]{sec})}}

\newglossaryentry{equinumerous} {
  name = eş güçlü,
  sort = {es guclu},
  description = {$A$ ile $B$, ancak ve ancak $A$'dan $B$'ye tümel bir bire bir
    örten fonksiyon varsa eş güçlüdür (bkz.~\olref[sfr][siz][equ]{sec})}}

\newglossaryentry{finitely satisfiable} {
  name = {sonlu olarak sağlanabilir},
  sort = {sonlu olarak saglanabilir},
  description = {$\Gamma$, ancak ve ancak her sonlu $\Gamma_0 \subseteq \Gamma$
    sağlanabilir ise sonlu olarak sağlanabilirdir
    (bkz.~\olref[fol][com][com]{sec})}}

\newglossaryentry{mcs} {
  name = tam ve tutarlı küme,
  sort = {tam ve tutarli kume},
  description = {Bir tümceler kümesi, ancak ve ancak tutarlıysa ve her~$!A$
    tümcesi için ya $!A$ ya da $\lnot !A$ kümede bulunuyorsa tam ve tutarlıdır
    (bkz.~\olref[fol][com][ccs]{sec})}}

\newglossaryentry{mos} {
  name = model,
  description = {$\Gamma$'daki her tümcenin doğru olduğu bir yapı,~$\Gamma$'nın
    bir modelidir (bkz.~\olref[fol][mat][exs]{sec})}}

\newglossaryentry{closed} {
  name = kapalı,
  sort = {kapali},
  description = {Bir tümceler kümesi~$\Gamma$, ancak ve ancak
    $\Gamma \Entails !A$ olduğunda $!A \in \Gamma$ ise kapalıdır.
    $\Setabs{!A}{\Gamma \Entails !A}$ kümesi~$\Gamma$'nın kapanışıdır
    (bkz.~\olref[fol][mat][int]{sec})}}

\newglossaryentry{derivability} {
  name = türetilebilirlik,
  sort = {tuzretilebilirlik},
  symbol = {\ensuremath{\Gamma \Proves !A}},
  description = {Sekant hesabında, $\Gamma_0 \subseteq \Gamma$ sonlu bir
    $\Gamma$ tümceleri dizisi olmak üzere bir \gls{sequent} olan
    $\Gamma_0 \Sequent !A$ için bir \gls{derivation} varsa $!A$,~$\Gamma$'dan
    türetilebilirdir (bkz.~\olref[fol][seq][ptn]{sec}). Doğal tümdengelimde,
    son formülü~$!A$ olan ve her varsayımın ya kapatılmış olduğu ya
    da~$\Gamma$'da bulunduğu bir türetim varsa $!A$,~$\Gamma$'dan
    türetilebilirdir (bkz.~\olref[fol][ntd][ptn]{sec})}}

\newglossaryentry{theorem} {
  name = {teorem},
  symbol = {\ensuremath{\Proves !A}},
  description = {Sekant hesabında, $\Sequent !A$ sekantının bir türetimi varsa
    bir~$!A$ formülü (mantığın) bir teoremidir
    (bkz.~\olref[fol][seq][ptn]{sec}). Doğal tümdengelimde, bütün varsayımları
    \gls{discharged} olan bir $!A$ türetimi varsa bir~$!A$ formülü bir
    teoremdir (bkz.~\olref[fol][ntd][ptn]{sec}). Ayrıca $\Gamma \Proves !A$ ise
    $!A$'nın bir~$\Gamma$ kuramının teoremi olduğunu da söyleriz}}

\newglossaryentry{consistent} {
  name = tutarlı,
  sort = {tutarli},
  description = {Sekant hesabında, bir tümceler kümesi~$\Gamma$, ancak ve ancak
    $\Gamma_0 \subseteq \Gamma$ olmak üzere bir \gls{sequent} olan
    $\Gamma_0 \Sequent \quad$ için hiçbir \gls{derivation} yoksa tutarlıdır
    (bkz.~\olref[fol][seq][ptn]{sec}). Doğal tümdengelimde, $\Gamma$ ancak ve
    ancak $\Gamma \Proves/ \lfalse$ ise tutarlıdır
    (bkz.~\olref[fol][ntd][ptn]{sec}). $\Gamma$ tutarlı değilse tutarsızdır.}}

\newglossaryentry{inconsistent} {
  name = tutarsız,
  sort = {tutarsiz},
  description = {bkz.~\gls{consistent}}}

\newglossaryentry{derivation} {
  name = türetim,
  plural = türetimler,
  sort = {tuzretim},
  description = {Sekant hesabında, her sekantın ya bir başlangıç sekantı olduğu
    ya da hemen üstündeki sekantlardan bir çıkarım kuralıyla çıktığı bir sekant
    ağacı (bkz.~\olref[fol][seq][rul]{sec}). Doğal tümdengelimde, her formülün
    ya bir varsayım olduğu ya da hemen üstündeki formüllerden bir çıkarım
    kuralıyla çıktığı bir formül ağacı (bkz.~\olref[fol][ntd][rul]{sec})}}

\newglossaryentry{eigenvariable}{
  name = özdeğişken,
  sort = {ozdegisken},
  description = {Sekant hesabında, bir $\LeftR{\lexists}$ ya da
    $\RightR{\lforall}$ çıkarımının bir öncülünde bulunan ve sonuçta geçemeyen
    özel bir sabit simgesi (bkz.~\olref[fol][seq][rul]{sec}). Doğal
    tümdengelimde, bir $\Elim{\lexists}$ ya da $\Intro{\lforall}$ çıkarımının
    bir öncülünde bulunan ve sonuçta ya da \gls{undischarged} herhangi bir
    varsayımda geçemeyen özel bir sabit simgesi
    (bkz.~\olref[fol][ntd][rul]{sec})}}

\newglossaryentry{discharged}{
  name = {kapatılmış},
  sort = {kapatilmis},
  description = {Bir !!a{derivation} içindeki bir \gls{assumption}, altındaki
    bir çıkarım kuralı tarafından kapatılabilir (bu durumda kurala ve varsayıma
    eşleşen bir etiket verilir, örneğin $[!A]^2$). Kapatılmamışsa, ona
    kapatılmamış denir (bkz.~\olref[fol][ntd][rul]{sec})}}

\newglossaryentry{undischarged}{
  name = {kapatılmamış},
  sort = {kapatilmamis},
  description = {bkz.~\gls{discharged}}}

\newglossaryentry{assumption}{
  name = {varsayım},
  sort = {varsayim},
  description = {Bir !!a{derivation} içinde en üstte duran ve başlangıç
    formülü olarak da adlandırılan formül. \Gls{discharged} ya da kapatılmamış
    olabilir (bkz.~\olref[fol][ntd][rul]{sec})}}

\newglossaryentry{soundness} {
  name = sağlamlık,
  sort = {saglamlik},
  description = {Bir !!a{derivation} sisteminin özelliği: $\Gamma \Proves !A$
    olduğunda $\Gamma \Entails !A$ ise sistem sağlamdır
    (bkz.~\olref[fol][seq][sou]{sec} ve \olref[fol][ntd][sou]{sec})}}

\newglossaryentry{sequent}{
  name = sekant,
  description = {$\Gamma$ ve $\Delta$'nın sonlu tümce dizileri olduğu
    $\Gamma \Sequent \Delta$ biçimindeki ifade
    (bkz.~\olref[fol][seq][rul]{sec})}}

\newglossaryentry{sentence} {
  name = tümce,
  plural = tümceler,
  sort = {tuzmce},
  description = {Hiçbir \gls{free} değişken içermeyen formül.
    (bkz.~\olref[fol][syn][fvs]{sec})}}

\newglossaryentry{variable assignment} {
  name = değişken ataması,
  plural = değişken atamaları,
  sort = {degisken atamasi},
  description = {Her değişkeni~$\Domain M$'nin bir elemanına eşleyen bir
    \gls{function} (bkz.~\olref[fol][syn][sat]{sec})}}

\newglossaryentry{$x$-variant} {
  name = $x$-varyantı,
  sort = {x-varyanti},
  description = {İki \gls{variable assignment}, en çok~$x$'e atadıkları değer
    bakımından ayrılıyorlarsa $x$-varyantıdır, $s \sim_x s'$
    (bkz.~\olref[fol][syn][sat]{sec})}}

\newglossaryentry{valid} {
  name = geçerli,
  sort = {gecerli},
  symbol = {\ensuremath{\Entails !A}},
  description = {Bir $!A$ tümcesi, ancak ve ancak her \gls{structure}~$\Struct M$
    için $\Sat{M}{!A}$ ise \emph{geçerlidir} (bkz.~\olref[fol][syn][sem]{sec})}}

\newglossaryentry{entailment} {
  name = mantıksal gerektirme,
  sort = {mantiksal gerektirme},
  symbol = {\ensuremath{\Gamma \Entails !A}},
  description = {Bir tümceler kümesi~$\Gamma$, ancak ve ancak $\Sat{M}{\Gamma}$
    olan her \gls{structure}~$\Struct M$ için $\Sat{M}{!A}$ ise bir~$!A$
    tümcesini mantıksal olarak gerektirir (bkz.~\olref[fol][syn][sem]{sec})}}

\newglossaryentry{satisfiable} {
  name = sağlanabilir,
  sort = {saglanabilir},
  description = {Bir tümceler kümesi~$\Gamma$, en az bir
    \gls{structure}~$\Struct M$ için $\Sat{M}{\Gamma}$ ise sağlanabilirdir, aksi
    hâlde sağlanamazdır (bkz.~\olref[fol][syn][sem]{sec})}}

\newglossaryentry{cs} {
  name = örtülmüş,
  sort = {ortulmus},
  description = {Evrenindeki her elemanın kapalı bir terimin değeri olduğu bir
    \gls{structure} (bkz.~\olref[fol][syn][str]{sec})}}

\newglossaryentry{subformula} {
  name = {alt formül},
  sort = {alt formul},
  description = {Bir formülün kendisi de formül olan parçası
    (bkz.~\olref[fol][syn][sbf]{sec})}}

\newglossaryentry{free for} {
  name = yerine koymaya elverişli,
  sort = {yerine koymaya elverisli},
  description = {Bir~$t$ terimi, $!A$ içindeki \gls{free}~$x$ oluşumlarının
    hiçbiri~$t$ içindeki bir değişkeni bağlayan bir niceleyicinin kapsamında
    geçmiyorsa $!A$ içinde $x$ için yerine koymaya elverişlidir
    (bkz.~\olref[fol][syn][sub]{sec})}}

\newglossaryentry{church-turing thesis} {
  name = Church--Turing Tezi,
  sort = {church-turing tezi},
  description = {etkili bir yöntemle hesaplanabilen her şeyin Turing
    hesaplanabilir olduğunu belirtir (bkz.~\olref[tur][mac][ctt]{sec})}}

\newglossaryentry{completeness} {
  name = tamlık,
  sort = {tamlik},
  description = {Bir !!a{derivation} sisteminin özelliği: $\Gamma$, $!A$'yı
    mantıksal olarak gerektirdiğinde $\Gamma \Proves !A$ olduğunu ortaya koyan
    bir türetim de varsa sistem tamdır; eşdeğer olarak, ancak ve ancak her
    \gls{consistent} tümceler kümesi \gls{satisfiable} ise
    (bkz.~\olref[fol][com][int]{sec})}}

\newglossaryentry{formula} {
  name = {formül},
  sort = {formul},
  description = {Birinci dereceden bir~$\Lang L$ dilinin, bağıntıları ya da
    özellikleri ifade eden veya doğru ya da yanlış olan ifadeleri
    (bkz.~\olref[fol][syn][frm]{sec})}}

\newglossaryentry{structure} {
  name = {yapı},
  sort = {yapi},
  symbol = {\ensuremath{\Struct{M}}},
  description = {Birinci dereceden bir dilin, bir \gls{sdomain} ile dilin
    sabit, yüklem ve fonksiyon simgelerine yapılan atamalardan oluşan yorumu
    (bkz.~\olref[fol][syn][str]{sec})}}

\newglossaryentry{sdomain} {
  name = {evren (bir yapının)},
  text = {evren},
  sort = {evren (bir yapinin)},
  symbol = {\ensuremath{\Domain{M}}},
  description = {Bir \gls{structure}nın atamaları ve değişkenlerin değerlerini
    aldığı boş olmayan küme (bkz.~\olref[fol][syn][str]{sec})}}

\newglossaryentry{halting problem} {
  name = durma problemi,
  description = {(Herhangi $e$, $n$ için)~$M_e$ Turing makinesinin~$n$ çizgili
    bir girdide durup durmadığını belirleme problemi
    (bkz.~\olref[tur][und][hal]{sec})}}

\newglossaryentry{bound} {
  name = bağlı,
  sort = {bagli},
  description = {Bir değişkenin, aynı değişkeni kullanan bir niceleyicinin
    kapsamındaki oluşumu (bkz.~\olref[fol][syn][fvs]{sec})}}

\newglossaryentry{free} {
  name = serbest,
  description = {\Gls{bound} olmayan bir değişken oluşumu
    (bkz.~\olref[fol][syn][fvs]{sec})}}

\newglossaryentry{compactness theorem} {
  name = {tıkızlık teoremi},
  sort = {tikizlik teoremi},
  description = {\Gls{finitely satisfiable} her tümceler kümesinin sağlanabilir
    olduğunu belirtir (bkz.~\olref[fol][com][com]{sec})}}

\newglossaryentry{ls}{
  name = {Löwenheim--Skolem Teoremi},
  sort = {lowenheim-skolem teoremi},
  description = {Sağlanabilir her tümceler kümesinin sayılabilir bir modeli
    olduğunu belirtir (bkz.~\olref[fol][com][dls]{sec})}}

\newglossaryentry{Church-Turing Theorem}{
  name = {Church--Turing Teoremi},
  sort = {church-turing teoremi},
  description = {Birinci dereceden mantığın verilen bir tümcesinin \gls{valid}
    olup olmadığına karar veren hiçbir Turing makinesinin bulunmadığını
    belirtir (bkz.~\olref[tur][und][uns]{sec})}}

\newglossaryentry{decision problem}{
  name = {karar problemi},
  description = {Birinci dereceden mantığın verilen bir tümcesinin \gls{valid}
    olup olmadığına karar verme problemi
    (bkz.~\gls{Church-Turing
    Theorem})}}

\newglossaryentry{completeness-theorem}{
  name = {tamlık teoremi},
  sort = {tamlik teoremi},
  description = {Birinci dereceden mantığın tam olduğunu belirtir: her
    \gls{consistent} tümceler kümesi \gls{satisfiable}dir}}
'''

README = r'''# Kümeler, Mantık, Hesaplama

_Kümeler, Mantık, Hesaplama_, Richard Zach'ın metamantığa giriş ders kitabı
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_'ın Türkçe
çevirisidir. Kitap naif küme kuramını, birinci dereceden mantığı, sekant
hesabını ve doğal tümdengelimi, tamlık, tıkızlık ve Löwenheim--Skolem
teoremlerini, Turing makinelerini, durma probleminin ve birinci dereceden
mantığın karar verilemezliğini ele alır. Örneğin
_[forall x](https://forallx.openlogicproject.org)_ ile edinilen türden bir
biçimsel mantık altyapısına sahip lisans öğrencileri için tasarlanmıştır.

Çeviri yapay zekâ tarafından yapılmıştır ve hiçbir insan tarafından gözden
geçirilmemiştir. Bu kitabın önsözü, bölüm özetleri ve sözlüğü Gemini 4 Neon
(Google) tarafından ekstra yüksek çaba düzeyinde çevrilmiştir; bölümler ise
README dosyasında çeviren modellerin belirtildiği [Open Logic Project'in
Türkçe çevirisinden](../../README.md) (KokunoYumeto koleksiyonu) alınmıştır.

Bu dizin yalnızca kitaba özgü LaTeX dosyalarını ve çizimleri içerir.
Malzemenin geri kalanı _[Open Logic
Text](https://github.com/OpenLogicProject/OpenLogic/)_ deposunda ve onun
Türkçe çevirisindedir.

Derlemek için:

- _Open Logic Text_'i [GitHub](https://github.com/OpenLogicProject/OpenLogic/)
  üzerinden indirin; [fotoğrafları](https://github.com/OpenLogicProject/photos)
  `assets/photos` dizinine,
  [portreleri](https://github.com/OpenLogicProject/portraits) ise
  `assets/portraits` dizinine yerleştirin.
- Türkçe çeviriyi bu kopyanın içine `locale/tr` olarak klonlayın.
- `locale/tr/textbooks/sets-logic-computation/` dizininde
  `latexmk -r ../../latexmkrc slc-screen.tex` komutunu ya da yalnızca `make`
  komutunu çalıştırın.

Git ile:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-tr.git tr
cd tr/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` ekranda okumak için renkli sürümü (`slc-screen-tr.pdf`),
`slc-print.tex` ise baskı için siyah-beyaz sürümü (`slc-print-tr.pdf`)
üretir. Her ikisi de kitabın kendisini içeren `slc.tex` dosyasını yükler;
`slc.tex` de `locale/tr/content/` içindeki çevrilmiş metinleri dâhil eder.

[![Creative Commons Lisansı](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.tr)

[Richard Zach](https://richardzach.org/)'ın
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ kitabı
[Creative Commons Atıf 4.0 Uluslararası
Lisansı](https://creativecommons.org/licenses/by/4.0/deed.tr) altında
dağıtılır; bu çeviri de aynı lisansla sunulmaktadır. Kapak ve bölüm başı
portre çizimleri Matthew Leadbeater'a aittir ve CC BY-NC 4.0 lisanslıdır;
fotoğrafların kendi koşulları vardır ve fotoğraf bilgilerinde belirtilmiştir.

---
title: 'Kümeler, Mantık, Hesaplama: Metamantığa Açık Bir Giriş'
lang: tr
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zach'ın açık metamantık ders kitabı Sets, Logic, Computation'ın yapay zekâ tarafından yapılan Türkçe çevirisi: birinci dereceden mantığın ispat kuramı ve model kuramı, tamlık teoremi, Turing makineleriyle hesaplanabilirlik ve birinci dereceden mantığın karar verilemezliği
---
'''

RELNOTE = r'''Türkçe tam metin ve ders kitabı, OpenLogic çevirilerinin düzeniyle [`{SHORT}`]({URL}) revizyonundan dizilmiştir.

- *Kümeler, Mantık, Hesaplama* (Richard Zach'ın *Sets, Logic, Computation* kitabının çevirisi): `slc-screen-{ID}.pdf` (ekran), `slc-print-{ID}.pdf` ve `slc-print-cover-{ID}.pdf` (baskı)
- Tam metin: `open-logic-complete-{ID}.pdf`

Bu sürümdeki yenilik: `textbooks/sets-logic-computation` dizinindeki ders kitabı; önsözü, bölüm özetleri ve sözlüğü çevrilmiştir, bölümleri ise çevrilmiş metnin bölümleridir.

Özgün metin [Open Logic Project](https://openlogicproject.org/) ile katkıda bulunanların eseridir. Çeviri ve dizgi yapay zekâ tarafından, insan gözden geçirmesi olmadan yapılmıştır: ders kitabının kendi metinleri ekstra yüksek çaba düzeyinde Gemini 4 Neon (Google) tarafından; bölümler ise [README](https://github.com/KokunoYumeto/OpenLogic-tr#katkıda-bulunanlar-ve-lisans) dosyasında belirtilen modeller tarafından çevrilmiştir. Lisans: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.tr); fotoğrafların kendi koşulları vardır ve ciltlerin sonunda belirtilmiştir.
'''

NOTES = [
    "preface: 'Logic and metalogic is historically connected' (singular verb 'is' with compound subject)",
    "preface: 'link these two characterization' (missing plural 's': 'characterizations')",
    "preface: 'find a more ingenious methods' ('a' with plural 'methods')",
    "preface: 'Graham Leach-Krouses's' (typo for 'Graham Leach-Krouse's')",
    "summary-1: 'every element of~$X$ is an element of~$Y$' where $A$ and $B$ are meant",
    "summary-2: 'consider $R$ as the sets of pairs' ('sets' plural for 'set')",
    "summary-2: 'features which makes them' ('makes' for 'make')",
    "summary-2: '(Generally, a relation with this property is \\emph{connected}).' (period outside closing parenthesis)",
    "summary-3: 'the notion of a \\emph{partial functions}' ('a' with plural 'functions')",
    "summary-4: 'the sets of pairs of elements of countably infinite sets is also countable' ('sets' plural with 'is')",
    "summary-4: 'If this is possible, than a hypothetical enumeration' ('than' for 'then')",
    "summary-6: 'Function and constant symbols take a specified number of arguments.' ('predicate' symbols, not 'constant' symbols, take arguments)",
    "summary-7: 'relation symbols by relation on the domain' (missing plural 's': 'relations')",
    "summary-7: 'entailed by set of sentences~$\\Gamma$' (missing article 'a')",
    "summary-8: 'say $\\Gamma$ is \\emph{axiomatized} by~$\\Delta$ is $\\Gamma$ consists of' ('is' typo for 'if')",
    "summary-8: 'to (almost) prove every mathematical theorem' (parenthetical '(almost)' placed before 'prove' instead of 'every')",
    "summary-11: 'consists of a tree formulas' (missing 'of': 'tree of formulas')",
    "summary-11: 'any occurrences of~$!A$ as assumptions ... may be discharged, and is given a label' (plural 'occurrences' with singular verb 'is')",
    "summary-12: 'define a structure~$\\Struct{M}$ such that $\\Sat{M(\\Gamma^*)}{!A}$' (introduces $\\Struct{M}$ instead of $\\Struct{M(\\Gamma^*)}$)",
    "summary-14: 'Tape of a Turing machine' (capitalized 'Tape' mid-sentence)",
    "summary-14: 'We say a function $\\Nat \\to \\Nat$ is ... representation of~$f(n)$' (function name $f$ omitted in 'a function $\\Nat \\to \\Nat$')",
    "summary-15: direct questions 'can $X$ be accomplished using Turing machines.' and 'is there a Turing machine that can decide if a given sentence is valid or not.' end with periods instead of question marks",
    "glossary inverse: '$f^-1(y) =$' missing braces around exponent ($f^{-1}(y)$)",
    "glossary irreflexive, asymmetric: cite \\olref[sfr][rel][ord]{sec} instead of \\olref[sfr][rel][prp]{sec} where those properties are defined",
    "glossary cs (covered): cites \\olref[fol][syn][str]{sec} instead of \\olref[fol][syn][cov]{sec}",
    "glossary connected: 'if for all $x, y\\in A$ with $x \\neq y$, then either $Rxy$ or~$Ryx$' (missing verb in if-clause)",
    "glossary sentence: extra period before parenthetical '(see \\olref[fol][syn][fvs]{sec})'",
]

# the cover of the print version: the title of the translation takes three lines at the class default (50pt on 54pt) and
# pushes the subtitle 34.5pt down into the coloured band; 38pt on 42pt keeps it above (Claude fork 1, 21 Dec 2026)
COVER_PRINT = r'\renewcommand*{\OLPtitlecoverfont}{\fontsize{38pt}{42pt}\sffamily\bfseries}'
