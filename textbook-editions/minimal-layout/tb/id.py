# Himpunan, Logika, Komputasi: teks-teks khusus buku teks karya Richard Zach, dalam bahasa Indonesia
# (terjemahan oleh kecerdasan artifisial: Gemini 4 Neon, Google, dengan upaya ekstra tinggi / extra high effort)

LANGCODE = 'id'
SUMMARY = 'Ringkasan'
APPENDICES = 'Lampiran'
FIG = 'Gbr.'
GLOSSARY = 'Glosarium'
TITLE = 'Himpunan, Logika, Komputasi'
TITLE_SHORT = r'Himpunan, Logika\rlap{,}\\ Komputasi'
SUBTITLE = 'Pengantar Terbuka Metalogika'
VERSION = ('Musim Gugur 2025', 'F25')  # 22 Dec 2026, fork 1: his season translated, as in the other books and Pedro Lima's Portuguese
KEYWORDS = ['metalogika', 'logika orde pertama', 'teori himpunan', 'mesin Turing']
REMIXED = r'Diolah ulang oleh \OLPauthor'
AILINE = 'Terjemahan oleh kecerdasan artifisial (koleksi KokunoYumeto)'
AICOLOPHON = ('Terjemahan bahasa Indonesia yang dikerjakan oleh kecerdasan artifisial, tanpa tinjauan manusia '
              '(koleksi KokunoYumeto). Prakata, ringkasan bab, dan glosarium buku ini diterjemahkan oleh '
              'Gemini 4 Neon (Google) dengan upaya ekstra tinggi (extra high effort); model-model yang menerjemahkan '
              'bab-babnya dicantumkan dalam README terjemahan ini.')
TOKENS = ''
README_LINE = ('**Buku teks:** _[Himpunan, Logika, Komputasi](textbooks/sets-logic-computation)_, terjemahan dari _Sets, Logic, Computation_ karya Richard Zach: '
  '[versi layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-id/releases/latest/download/slc-screen-id.pdf), '
  '[versi cetak (PDF)](https://github.com/KokunoYumeto/OpenLogic-id/releases/latest/download/slc-print-id.pdf), '
  '[sampul (PDF)](https://github.com/KokunoYumeto/OpenLogic-id/releases/latest/download/slc-print-cover-id.pdf).')

PREFACE = r'''\chapter{Prakata}

Buku ini adalah pengantar metalogika, yang ditujukan terutama bagi
mahasiswa ilmu komputer dan filsafat. ``Metalogika'' disebut demikian
karena merupakan disiplin yang mempelajari logika itu sendiri. Logika
itu sendiri membahas kaidah-kaidah inferensi yang valid, dan versi
simbolis atau formalnya menyajikan kaidah-kaidah tersebut dengan
menggunakan bahasa formal, seperti bahasa logika proposisi dan logika
orde pertama. Metalogika menyelidiki sifat-sifat bahasa-bahasa tersebut
serta sifat-sifat kaidah inferensi yang benar yang menggunakannya.
Disiplin ini mempelajari topik-topik seperti cara memberi makna yang
tepat kepada ungkapan-ungkapan bahasa formal tersebut, cara membenarkan
kaidah-kaidah inferensi yang valid, serta apa saja sifat-sifat berbagai
sistem !!{derivation}, termasuk sifat-sifat komputasionalnya.
Pertanyaan-pertanyaan ini penting dan menarik pada dirinya sendiri,
karena bahasa dan sistem !!{derivation} yang diselidiki diterapkan di
banyak bidang yang berbeda---terutama dalam matematika, filsafat, ilmu
komputer, dan linguistik---tetapi juga berfungsi sebagai contoh tentang
cara mempelajari sistem formal secara umum. Bahasa-bahasa logis yang
kita pelajari di sini bukanlah satu-satunya yang diminati orang. Sebagai
contoh, para ahli linguistik dan filsuf tertarik pada bahasa yang jauh
lebih rumit daripada bahasa logika proposisi dan logika orde pertama,
sedangkan para ilmuwan komputer tertarik pada \emph{jenis} bahasa lain
yang sama sekali berbeda, seperti bahasa pemrograman. Dan metode-metode yang
kita bahas---cara memberikan semantik bagi bahasa formal, cara
membuktikan hasil tentang bahasa formal, cara menyelidiki sifat-sifat
bahasa formal---dapat diterapkan dalam kasus-kasus tersebut juga.

Seperti disiplin mana pun, metalogika memiliki sekumpulan hasil atau
fakta sekaligus khazanah metode dan teknik, dan teks ini mencakup
keduanya. Banyak mahasiswa tidak akan perlu mengetahui semua hasil yang
kita bahas di luar mata kuliah ini, tetapi mereka akan membutuhkan dan
menggunakan metode yang kita pakai untuk menetapkannya. Teorema
L\"owenheim--Skolem, misalnya, tidak sering muncul dalam ilmu komputer,
tetapi metode yang kita gunakan untuk membuktikannya sering muncul. Di
sisi lain, banyak hasil yang kita bahas memang relevan dengan perdebatan
tertentu, misalnya dalam filsafat ilmu dan metafisika. Mahasiswa
filsafat mungkin tidak perlu mampu membuktikan hasil-hasil ini di luar
mata kuliah ini, tetapi mereka perlu memahami apa saja hasil tersebut---dan
Anda baru benar-benar \emph{memahami} hasil-hasil ini apabila Anda telah
memikirkan secara mendalam definisi dan bukti yang diperlukan untuk
menetapkannya. Sebagian karena alasan-alasan inilah, hasil dan metode
yang dibahas dalam teks ini menjadi kajian yang dianjurkan---dalam
beberapa kasus bahkan diwajibkan---bagi mahasiswa ilmu komputer dan
filsafat.

Materi buku ini dibagi menjadi tiga bagian. \Olref[sfr][][]{part}
membahas teori himpunan. Logika dan metalogika secara historis berkaitan
sangat erat dengan apa yang disebut ``dasar-dasar matematika.''
Dasar-dasar matematika membahas bagaimana objek-objek matematis seperti
bilangan bulat, bilangan rasional dan bilangan real, fungsi, ruang, dan
sebagainya pada akhirnya harus dipahami. Teori himpunan memberikan satu
jawaban (ada jawaban-jawaban lain), sehingga teori himpunan dan logika
telah lama dipelajari berdampingan. Himpunan, relasi, dan fungsi juga
hadir di mana-mana dalam segala bentuk penyelidikan formal, tidak hanya
dalam matematika, tetapi juga dalam ilmu komputer dan di beberapa sudut
filsafat yang lebih teknis. Tentu saja, untuk merumuskan dan membuktikan
hasil tentang semantik dan teori bukti dalam logika serta dasar
komputabilitas, sangat penting memiliki terminologi yang dapat digunakan
untuk itu. Misalnya, kita akan membicarakan himpunan ungkapan, relasi
konsekuensi dan keterbuktian, interpretasi simbol predikat (yang
ternyata merupakan relasi), fungsi yang dapat dihitung, serta berbagai
relasi di antaranya dan konstruksi yang menggunakannya. Akan sangat baik
jika kita memiliki simbol ringkas untuk semua ini serta memikirkan
secara mendalam sifat-sifat umum himpunan, relasi, dan fungsi. Jika Anda
belum terbiasa berpikir secara matematis dan merumuskan bukti matematis,
anggaplah bagian pertama tentang teori himpunan sebagai tempat latihan:
semua definisi dasar akan diberikan, dan kita akan menyusun bukti yang
semakin rumit dengan menggunakannya. Perhatikan bahwa memahami
bukti-bukti ini---serta mampu menemukan dan merumuskannya sendiri---barangkali
lebih penting daripada memahami hasil-hasilnya, terutama pada bagian
pertama. Jika cara berpikir matematis merupakan hal baru bagi Anda,
penting bagi Anda untuk memikirkan contoh-contoh dan soal-soalnya secara
mendalam.

Namun demikian, pada bagian pertama kita akan menetapkan satu hasil
penting. Hasil ini---Teorema Cantor---bertumpu pada salah satu contoh
analisis konseptual paling mencolok yang dapat ditemukan di bidang ilmu
mana pun, yakni analisis Cantor tentang ketakhinggaan. Ketakhinggaan
telah membingungkan matematikawan maupun filsuf selama berabad-abad.
Hingga masa Cantor, tidak seorang pun tahu cara memikirkannya dengan
tepat. Banyak orang bahkan menganggap keliru untuk memikirkannya sama
sekali, dan meyakini bahwa gagasan tentang kumpulan tak hingga itu
sendiri tidak koheren. Cantor menjadikan ketakhinggaan suatu pokok
bahasan yang dapat kita tangani secara koheren, dan mengembangkan
seluruh teori tentang kumpulan tak hingga---serta bilangan tak hingga
yang dengannya kita dapat mengukur ukuran kumpulan tak hingga. Ia
menunjukkan bahwa terdapat tingkat-tingkat ketakhinggaan yang berbeda.
Teori bilangan ``transfinit'' ini indah dan rumit, dan kita tidak akan
membahasnya terlalu jauh; tetapi kita akan dapat menunjukkan bahwa ada
tingkat-tingkat ketakhinggaan yang berbeda, khususnya bahwa ada tingkat
ketakhinggaan ``terhitung'' dan ``takterhitung.'' Hasil ini memiliki
penerapan penting, tetapi juga sungguh merupakan jenis hasil yang
seharusnya diketahui oleh setiap matematikawan, ilmuwan komputer, dan
filsuf yang mumpuni.

Dalam \olref[fol][][]{part}, kita beralih ke logika orde pertama. Kita
akan mendefinisikan bahasa logika orde pertama dan semantiknya, yakni
apa itu struktur orde pertama dan kapan suatu kalimat logika orde
pertama benar dalam suatu struktur. Ini akan memungkinkan kita melakukan
dua hal penting: (1)~Kita dapat mendefinisikan, dengan ketepatan
matematis, kapan suatu kalimat merupakan konsekuensi logis dari kalimat
lain. (2)~Kita juga dapat menelaah bagaimana relasi-relasi yang
membentuk suatu struktur orde pertama dideskripsikan---dicirikan---oleh
kalimat-kalimat yang benar di dalamnya. Hal ini secara khusus membawa
kita pada pembahasan tentang metode aksiomatik, yaitu penggunaan
kalimat-kalimat bahasa orde pertama untuk mencirikan jenis-jenis
struktur tertentu. Teori bukti akan menjadi fokus kita berikutnya, dan
kita akan mempelajari versi asli kalkulus sekuen dan deduksi alami
sebagaimana didefinisikan pada tahun 1930-an oleh Gerhard Gentzen.
(Pengajar Anda mungkin memilih untuk hanya membahas salah satunya; dalam
hal itu setiap acuan pada ``!!{derivation}s'' dan ``!!{derivability}''
mengacu pada sistem mana pun yang dipilihnya.) Gagasan semantis tentang
konsekuensi dan gagasan sintaktis tentang !!{derivability} memberi kita
dua cara yang sama sekali berbeda untuk memperjelas gagasan bahwa suatu
kalimat dapat mengikuti dari beberapa kalimat lainnya. Teorema kesahihan
dan kelengkapan menghubungkan kedua pencirian ini. Secara khusus, kita
akan membuktikan teorema kelengkapan G\"odel, yang menyatakan bahwa
setiap kali suatu kalimat merupakan konsekuensi semantis dari beberapa
kalimat lainnya, kalimat itu juga !!{derivable} darinya. Rumusan yang
ekuivalen ialah: jika sekumpulan kalimat konsisten---dalam arti tidak
ada hal kontradiktif yang dapat dibuktikan darinya---maka terdapat suatu
struktur yang membuat semuanya benar.

Rumusan kedua dari teorema kelengkapan barangkali merupakan yang lebih
mengejutkan. Sekitar waktu G\"odel membuktikan hasil ini (pada tahun
1929), matematikawan Jerman David Hilbert terkenal memegang pandangan
bahwa konsistensi (yakni kebebasan dari kontradiksi) adalah satu-satunya
hal yang dituntut oleh eksistensi matematis. Dengan kata lain, setiap
kali seorang matematikawan dapat mendeskripsikan suatu struktur atau
kelas struktur secara koheren, ia berhak meyakini keberadaan struktur
semacam itu. Pada waktu itu, banyak orang menganggap gagasan ini tidak
masuk akal: hanya karena Anda dapat mendeskripsikan suatu struktur tanpa
berkontradiksi dengan diri sendiri, tentu tidak otomatis berarti bahwa
struktur semacam itu benar-benar ada. Namun, tepat itulah yang
dinyatakan oleh teorema kelengkapan G\"odel. Selain aspek yang
paradoksal---dan tentu saja menarik secara filosofis---ini, teorema
kelengkapan juga memiliki dua penerapan penting yang memungkinkan kita
membuktikan hasil-hasil lebih lanjut tentang keberadaan struktur yang
membuat kalimat-kalimat tertentu benar. Keduanya adalah teorema
kekompakan dan teorema L\"owenheim--Skolem.

Dalam \olref[tur][][]{part}, kita menghubungkan logika dengan
komputabilitas. Di sini pun ada kaitan historis: David Hilbert telah
mengajukan sebagai masalah mendasar dalam logika untuk menemukan suatu
metode mekanis yang dapat memutuskan, bagi suatu kalimat logika yang
diberikan, apakah kalimat itu memiliki bukti. Metode semacam itu tentu
saja ada untuk logika proposisi: kita cukup memeriksa semua tabel
kebenaran, dan karena jumlahnya hanya berhingga, metode tersebut pada
akhirnya menghasilkan jawaban yang benar. Metode langsung semacam itu
tidak mungkin dilakukan untuk logika orde pertama, karena jumlah
struktur yang mungkin tak hingga (dan struktur itu sendiri dapat tak
hingga). Para ahli logika bekerja selama bertahun-tahun untuk menemukan
metode yang lebih cerdik. Alonzo Church dan Alan Turing akhirnya
menetapkan bahwa tidak ada metode semacam itu. Untuk melakukan ini,
pertama-tama perlu diberikan definisi yang tepat tentang apa itu metode
mekanis secara umum. Seandainya suatu prosedur keputusan telah diusulkan,
kemungkinan besar prosedur itu akan dikenali sebagai metode efektif.
Untuk membuktikan bahwa tidak terdapat metode efektif, Anda harus
terlebih dahulu mendefinisikan ``metode efektif'' dan memberikan bukti
ketakmungkinan berdasarkan definisi tersebut. Inilah yang dilakukan
Turing: ia mengusulkan gagasan mesin Turing\footnote{Turing tentu saja
tidak menamainya demikian sendiri.} sebagai model matematis tentang apa
yang pada prinsipnya dapat dilakukan oleh suatu prosedur mekanis. Ini
adalah contoh lain dari \emph{analisis konseptual} atas suatu konsep
informal menggunakan perangkat matematis; dan bagi ilmu komputer,
barangkali ini memiliki tingkat kepentingan yang sama dengan analisis
Cantor tentang ketakhinggaan bagi matematika. Tugas besar terakhir kita
adalah pembuktian dua teorema ketakmungkinan: kita akan menunjukkan
bahwa apa yang disebut ``masalah penghentian'' tidak dapat diselesaikan
oleh mesin Turing, dan akhirnya bahwa ``masalah keputusan'' Hilbert
(untuk logika) juga tidak dapat diselesaikan.

Teks ini bersifat matematis dalam arti bahwa kita membahas definisi
matematis dan membuktikan hasil-hasil kita secara matematis. Namun, teks
ini tidak bersifat matematis dalam arti bahwa Anda memerlukan latar
belakang pengetahuan matematika yang luas. Tidak ada bagian dalam teks
ini yang memerlukan pengetahuan aljabar, trigonometri, atau kalkulus.
Kami juga telah berusaha secara khusus untuk tidak mensyaratkan
keakraban dengan cara kerja matematika: sesungguhnya, sebagian dari
tujuan buku ini adalah \emph{mengembangkan} jenis penalaran dan
keterampilan pembuktian yang diperlukan untuk memahami dan membuktikan
hasil-hasil kita. Susunan teks ini mengikuti konvensi matematika karena
satu alasan: konvensi tersebut dikembangkan karena kejelasan dan
ketepatan sangatlah penting, sehingga, misalnya, sangat penting untuk
mengetahui kapan sesuatu ditegaskan sebagai kesimpulan suatu argumen,
diajukan sebagai alasan bagi hal lain, atau dimaksudkan untuk
memperkenalkan kosakata baru. Karena itu, kita mengikuti konvensi
matematika dan melabeli bagian-bagian teks sebagai ``definisi'' jika
digunakan untuk memperkenalkan terminologi atau simbol baru; dan sebagai
``teorema,'' ``proposisi,'' ``lema,'' atau ``akibat'' ketika kita
mencatat suatu hasil atau temuan. Di luar konvensi-konvensi ini, kita
akan menggunakan metode pembuktian logis yang mungkin sudah akrab dari
mata kuliah logika pertama, dan kita juga akan menggunakan secara luas
metode \emph{induksi} untuk membuktikan hasil-hasil. Dua bab dalam
lampiran dikhususkan untuk metode-metode pembuktian ini.

\paragraph{Catatan bagi pengajar} Materi dalam buku ini cocok untuk mata
kuliah kedua satu semester dalam logika formal. Saya membahasnya dalam
12 minggu pada mata kuliah Logic~II yang diajarkan di University of
Calgary, meskipun saya tidak membahas semuanya serinci yang ada dalam
buku ini. Misalnya, saya biasanya hanya membahas deduksi alami, dan
melewatkan bukti terperinci kelengkapan untuk identitas. Mahasiswa telah
mengambil Logic~I, yang biasanya diajarkan menggunakan
\emph{\href{https://forallx.openlogicproject.org}{forall x: Calgary}},
yang memakai aturan deduksi alami yang sama, hanya saja dalam format
Fitch.

Versi terbaru buku ini tersedia dalam bentuk PDF di
\href{https://slc.openlogicproject.org}{slc.openlogicproject.org},
tetapi sering berubah. Lisensi CC BY memberi Anda hak untuk mengunduh
dan mendistribusikan buku ini sendiri. Untuk memastikan bahwa semua
mahasiswa Anda memiliki versi buku yang sama selama semester Anda
menggunakannya, Anda sebaiknya melakukannya: unggah PDF yang Anda
putuskan untuk dipakai ke LMS Anda alih-alih sekadar memberi mahasiswa
tautannya. Anda juga bebas mencetak PDF tersebut melalui toko buku
kampus Anda, meskipun sebagian toko buku dapat membeli dan menyediakan
stok buku sampul tipis yang tersedia di Amazon.

Sintaksis, semantik, dan sistem bukti bagi logika orde pertama didukung
oleh aplikasi perangkat lunak pengajaran logika daring gratis karya
Graham Leach-Krouse, yaitu \emph{Carnap}
(\href{https://carnap.io}{carnap.io}). Aplikasi ini memungkinkan
pengumpulan dan penilaian otomatis atas latihan-latihan seperti
!!{derivation}s deduksi alami dan kalkulus sekuen, penyediaan struktur
bagi teori-teori sederhana, serta latihan penyimbolan. Tersedia pula
simulator mesin Turing di
\href{https://turing.openlogicproject.org}{turing.openlogicproject.org}
yang dapat digunakan untuk mengilustrasikan materi dalam
\olref[tur][][]{part}. Contoh-contoh di sana sudah tersedia dan dimuat
sebelumnya di dalam simulator tersebut.
'''

SUMMARIES = {
1: r'''Sebuah \emph{himpunan} adalah kumpulan objek, yaitu anggota-anggota
himpunan tersebut. Kita menulis $x \in A$ jika $x$~adalah anggota dari~$A$.
Himpunan bersifat \emph{ekstensional}---himpunan sepenuhnya ditentukan
oleh anggota-anggotanya. Himpunan ditentukan dengan \emph{mencantumkan}
anggota-anggotanya secara eksplisit atau dengan memberikan suatu sifat
yang dimiliki bersama oleh anggota-anggotanya (\emph{abstraksi}).
Ekstensionalitas berarti bahwa urutan atau cara mencantumkan ataupun
menentukan anggota suatu himpunan tidak berpengaruh. Untuk membuktikan
bahwa $A$ dan~$B$ adalah himpunan yang sama ($A = B$), kita harus
membuktikan bahwa setiap anggota dari~$X$ adalah anggota dari~$Y$ dan
sebaliknya.

Himpunan-himpunan penting mencakup bilangan asli ($\Nat$), bilangan
bulat ($\Int$), bilangan rasional ($\Rat$), dan bilangan real ($\Real$),
serta \emph{untai} ($X^*$) dan \emph{barisan} tak hingga ($X^\omega$)
dari objek-objek. $A$~adalah \emph{himpunan bagian} dari $B$,
$A \subseteq B$, jika setiap anggota dari $A$ juga merupakan anggota
dari~$B$. Kumpulan semua himpunan bagian dari suatu himpunan~$B$ itu
sendiri merupakan himpunan, yaitu \emph{himpunan kuasa} $\Pow{B}$ dari~$B$.
Kita dapat membentuk \emph{gabungan} $A \cup B$ dan \emph{irisan}
$A \cap B$ dari himpunan-himpunan. Suatu \emph{pasangan terurut}
$\tuple{x, y}$ terdiri atas dua objek $x$ dan~$y$, tetapi dalam urutan
tertentu tersebut. Pasangan $\tuple{x, y}$ dan $\tuple{y, x}$ merupakan
pasangan yang berbeda (kecuali jika $x = y$). Himpunan semua pasangan
$\tuple{x, y}$ dengan $x \in A$ dan $y \in B$ disebut \emph{hasil kali
Kartesius}~$A \times B$ dari $A$ dan $B$. Kita menulis $A^2$ untuk
$A \times A$; jadi, misalnya, $\Nat^2$ adalah himpunan pasangan bilangan
asli.
''',
2: r'''Suatu \emph{relasi}~$R$ pada himpunan~$A$ adalah suatu cara untuk
menghubungkan anggota-anggota~$A$. Kita menulis $Rxy$ jika relasi itu
\emph{berlaku} antara $x$ dan~$y$. Secara formal, kita dapat memandang
$R$ sebagai himpunan pasangan $\tuple{x,y} \in A^2$ sedemikian sehingga
$Rxy$. Lebih kecil daripada, lebih besar daripada, sama dengan, habis
membagi, sama panjang dengan, merupakan himpunan bagian dari, dan
berukuran sama dengan merupakan contoh-contoh penting relasi (pada
himpunan bilangan, untai, atau himpunan). \emph{Graf} merupakan cara
umum untuk merepresentasikan relasi secara visual. Namun, graf juga
dapat dipandang sebagai suatu relasi biner (relasi \emph{busur}) bersama
himpunan \emph{simpul} yang mendasarinya.

Beberapa relasi memiliki ciri-ciri tertentu yang membuatnya sangat
menarik atau berguna. Suatu relasi~$R$ bersifat \emph{refleksif} jika
segala sesuatu berelasi-$R$ dengan dirinya sendiri; \emph{simetris},
jika bersama $Rxy$ berlaku pula $Ryx$ untuk sebarang $x$ dan $y$; dan
\emph{transitif} jika $Rxy$ dan $Ryz$ menjamin~$Rxz$. Relasi yang
memiliki ketiga sifat ini disebut \emph{relasi ekuivalensi}. Suatu
relasi bersifat \emph{antisimetris} jika $Rxy$ dan $Ryx$ menjamin~$x=y$.
\emph{Urutan parsial} adalah relasi yang refleksif, antisimetris, dan
transitif. Suatu \emph{urutan linear} adalah sebarang urutan parsial
yang memenuhi bahwa untuk sebarang $x$ dan~$y$, berlaku $Rxy$ atau $x=y$
atau $Ryx$. (Secara umum, relasi dengan sifat ini disebut
\emph{terhubung}.)

Karena relasi adalah himpunan (pasangan), relasi dapat dioperasikan
sebagaimana himpunan (misalnya, kita dapat membentuk gabungan dan irisan
relasi). Kita juga dapat merangkainya bersama (\emph{hasil kali
relatif}~$R \mid S$). Jika kita membentuk hasil kali relatif~$R$ dengan
dirinya sendiri sebanyak sebarang kali, kita memperoleh \emph{penutupan
transitif}~$R^+$ dari~$R$.
''',
3: r'''Suatu \emph{fungsi}~$f\colon A \to B$ memetakan setiap anggota dari
\emph{domain}~$A$ ke satu anggota unik dari \emph{kodomain}~$B$. Jika
$x \in A$, kita menyebut $y$ yang menjadi peta~$x$ oleh~$f$ sebagai
\emph{nilai}~$f(x)$ dari $f$~untuk \emph{argumen}~$x$. Jika $A$ adalah
himpunan pasangan, kita dapat menganggap fungsi~$f$ menerima dua
argumen. \emph{Daerah hasil}~$\ran{f}$ dari~$f$ adalah himpunan bagian
dari~$B$ yang terdiri atas semua nilai~$f$.

Jika $\ran{f} = B$, maka $f$ disebut \emph{surjektif}. Nilai~$f(x)$
bersifat unik dalam arti bahwa $f$ memetakan $x$ ke hanya satu $f(x)$,
tidak pernah lebih dari satu. Jika $f(x)$ juga unik dalam arti bahwa
tidak ada dua argumen berbeda yang dipetakan ke nilai yang sama, $f$
disebut \emph{injektif}. Fungsi yang sekaligus injektif dan surjektif
disebut \emph{bijektif}.

Fungsi bijektif mempunyai \emph{fungsi invers}~$f^{-1}$ yang unik.
Fungsi juga dapat dirangkai bersama: fungsi $(g \circ f)$ adalah
\emph{komposisi} dari $f$ dengan $g$. Komposisi fungsi-fungsi injektif
bersifat injektif, komposisi fungsi-fungsi surjektif bersifat surjektif,
dan $(f^{-1} \circ f)$ adalah fungsi identitas.

Jika kita melonggarkan syarat bahwa $f$ harus memiliki nilai untuk
setiap $x \in A$, kita memperoleh gagasan \emph{fungsi parsial}. Jika
$f\colon A \pto B$ bersifat parsial, kita mengatakan $f(x)$
\emph{terdefinisi}, $f(x) \fdefined$, jika $f$ memiliki nilai untuk
argumen~$x$, dan jika tidak, kita mengatakan bahwa $f(x)$ \emph{tidak
terdefinisi}, $f(x) \fundefined$. Setiap fungsi (parsial)~$f$ berkaitan
dengan \emph{graf}~$R_f$ dari $f$, yaitu relasi yang berlaku jika dan
hanya jika $f(x) = y$.
''',
4: r'''Ukuran suatu himpunan~$A$ dapat diukur dengan suatu bilangan asli jika
himpunan itu berhingga, dan ukuran-ukurannya dapat dibandingkan dengan
membandingkan bilangan-bilangan tersebut. Jika himpunan bersifat tak
hingga, persoalannya lebih rumit. Tingkat ketakhinggaan pertama adalah
tingkat himpunan \emph{terhitung tak hingga}. Suatu himpunan~$A$
terhitung jika anggota-anggotanya dapat disusun dalam suatu
\emph{enumerasi}, yakni daftar tak hingga satu arah, yaitu apabila
terdapat fungsi surjektif~$f\colon \PosInt \to A$. Himpunan itu
terhitung tak hingga jika terhitung tetapi tidak berhingga. \emph{Metode
zig-zag} Cantor menunjukkan bahwa himpunan pasangan anggota dari
himpunan-himpunan terhitung tak hingga juga terhitung; dan ini dapat
digunakan untuk menunjukkan bahwa bahkan himpunan bilangan
rasional~$\Rat$ juga terhitung.

Akan tetapi, ada himpunan tak hingga yang tidak terhitung: himpunan
semacam ini disebut \emph{takterhitung}. Ada dua cara untuk menunjukkan
bahwa suatu himpunan takterhitung: secara langsung, dengan menggunakan
\emph{argumen diagonalisasi}, atau dengan \emph{reduksi}. Untuk
memberikan argumen diagonalisasi, kita mengandaikan bahwa himpunan~$A$
yang dimaksud bersifat terhitung, lalu menggunakan suatu enumerasi
hipotetis untuk mendefinisikan suatu anggota~$A$ yang, tepat berdasarkan
cara kita mendefinisikannya, dijamin berbeda dari setiap anggota dalam
enumerasi tersebut. Jadi, enumerasi itu ternyata tidak mungkin merupakan
enumerasi atas seluruh~$A$, dan kita telah menunjukkan bahwa tidak
mungkin ada enumerasi dari~$A$. Reduksi menunjukkan bahwa $A$
takterhitung dengan memasangkan setiap anggota~$A$ secara surjektif
dengan suatu anggota dari suatu himpunan~$B$ yang telah diketahui
takterhitung. Jika hal ini mungkin dilakukan, maka suatu enumerasi
hipotetis dari $A$ akan menghasilkan enumerasi dari~$B$. Karena $B$
takterhitung, tidak mungkin ada enumerasi dari~$A$.

Secara umum, himpunan tak hingga dapat dibandingkan menurut ukurannya:
$A$ dan $B$ berukuran sama, atau \emph{berkardinalitas sama}, jika
terdapat bijeksi di antara keduanya. Kita juga dapat mendefinisikan
bahwa $A$ tidak lebih besar daripada~$B$ ($\cardle{A}{B}$) jika terdapat
fungsi injektif dari $A$ ke~$B$. Berdasarkan Teorema Schr\"oder-Bernstein,
hal ini sesungguhnya memberikan suatu urutan ukuran bagi himpunan tak
hingga. Terakhir, \emph{Teorema Cantor} menyatakan bahwa untuk sebarang
$A$, $\cardless{A}{\Pow{A}}$. Ini merupakan perumuman dari hasil kita
bahwa $\Pow{\PosInt}$ takterhitung, dan menunjukkan bahwa bukan hanya
ada dua, melainkan tak hingga banyaknya tingkat ketakhinggaan.
''',
6: r'''Suatu \emph{bahasa orde pertama} terdiri atas simbol \emph{konstanta},
simbol \emph{fungsi}, dan simbol \emph{predikat}. Simbol fungsi dan
simbol konstanta menerima jumlah argumen tertentu. Dalam \emph{bahasa
aritmetika}, misalnya, kita memiliki satu simbol konstanta~$\Obj 0$,
satu simbol fungsi satu-tempat~$\prime$, dua simbol fungsi
dua-tempat~$+$ dan $\times$, serta satu simbol predikat dua-tempat~$<$.
Dari \emph{variabel} serta simbol konstanta dan simbol fungsi, kita
membentuk \emph{suku-suku} suatu bahasa. Dari suku-suku suatu bahasa
bersama simbol-simbol predikatnya, serta \emph{simbol identitas}~$\eq$,
kita membentuk \emph{formula-formula atomik}. Selanjutnya, dari
formula-formula atomik tersebut, dengan menggunakan penghubung logis
$\lnot$, $\lor$, $\land$, $\lif$, $\liff$ serta kuantor $\lforall$ dan
$\lexists$, kita membentuk formula-formulanya. Karena kita berhati-hati
untuk selalu menyertakan tanda kurung yang diperlukan dalam proses
pembentukan suku dan formula, selalu ada tepat satu cara untuk membaca
suatu formula. Hal ini memungkinkan kita mendefinisikan berbagai hal
melalui induksi pada struktur formula.

Kemunculan variabel dalam formula kadang-kadang diatur oleh kuantor yang
bersesuaian: jika suatu variabel muncul dalam \emph{lingkup} suatu
kuantor, kemunculan itu dianggap \emph{terikat}, sedangkan jika tidak,
dianggap \emph{bebas}. Semua konsep ini memiliki definisi induktif, dan
kita juga mendefinisikan secara induktif operasi \emph{substitusi} suatu
suku untuk suatu variabel dalam sebuah formula. Formula tanpa kemunculan
variabel bebas disebut \emph{kalimat}.
''',
7: r'''\emph{Semantik} bagi suatu bahasa orde pertama diberikan oleh suatu
\emph{struktur} bagi bahasa tersebut. Struktur terdiri atas suatu
\emph{domain}, dan anggota-anggota domain tersebut ditetapkan kepada
setiap simbol konstanta. Simbol fungsi diinterpretasikan oleh fungsi dan
simbol relasi oleh relasi pada domain. Suatu fungsi dari himpunan
variabel ke domain disebut \emph{penugasan variabel}. Relasi
\emph{keterpenuhan} menghubungkan struktur, penugasan variabel, dan
formula; $\Sat{M}{!A}[s]$ didefinisikan melalui induksi pada struktur~$!A$.
$\Sat{M}{!A}[s]$ hanya bergantung pada interpretasi simbol-simbol yang
benar-benar muncul dalam~$!A$, dan khususnya tidak bergantung pada $s$
jika $!A$ tidak memuat variabel bebas. Jadi, jika $!A$ adalah kalimat,
$\Sat{M}{!A}$ jika $\Sat{M}{!A}[s]$ untuk suatu (atau semua)~$s$.

Relasi keterpenuhan merupakan dasar bagi semua gagasan semantis. Suatu
kalimat \emph{valid}, $\Sat{{}}{!A}$, jika kalimat itu terpenuhi dalam
setiap struktur. Suatu kalimat $!A$ \emph{diakibatkan} oleh suatu
himpunan kalimat~$\Gamma$, $\Gamma \Entails !A$, jika dan hanya jika
$\Sat{M}{!A}$ untuk semua $\Struct{M}$ yang memenuhi setiap kalimat
dalam~$\Gamma$. Suatu himpunan~$\Gamma$ \emph{dapat dipenuhi} jika dan
hanya jika ada suatu struktur yang memenuhi setiap kalimat dalam~$\Gamma$,
sedangkan jika tidak, \emph{tak dapat dipenuhi}. Gagasan-gagasan ini
saling berhubungan, misalnya $\Gamma \Entails !A$ jika dan hanya jika
$\Gamma \cup \{\lnot !A\}$ tak dapat dipenuhi.
''',
8: r'''Himpunan kalimat dalam arti tertentu mendeskripsikan struktur-struktur
tempat kalimat-kalimat itu bersama-sama benar; struktur-struktur ini
adalah \emph{model-modelnya}. Sebaliknya, jika kita memulai dari suatu
struktur atau himpunan struktur, kita mungkin tertarik pada himpunan
kalimat yang menjadikan struktur-struktur tersebut sebagai modelnya;
inilah \emph{teori} dari struktur atau himpunan struktur tersebut.
Setiap himpunan kalimat semacam itu memiliki sifat bahwa setiap kalimat
yang diakibatkannya sudah berada di dalam himpunan tersebut;
himpunan-himpunan itu bersifat \emph{tertutup}. Secara lebih umum, kita
menyebut himpunan $\Gamma$ suatu teori jika himpunan itu tertutup
terhadap perikutan, dan mengatakan bahwa $\Gamma$ \emph{diaksiomatisasi}
oleh~$\Delta$ jika $\Gamma$ terdiri atas semua kalimat yang diakibatkan
oleh~$\Delta$.

Matematika menyajikan banyak contoh teori, misalnya teori urutan linear,
teori grup, atau teori-teori aritmetika, seperti teori yang
diaksiomatisasi oleh aksioma-aksioma Peano. Namun, ada pula banyak
contoh teori penting dalam disiplin lain, misalnya basis data relasional
dapat dipandang sebagai teori, dan metafisika membahas teori-teori
relasi bagian-dari yang dapat diaksiomatisasi.

Satu pertanyaan penting ketika merumuskan suatu teori untuk dikaji ialah
apakah bahasanya cukup ekspresif sehingga memungkinkan kita merumuskan
segala hal yang ingin dibicarakan oleh teori itu, dan pertanyaan lainnya
ialah apakah teori itu cukup kuat untuk membuktikan apa yang ingin kita
buktikan dengannya. Untuk \emph{mengungkapkan} suatu relasi, kita
memerlukan formula dengan jumlah variabel bebas yang sesuai. Dalam
\emph{teori himpunan}, kita hanya memiliki $\in$ sebagai simbol relasi,
tetapi simbol itu memungkinkan kita mengungkapkan $x \subseteq y$ dengan
menggunakan $\lforall[u][(u \in x \lif u \in y)]$. \emph{Teori himpunan
Zermelo--Fraenkel}~$\Log{ZFC}$, sesungguhnya, cukup kuat baik untuk
mengungkapkan (hampir) setiap klaim matematis maupun untuk (hampir)
membuktikan setiap teorema matematis menggunakan segelintir aksioma dan
rangkaian definisi yang semakin rumit seperti definisi~$\subseteq$.
''',
10: r'''\emph{Sistem bukti} menyediakan metode yang sepenuhnya sintaktis untuk
mencirikan konsekuensi dan kompatibilitas di antara kalimat-kalimat.
\emph{Kalkulus sekuen} adalah salah satu sistem bukti semacam itu. Suatu
\emph{derivasi} di dalamnya terdiri atas pohon sekuen (sebuah sekuen
$\Gamma \Sequent \Delta$ terdiri atas dua barisan formula yang
dipisahkan oleh~$\Sequent$). Sekuen-sekuen paling atas dalam suatu
!!a{derivation} adalah \emph{sekuen awal} berbentuk $!A \Sequent !A$.
Semua sekuen lainnya, agar !!{derivation} itu benar, harus dibenarkan
secara tepat oleh salah satu dari sejumlah \emph{aturan inferensi}.
Aturan-aturan ini hadir berpasangan: satu aturan untuk beroperasi di
sisi kiri dan satu di sisi kanan sekuen bagi setiap penghubung dan
kuantor. Misalnya, jika suatu sekuen $\Gamma \Sequent \Delta, !A \lif !B$
dibenarkan oleh aturan $\RightR{\lif}$, sekuen sebelumnya (\emph{premisnya})
harus berupa $!A, \Gamma \Sequent \Delta, !B$. Beberapa aturan juga
memungkinkan urutan atau jumlah kalimat dalam suatu sekuen dimanipulasi,
misalnya aturan \RightR{\Exchange} memungkinkan dua formula di sisi
kanan suatu sekuen dipertukarkan.

Jika terdapat !!a{derivation} untuk sekuen $\quad \Sequent !A$, kita
mengatakan bahwa $!A$ adalah \emph{teorema} dan menulis~$\Proves !A$.
Jika terdapat !!a{derivation} untuk $\Gamma_0 \Sequent !A$ dengan setiap
$!B$ dalam $\Gamma_0$ berada dalam~$\Gamma$, kita mengatakan bahwa $!A$
\emph{dapat diturunkan dari}~$\Gamma$ dan menulis $\Gamma \Proves !A$.
Jika terdapat !!a{derivation} untuk $\Gamma_0 \Sequent \quad$ dengan
setiap $!B$ dalam $\Gamma_0$ berada dalam~$\Gamma$, kita mengatakan
bahwa $\Gamma$ \emph{tak konsisten}, sedangkan jika tidak,
\emph{konsisten}. Gagasan-gagasan ini saling berhubungan, misalnya
$\Gamma \Proves !A$ jika dan hanya jika $\Gamma \cup \{\lnot !A\}$ tak
konsisten. Gagasan-gagasan ini juga berhubungan dengan gagasan semantis
yang bersesuaian, misalnya jika $\Gamma \Proves !A$, maka
$\Gamma \Entails !A$. Sifat sistem bukti ini---apa yang dapat diturunkan
dari $\Gamma$ dijamin diakibatkan oleh~$\Gamma$---disebut
\emph{kesahihan}. \emph{Teorema kesahihan} dibuktikan melalui induksi
pada panjang !!{derivation}s, dengan menunjukkan bahwa setiap inferensi
tunggal mempertahankan validitas sekuen kesimpulan asalkan sekuen-sekuen
premisnya valid.
''',
11: r'''\emph{Sistem bukti} menyediakan metode yang sepenuhnya sintaktis untuk
mencirikan konsekuensi dan kompatibilitas di antara kalimat-kalimat.
\emph{Deduksi alami} adalah salah satu sistem bukti semacam itu. Suatu
\emph{derivasi} di dalamnya terdiri atas pohon formula. Formula-formula
paling atas dalam suatu !!a{derivation} adalah \emph{asumsi}. Semua
formula lainnya, agar !!{derivation} itu benar, harus dibenarkan secara
tepat oleh salah satu dari sejumlah \emph{aturan inferensi}.
Aturan-aturan ini hadir berpasangan: satu aturan introduksi dan satu
aturan eliminasi bagi setiap penghubung dan kuantor. Misalnya, jika
suatu formula~$!A$ dibenarkan oleh aturan $\Elim{\lif}$, formula-formula
sebelumnya (\emph{premis-premisnya}) harus berupa $!B \lif !A$ dan $!B$
(untuk suatu~$!B$). Beberapa aturan inferensi juga memungkinkan asumsi
untuk \emph{dilepaskan}. Misalnya, jika $!A \lif !B$ disimpulkan dari
$!B$ menggunakan $\Intro{\lif}$, setiap kemunculan~$!A$ sebagai asumsi
dalam !!{derivation} yang menuju premis~$!B$ dapat dilepaskan, dan
diberi label yang juga dicatat pada inferensi tersebut.

Jika terdapat !!a{derivation} dengan formula akhir~$!A$ dan semua asumsi
dilepaskan, kita mengatakan bahwa $!A$ adalah \emph{teorema} dan
menulis~$\Proves !A$. Jika semua asumsi yang belum dilepaskan berada
dalam suatu himpunan~$\Gamma$, kita mengatakan bahwa $!A$ \emph{dapat
diturunkan dari}~$\Gamma$ dan menulis $\Gamma \Proves !A$. Jika
$\Gamma \Proves \lfalse$, kita mengatakan bahwa $\Gamma$ \emph{tak
konsisten}, sedangkan jika tidak, \emph{konsisten}. Gagasan-gagasan ini
saling berhubungan, misalnya $\Gamma \Proves !A$ jika dan hanya jika
$\Gamma \cup \{\lnot !A\}$ tak konsisten. Gagasan-gagasan ini juga
berhubungan dengan gagasan semantis yang bersesuaian, misalnya jika
$\Gamma \Proves !A$, maka $\Gamma \Entails !A$. Sifat sistem bukti
ini---apa yang dapat diturunkan dari $\Gamma$ dijamin diakibatkan
oleh~$\Gamma$---disebut \emph{kesahihan}. \emph{Teorema kesahihan}
dibuktikan melalui induksi pada panjang !!{derivation}s, dengan
menunjukkan bahwa setiap inferensi tunggal mempertahankan perikutan
kesimpulannya dari asumsi-asumsi terbuka asalkan premis-premisnya
diakibatkan oleh asumsi-asumsinya yang belum dilepaskan.
''',
12: r'''\emph{Teorema kelengkapan} merupakan kebalikan dari \emph{teorema
kesahihan}. Dalam satu bentuk, teorema ini menyatakan bahwa jika
$\Gamma \Entails !A$, maka $\Gamma \Proves !A$; dalam bentuk lain, bahwa
jika $\Gamma$ konsisten, maka himpunan itu dapat dipenuhi. Kita telah
membuktikan bentuk kedua (dan menurunkan bentuk pertama dari bentuk
kedua). Buktinya rumit dan memerlukan sejumlah langkah. Kita memulai
dengan suatu himpunan konsisten~$\Gamma$. Pertama, kita menambahkan tak
hingga banyaknya simbol konstanta baru~$c_i$ serta formula-formula
berbentuk $\lexists[x][!A(x)] \lif !A(c)$, tempat setiap formula~$!A(x)$
dengan satu variabel bebas dalam bahasa yang diperluas dipasangkan
dengan salah satu konstanta baru tersebut. Ini menghasilkan suatu
himpunan kalimat konsisten yang \emph{jenuh} dan memuat~$\Gamma$.
Himpunan itu tetap konsisten. Sekarang kita mengambil himpunan tersebut
dan memperluasnya menjadi suatu \emph{himpunan lengkap dan konsisten}.
Himpunan lengkap dan konsisten memiliki sifat yang bagus bahwa untuk
sebarang kalimat~$!A$, entah $!A$ atau $\lnot !A$ berada dalam himpunan
tersebut (tetapi tidak pernah keduanya). Karena kita memulai dari
himpunan yang jenuh, kita kini memiliki himpunan kalimat~$\Gamma^*$ yang
jenuh, lengkap, dan konsisten yang memuat~$\Gamma$. Dari himpunan ini
kini dimungkinkan untuk mendefinisikan suatu struktur~$\Struct{M}$
sedemikian sehingga $\Sat{M(\Gamma^*)}{!A}$ jika dan hanya jika
$!A \in \Gamma^*$. Secara khusus, $\Sat{M(\Gamma^*)}{\Gamma}$, yakni
$\Gamma$ dapat dipenuhi. Jika $=$ hadir, konstruksinya sedikit lebih
kompleks.

Dua akibat penting mengikuti dari teorema kelengkapan. \emph{Teorema
kekompakan} menyatakan bahwa $\Gamma \Entails !A$ jika dan hanya jika
$\Gamma_0 \Entails !A$ untuk suatu $\Gamma_0 \subseteq \Gamma$ yang
berhingga. Rumusan yang ekuivalen ialah bahwa $\Gamma$ dapat dipenuhi
jika dan hanya jika setiap $\Gamma_0 \subseteq \Gamma$ yang berhingga
dapat dipenuhi. Teorema kekompakan berguna untuk membuktikan keberadaan
struktur dengan sifat-sifat tertentu. Misalnya, kita dapat menggunakannya
untuk menunjukkan bahwa ada model tak hingga bagi setiap teori yang
memiliki model berhingga berukuran besar sebarang. Ini khususnya berarti
bahwa keberhinggaan tidak dapat diungkapkan dalam logika orde pertama.
Akibat kedua, \emph{Teorema L\"owenheim--Skolem}, menyatakan bahwa
setiap $\Gamma$ yang dapat dipenuhi memiliki model yang terhitung. Pada
gilirannya, ini menunjukkan bahwa ketakterhitungan tidak dapat
diungkapkan dalam logika orde pertama.
''',
14: r'''Suatu \emph{mesin Turing} adalah semacam mekanisme komputasi yang
diidealkan. Mesin ini terdiri atas sebuah \emph{pita} yang tak hingga ke
satu arah, terbagi atas petak-petak, dan setiap petak dapat memuat
sebuah \emph{simbol} dari suatu alfabet yang telah ditentukan
sebelumnya. Mesin beroperasi dengan menggerakkan sebuah \emph{kepala
baca-tulis} sepanjang pita. Mesin juga dapat berada dalam salah satu
dari sejumlah \emph{keadaan} yang telah ditentukan sebelumnya. Tindakan
kepala baca-tulis ditentukan oleh suatu himpunan instruksi; setiap
instruksi bergantung pada apakah mesin berada dalam keadaan tertentu dan
membaca simbol tertentu, serta menetapkan simbol mana yang akan ditulis
mesin pada petak saat ini, apakah kepala baca-tulis akan bergerak satu
petak ke kiri, ke kanan, atau tetap di tempat, dan ke keadaan mana mesin
akan berpindah. Jika pita memuat suatu \emph{masukan} tertentu, yang
direpresentasikan sebagai barisan simbol pada pita, dan mesin ditempatkan
pada keadaan awal yang ditentukan dengan kepala baca-tulis membaca petak
paling kiri dari masukan, himpunan instruksi akan menentukan langkah demi
langkah suatu barisan \emph{konfigurasi} mesin: isi pita, posisi kepala
baca-tulis, dan keadaan mesin. Apabila mesin menjumpai konfigurasi yang
himpunan instruksinya tidak memuat instruksi bagi kombinasi simbol yang
dibaca dan keadaan saat ini, mesin \emph{berhenti}, dan isi pita menjadi
\emph{keluaran}.

Bilangan dapat direpresentasikan dengan sangat mudah sebagai barisan
goresan pada pita mesin Turing. Kita mengatakan suatu fungsi
$\Nat \to \Nat$ \emph{dapat dihitung oleh mesin Turing} jika terdapat
mesin Turing yang, setiap kali dijalankan pada representasi uner dari~$n$
sebagai masukan, pada akhirnya berhenti dengan pitanya memuat
representasi uner dari~$f(n)$ sebagai keluaran. Banyak fungsi aritmetis
yang dikenal dapat dengan mudah (atau tidak begitu mudah) ditunjukkan
dapat dihitung oleh mesin Turing. Banyak model komputasi lain selain
mesin Turing telah diusulkan; dan selalu ternyata bahwa fungsi-fungsi
aritmetis yang dapat dihitung di sana juga dapat dihitung oleh mesin
Turing. Hal ini dipandang sebagai dukungan bagi \emph{Tesis
Church--Turing}, bahwa setiap fungsi aritmetis yang dapat dihitung
secara efektif dapat dihitung oleh mesin Turing.
''',
15: r'''Mesin Turing ditentukan oleh himpunan instruksinya, yang merupakan
himpunan berhingga dari tupel-5 (untuk setiap keadaan dan simbol yang
dibaca, menetapkan keadaan baru, simbol yang ditulis, dan gerakan
kepala). Himpunan berhingga dari tupel-5 bersifat terhitung, sehingga
ada cara untuk mengaitkan sebuah bilangan dengan setiap himpunan
instruksi mesin Turing. \emph{Indeks} suatu mesin Turing adalah bilangan
yang dikaitkan dengan himpunan instruksinya berdasarkan suatu skema
tetap semacam itu. Dengan cara ini, kita dapat ``membicarakan'' mesin
Turing secara tidak langsung---dengan membicarakan indeks-indeksnya.

Satu masalah penting mengenai perilaku mesin Turing adalah apakah mesin
tersebut pada akhirnya berhenti. Misalkan $h(e, n)$ adalah fungsi yang
bernilai $1$ jika mesin Turing dengan indeks~$e$ berhenti ketika
dijalankan pada masukan~$n$, dan bernilai $0$ jika tidak. Fungsi ini
disebut \emph{fungsi penghentian}. Pertanyaan apakah fungsi penghentian
itu sendiri dapat dihitung oleh mesin Turing disebut \emph{masalah
penghentian}. Jawabannya tidak: masalah penghentian tidak dapat
diselesaikan. Hal ini ditetapkan dengan menggunakan argumen
diagonalisasi.

Masalah penghentian hanyalah satu contoh dari kelas masalah yang lebih
luas yang berbentuk ``dapatkah $X$ dicapai menggunakan mesin Turing?''
Masalah sentral lainnya dalam logika adalah \emph{masalah keputusan bagi
logika orde pertama}: adakah mesin Turing yang dapat memutuskan apakah
suatu kalimat yang diberikan valid atau tidak? Masalah terkenal ini juga
diselesaikan secara negatif: masalah keputusan tidak dapat diselesaikan.
Hal ini ditetapkan melalui argumen reduksi: kita dapat mengaitkan dengan
setiap mesin Turing~$M$ dan masukan~$w$ suatu kalimat orde
pertama~$T(M, w) \lif E(M, w)$ yang valid jika dan hanya jika $M$
berhenti ketika dijalankan pada masukan~$w$. Seandainya masalah
keputusan dapat diselesaikan, kita dengan demikian dapat menggunakannya
untuk menyelesaikan masalah penghentian.
''',
}

GLOSSARY_TEX = r'''\newglossaryentry{dtheorem}{
  name = {teorema deduksi},
  description = {Menghubungkan perikutan dan keterbuktian suatu kalimat
    dari suatu asumsi dengan perikutan dan keterbuktian implikasi yang
    bersesuaian. Dalam bentuk semantisnya
    (\olref[fol][syn][sem]{thm:sem-deduction}), teorema ini menyatakan
    bahwa $\Gamma \cup \{!A\} \Entails !B$ jika dan hanya jika
    $\Gamma \Entails !A \lif !B$. Dalam bentuk teori-buktinya, teorema
    ini menyatakan bahwa $\Gamma \cup \{!A\} \Proves !B$ jika dan hanya
    jika $\Gamma \Proves !A \lif !B$}}

\newglossaryentry{set-extensionality} {
  name={ekstensionalitas (himpunan)},
  description={Himpunan $A$ dan~$B$ identik, $A = B$, jika dan hanya
    jika setiap anggota dari~$A$ juga merupakan anggota dari~$B$, dan
    sebaliknya (lihat \olref[sfr][set][bas]{sec})}}

\newglossaryentry{sat-extensionality}{
        name = {ekstensionalitas (keterpenuhan)},
        description = {Terpenuhi atau tidaknya suatu formula~$!A$ hanya
        bergantung pada penugasan kepada simbol-simbol nonlogis dan
        variabel-variabel bebas yang benar-benar muncul dalam~$!A$}}

\newglossaryentry{set} {
  name=himpunan,
  description={Kumpulan objek, yang dipandang tanpa bergantung pada cara
    menentukannya, urutan objek-objek di dalam himpunan, maupun
    banyaknya kemunculannya (lihat \olref[sfr][set][bas]{sec})} }

\newglossaryentry{symmetric} {
  name=simetris,
  description={$R$ simetris jika dan hanya jika, setiap kali $Rxy$,
    berlaku pula $Ryx$ (lihat \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{cp} {
  name={hasil kali Kartesius},
  symbol = {\ensuremath{A \times B}},
  description={Himpunan semua pasangan anggota dari $A$ dan $B$;
    $A \times B = \Setabs{\tuple{x, y}}{x \in A \text{ dan } y \in B}$
    (lihat \olref[sfr][set][pai]{sec})} }

\newglossaryentry{subset} {
  name={himpunan bagian},
  plural={himpunan bagian},
  symbol = {\ensuremath{A \subseteq B}},
  description = {Suatu himpunan yang setiap anggotanya merupakan anggota
    dari suatu himpunan yang diberikan~$B$ (lihat
    \olref[sfr][set][sub]{sec})}  }

\newglossaryentry{finsequence} {
  name = {barisan (berhingga)},
  symbol = {\ensuremath{A^*}},
  description = {Untai berhingga anggota-anggota dari~$A$; suatu anggota
    dari $A^n$ untuk suatu $n$ (lihat \olref[sfr][set][imp]{sec})}}

\newglossaryentry{infsequence} {
  name = {barisan (tak hingga)},
  symbol = {\ensuremath{A^\omega}},
  description = {Barisan tanpa celah dan tak berujung dari
    anggota-anggota~$A$; secara formal, suatu fungsi
    $s\colon \PosInt \to A$ (lihat \olref[sfr][set][imp]{sec})}}

\newglossaryentry{ps} {
  name={himpunan kuasa},
  symbol = {\ensuremath{\Pow{A}}},
  description={Himpunan yang terdiri atas semua \glspl{subset} dari
    suatu himpunan~$A$, $\Pow{A} = \Setabs{x}{x \subseteq A}$ (lihat
    \olref[sfr][set][sub]{sec})} }

\newglossaryentry{union} {
  name=gabungan,
  symbol = {\ensuremath{A \cup B}},
  description={Himpunan semua anggota dari $A$ dan $B$ bersama-sama:
    $A \cup B = \Setabs{x}{x \in A \lor x\in B}$ (lihat
    \olref[sfr][set][uni]{sec})} }

\newglossaryentry{intersection} {
  name=irisan,
  symbol = {\ensuremath{A \cap B}},
  description={Himpunan semua objek yang merupakan anggota dari $A$
    sekaligus dari~$B$: $A \cap B = \Setabs{x}{x \in A \land x\in B}$
    (lihat \olref[sfr][set][uni]{sec})} }

\newglossaryentry{difference} {
  name=selisih,
  symbol = {\ensuremath{A \setminus B}},
  description={himpunan semua anggota dari $A$ yang bukan juga anggota
    dari~$B$: $A \setminus B = \Setabs{x}{x \in A \text{ dan }
    x \notin B}$ (lihat \olref[sfr][set][uni]{sec})} }

\newglossaryentry{disjoint}{
  name={saling asing},
  description={dua himpunan yang tidak mempunyai anggota bersama (lihat
    \olref[sfr][set][uni]{sec})}}

\newglossaryentry{composition} {
  name=komposisi,
  symbol = {\ensuremath{g \circ f}},
  description={Fungsi yang dihasilkan dari ``merangkai bersama'' $f$ dan
    $g$; $(g \circ f)(x) = g(f(x))$ (lihat
    \olref[sfr][fun][cmp]{sec})} }

\newglossaryentry{function} {
  name=fungsi,
  symbol = {\ensuremath{f \colon A \to B}},
  description={Pemetaan setiap anggota dari suatu \gls{fdomain}~$A$ ke
    suatu anggota kodomain~$B$ (lihat \olref[sfr][fun][bas]{sec})} }

\newglossaryentry{fdomain} {
  name = {domain (fungsi)},
  text = {domain},
  symbol = {\ensuremath{\dom{f}}},
  description = {Himpunan objek tempat suatu fungsi (parsial)
    terdefinisi (lihat \olref[sfr][fun][bas]{sec})}}

\newglossaryentry{range}{
  name = {daerah hasil},
  symbol = {\ensuremath{\ran{f}}},
  description = {himpunan bagian kodomain yang benar-benar dihasilkan
    sebagai keluaran oleh $f$; $\ran{f} = \Setabs{y \in B}{f(x) = y
      \text{ untuk suatu $x \in A$}}$ (lihat
    \olref[sfr][fun][bas]{sec})}}

\newglossaryentry{graph} {
  name={graf (suatu fungsi)},
  description={relasi $R_f \subseteq A \times B$ yang didefinisikan oleh
    $R_f = \Setabs{\tuple{x,y}}{f(x) = y}$, jika $f\colon A \pto B$
    (lihat \olref[sfr][fun][rel]{sec})} }

\newglossaryentry{inverse} {
  name={fungsi invers},
  description={Jika $f\colon A \to B$ adalah suatu \gls{bijection},
    $f^{-1} \colon B \to A$ adalah fungsi dengan $f^-1(y)$ merupakan
    satu-satunya $x \in A$ sedemikian sehingga $f(x) = y$ (lihat
    \olref[sfr][fun][inv]{sec})} }

\newglossaryentry{pf} {
  name={fungsi parsial},
    symbol = {\ensuremath{f \colon A \pto B}},
  description={Suatu fungsi parsial adalah pemetaan yang memasangkan
    setiap anggota dari~$A$ dengan paling banyak satu anggota dari~$B$.
    Jika $f$ memasangkan suatu anggota~$B$ dengan $x \in A$, maka $f(x)$
    terdefinisi, dan jika tidak, tidak terdefinisi (lihat
    \olref[sfr][fun][par]{sec})} }

\newglossaryentry{tc} {
  name={penutupan transitif},
  symbol = {\ensuremath{R^+}},
  description={relasi \gls{transitive} terkecil yang memuat~$R$ (lihat
    \olref[sfr][rel][ops]{sec})} }

\newglossaryentry{ir} {
  name={relasi invers},
  symbol = {\ensuremath{R^{-1}}},
  description={Relasi $R$ yang ``dibalik'';
    $R^{-1} = \Setabs{\tuple{y, x}}{\tuple{x, y} \in R}$ (lihat
    \olref[sfr][rel][ops]{sec})} }

\newglossaryentry{preorder} {
  name=praurutan,
  description={Suatu relasi yang \gls{reflexive} dan \gls{transitive}
    (lihat \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{po} {
  name={urutan parsial},
  description={Suatu relasi yang \gls{reflexive}, \gls{anti-symmetric},
    dan \gls{transitive} (lihat \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{to} {
  name={urutan total},
  description={lihat \gls{lo}}}

\newglossaryentry{irreflexive} {
  name=irefleksif,
  description={$R$ irefleksif jika tidak ada $x \in A$ dengan $Rxx$
    (lihat \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{asymmetric} {
  name=asimetris,
  description={$R$ asimetris jika tidak ada pasangan $x,y\in A$ yang
    memenuhi $Rxy$ dan $Ryx$ (lihat \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{so} {
  name={urutan ketat},
  description={Suatu relasi yang \gls{irreflexive}, \gls{asymmetric},
    dan \gls{transitive} (lihat \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{slo} {
  name={urutan linear ketat},
  description={Suatu \gls{so} yang terhubung (lihat
    \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{lo} {
  name={urutan linear},
  description={Suatu \gls{po} yang terhubung (lihat
    \olref[sfr][rel][ord]{sec})} }

\newglossaryentry{br} {
  name={relasi biner},
  description={Suatu himpunan bagian dari~$A^{2}$; kita menulis $Rxy$
    (atau $xRy$) untuk $\tuple{x, y} \in R$ (lihat
    \olref[sfr][rel][set]{sec})} }

\newglossaryentry{reflexive} {
  name=refleksif,
  description={$R$ refleksif jika dan hanya jika, untuk setiap
    $x \in A$, $Rxx$ (lihat \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{transitive} {
  name=transitif,
  description={$R$ transitif jika dan hanya jika, setiap kali $Rxy$ dan
    $Ryz$, berlaku pula $Rxz$ (lihat \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{anti-symmetric} {
  name=antisimetris,
  description={$R$ antisimetris jika dan hanya jika, setiap kali $Rxy$
    dan $Ryx$ keduanya berlaku, maka $x=y$; dengan kata lain: jika
    $x\neq y$, maka tidak $Rxy$ atau tidak $Ryx$ (lihat
    \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{connected} {
  name=terhubung,
  description={$R$ terhubung jika untuk semua $x, y\in A$ dengan
    $x \neq y$, berlaku $Rxy$ atau~$Ryx$ (lihat
    \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{er} {
  name={relasi ekuivalensi},
  description={suatu relasi yang refleksif, simetris, dan transitif
    (lihat \olref[sfr][rel][prp]{sec})} }

\newglossaryentry{sf} {
  name={surjektif},
  description={$f \colon A \to B$ surjektif jika dan hanya jika daerah
    hasil dari~$f$ adalah seluruh~$B$, yakni untuk setiap $y \in B$
    terdapat sekurang-kurangnya satu $x \in A$ sedemikian sehingga
    $f(x) = y$ (lihat \olref[sfr][fun][kin]{sec})} }

\newglossaryentry{if} {
  name={injektif},
  description={$f \colon A \to B$ injektif jika dan hanya jika untuk
    setiap $y \in B$ terdapat paling banyak satu $x \in A$ sedemikian
    sehingga~$f(x) = y$; secara ekuivalen, jika setiap kali $x \neq x'$,
    maka $f(x) \neq f(x')$ (lihat \olref[sfr][fun][kin]{sec})} }

\newglossaryentry{bijection} {
  name={bijeksi},
  description={Suatu fungsi yang sekaligus surjektif dan injektif
    (lihat \olref[sfr][fun][kin]{sec})} }

\newglossaryentry{enumeration} {
  name=enumerasi,
  description={Daftar, yang mungkin tak hingga, dari semua anggota
    suatu himpunan~$A$; secara formal, suatu fungsi surjektif
    $f\colon \Nat \to A$ (lihat \olref[sfr][siz][enm]{sec})} }

\newglossaryentry{equinumerous} {
  name={berkardinalitas sama},
  description={$A$ dan $B$ berkardinalitas sama jika dan hanya jika
    terdapat bijeksi total dari $A$ ke $B$ (lihat
    \olref[sfr][siz][equ]{sec})} }

\newglossaryentry{finitely satisfiable} {
  name={dapat dipenuhi secara berhingga},
  description={$\Gamma$ dapat dipenuhi secara berhingga jika dan hanya
    jika setiap $\Gamma_0 \subseteq \Gamma$ yang berhingga dapat
    dipenuhi (lihat \olref[fol][com][com]{sec})} }

\newglossaryentry{mcs} {
  name={himpunan lengkap dan konsisten},
  description={Suatu himpunan kalimat disebut lengkap dan konsisten jika
    dan hanya jika himpunan itu konsisten, dan untuk setiap kalimat~$!A$,
    entah $!A$ atau $\lnot !A$ berada dalam himpunan tersebut (lihat
    \olref[fol][com][ccs]{sec})} }

\newglossaryentry{mos} {
  name=model,
  description={Suatu struktur yang di dalamnya setiap kalimat dalam~$\Gamma$
    benar merupakan model dari~$\Gamma$ (lihat
    \olref[fol][mat][exs]{sec})} }

\newglossaryentry{closed} {
  name=tertutup,
  description={Suatu himpunan kalimat~$\Gamma$ tertutup jika dan hanya
    jika, setiap kali $\Gamma \Entails !A$, maka $!A \in \Gamma$.
    Himpunan $\Setabs{!A}{\Gamma \Entails !A}$ adalah penutupan
    dari~$\Gamma$ (lihat \olref[fol][mat][int]{sec})} }

\newglossaryentry{derivability} {
  name=keterderivasian,
  symbol = {\ensuremath{\Gamma \Proves !A}},
  description={Dalam kalkulus sekuen, $!A$ dapat diturunkan dari~$\Gamma$
    jika terdapat \gls{derivation} untuk suatu \gls{sequent}
    $\Gamma_0 \Sequent !A$ dengan $\Gamma_0 \subseteq \Gamma$ merupakan
    barisan berhingga kalimat dalam~$\Gamma$ (lihat
    \olref[fol][seq][ptn]{sec}). Dalam deduksi alami, $!A$ dapat
    diturunkan dari~$\Gamma$ jika terdapat derivasi dengan formula
    akhir~$!A$ yang setiap asumsinya dilepaskan atau berada dalam~$\Gamma$
    (lihat \olref[fol][ntd][ptn]{sec})} }

\newglossaryentry{theorem} {
  name={teorema},
  symbol = {\ensuremath{\Proves !A}},
  description={Dalam kalkulus sekuen, suatu formula~$!A$ adalah teorema
    (logika) jika terdapat derivasi untuk sekuen $\Sequent !A$ (lihat
    \olref[fol][seq][ptn]{sec}). Dalam deduksi alami, suatu formula~$!A$
    adalah teorema jika terdapat derivasi untuk $!A$ dengan semua asumsi
    \gls{discharged} (lihat \olref[fol][ntd][ptn]{sec}). Kita juga
    mengatakan bahwa $!A$ merupakan teorema dari suatu teori~$\Gamma$
    jika $\Gamma \Proves !A$} }

\newglossaryentry{consistent} {
  name=konsisten,
  description={Dalam kalkulus sekuen, suatu himpunan kalimat~$\Gamma$
    konsisten jika dan hanya jika tidak terdapat \gls{derivation} untuk
    suatu \gls{sequent} $\Gamma_0 \Sequent \quad$ dengan
    $\Gamma_0 \subseteq \Gamma$ (lihat \olref[fol][seq][ptn]{sec}).
    Dalam deduksi alami, $\Gamma$ konsisten jika dan hanya jika
    $\Gamma \Proves/ \lfalse$ (lihat \olref[fol][ntd][ptn]{sec}). Jika
    $\Gamma$ tidak konsisten, himpunan itu tak konsisten.} }

\newglossaryentry{inconsistent} {
  name={tak konsisten},
  description = {lihat \gls{consistent}}}

\newglossaryentry{derivation} {
  name=derivasi,
  description={Dalam kalkulus sekuen, pohon sekuen yang setiap sekuennya
    merupakan sekuen awal atau mengikuti dari sekuen-sekuen tepat di
    atasnya melalui suatu aturan inferensi (lihat
    \olref[fol][seq][rul]{sec}). Dalam deduksi alami, pohon formula yang
    setiap formulanya merupakan asumsi atau mengikuti dari
    formula-formula tepat di atasnya melalui suatu aturan inferensi
    (lihat \olref[fol][ntd][rul]{sec})} }

\newglossaryentry{eigenvariable}{
  name = {variabel eigen},
  description = {Dalam kalkulus sekuen, suatu simbol konstanta khusus
    dalam premis suatu inferensi $\LeftR{\lexists}$ atau
    $\RightR{\lforall}$ yang tidak boleh muncul dalam kesimpulan (lihat
    \olref[fol][seq][rul]{sec}). Dalam deduksi alami, suatu simbol
    konstanta khusus dalam premis suatu inferensi $\Elim{\lexists}$ atau
    $\Intro{\lforall}$ yang tidak boleh muncul dalam kesimpulan maupun
    dalam asumsi mana pun yang \gls{undischarged} (lihat
    \olref[fol][ntd][rul]{sec})}}

\newglossaryentry{discharged}{
  name = {dilepaskan},
  description = {Suatu \gls{assumption} dalam suatu !!a{derivation} dapat
    dilepaskan oleh suatu aturan inferensi di bawahnya (aturan dan
    asumsi tersebut kemudian diberi label yang cocok, misalnya
    $[!A]^2$). Jika tidak dilepaskan, asumsi itu disebut belum
    dilepaskan (lihat \olref[fol][ntd][rul]{sec})}}

\newglossaryentry{undischarged}{
  name = {belum dilepaskan},
  description = {lihat \gls{discharged}}}

\newglossaryentry{assumption}{
  name = {asumsi},
  description = {Suatu formula yang berada di posisi teratas dalam suatu
    !!a{derivation}, yang juga disebut formula awal. Asumsi dapat
    \gls{discharged} atau belum dilepaskan (lihat
    \olref[fol][ntd][rul]{sec})}}

\newglossaryentry{soundness} {
  name=kesahihan,
  description={Sifat suatu sistem !!a{derivation}: sistem itu sahih jika
    setiap kali $\Gamma \Proves !A$, maka $\Gamma \Entails !A$ (lihat
    \olref[fol][seq][sou]{sec} dan \olref[fol][ntd][sou]{sec})} }

\newglossaryentry{sequent}{
  name=sekuen,
  description = {Suatu ekspresi berbentuk $\Gamma \Sequent \Delta$
    dengan $\Gamma$ dan $\Delta$ merupakan barisan berhingga kalimat
    (lihat \olref[fol][seq][rul]{sec})} }


\newglossaryentry{sentence} {
  name=kalimat,
  description={Suatu formula tanpa variabel \gls{free}. (lihat
    \olref[fol][syn][fvs]{sec})} }

\newglossaryentry{variable assignment} {
  name={penugasan variabel},
  plural={penugasan variabel},
  description={Suatu \gls{function} yang memetakan setiap variabel ke
    suatu anggota dari~$\Domain M$ (lihat \olref[fol][syn][sat]{sec})} }

\newglossaryentry{$x$-variant} {
  name={varian-$x$},
  sort={varian-x},
  description={Dua \glspl{variable assignment} merupakan varian-$x$,
    $s \sim_x s'$, jika keduanya berbeda paling banyak pada nilai yang
    ditetapkannya kepada~$x$ (lihat \olref[fol][syn][sat]{sec})} }

\newglossaryentry{valid} {
  name=valid,
  symbol = {\ensuremath{\Entails !A}},
  description={Suatu kalimat $!A$ \emph{valid} jika dan hanya jika
    $\Sat{M}{!A}$ bagi setiap \gls{structure}~$\Struct M$ (lihat
    \olref[fol][syn][sem]{sec})} }

\newglossaryentry{entailment} {
  name=perikutan,
  symbol = {\ensuremath{\Gamma \Entails !A}},
  description={Suatu himpunan kalimat~$\Gamma$ mengakibatkan suatu
    kalimat~$!A$ jika dan hanya jika bagi setiap
    \gls{structure}~$\Struct M$ dengan $\Sat{M}{\Gamma}$, berlaku
    $\Sat{M}{!A}$ (lihat \olref[fol][syn][sem]{sec})} }

\newglossaryentry{satisfiable} {
  name={dapat dipenuhi},
  description={Suatu himpunan kalimat~$\Gamma$ dapat dipenuhi jika
    $\Sat{M}{\Gamma}$ bagi suatu \gls{structure}~$\Struct M$, dan jika
    tidak, himpunan itu tak dapat dipenuhi (lihat
    \olref[fol][syn][sem]{sec})} }

\newglossaryentry{cs} {
    name=tercakup,
    description={Suatu \gls{structure} yang setiap anggota domainnya
      merupakan nilai dari suatu suku tertutup (lihat
      \olref[fol][syn][str]{sec})} }

\newglossaryentry{subformula} {
  name={subformula},
  description={Bagian dari suatu formula yang dengan sendirinya
    merupakan formula (lihat \olref[fol][syn][sbf]{sec})} }

\newglossaryentry{free for} {
  name={bebas disubstitusikan bagi},
  description={Suatu suku~$t$ bebas disubstitusikan bagi $x$ dalam $!A$
    jika tidak satu pun kemunculan \gls{free} dari~$x$ dalam $!A$ berada
    dalam lingkup suatu kuantor yang mengikat variabel dalam~$t$ (lihat
    \olref[fol][syn][sub]{sec})} }

\newglossaryentry{church-turing thesis} {
  name={Tesis Church--Turing},
  description={menyatakan bahwa apa pun yang dapat dihitung melalui
    prosedur efektif dapat dihitung oleh mesin Turing (lihat
    \olref[tur][mac][ctt]{sec})} }

\newglossaryentry{completeness} {
  name=kelengkapan,
  description={Sifat suatu sistem !!a{derivation}; sistem itu lengkap
    jika, setiap kali $\Gamma$ mengakibatkan $!A$, terdapat pula
    derivasi yang menetapkan $\Gamma \Proves !A$; secara ekuivalen, jika
    dan hanya jika setiap himpunan kalimat yang \gls{consistent}
    \gls{satisfiable} (lihat \olref[fol][com][int]{sec})} }

\newglossaryentry{formula} {
  name={formula},
  description={Ungkapan-ungkapan suatu bahasa orde pertama~$\Lang L$
    yang mengungkapkan relasi atau sifat, atau yang bernilai benar atau
    salah (lihat \olref[fol][syn][frm]{sec})} }

\newglossaryentry{structure} {
  name={struktur},
  symbol = {\ensuremath{\Struct{M}}},
  description={Interpretasi suatu bahasa orde pertama, yang terdiri atas
    suatu \gls{sdomain} dan penetapan bagi simbol-simbol konstanta,
    predikat, dan fungsi bahasa tersebut (lihat
    \olref[fol][syn][str]{sec})} }

\newglossaryentry{sdomain} {
  name = {domain (struktur)},
  text = {domain},
  symbol = {\ensuremath{\Domain{M}}},
  description = {Himpunan tak kosong tempat suatu \gls{structure}
    mengambil penetapan dan nilai bagi variabel-variabel (lihat
    \olref[fol][syn][str]{sec})}}

\newglossaryentry{halting problem} {
  name={masalah penghentian},
  description={Masalah menentukan (untuk setiap $e$, $n$) apakah mesin
    Turing~$M_e$ berhenti untuk masukan berupa~$n$ goresan (lihat
    \olref[tur][und][hal]{sec})} }

\newglossaryentry{bound} {
  name=terikat,
  description={Kemunculan suatu variabel di dalam lingkup suatu kuantor
    yang menggunakan variabel yang sama (lihat
    \olref[fol][syn][fvs]{sec})}
}

\newglossaryentry{free} {
  name=bebas,
    description={Kemunculan suatu variabel yang tidak \gls{bound}
    (lihat \olref[fol][syn][fvs]{sec})}
}

\newglossaryentry{compactness theorem} {
  name = {teorema kekompakan},
  description = {Menyatakan bahwa setiap himpunan kalimat yang
    \gls{finitely satisfiable} dapat dipenuhi (lihat
    \olref[fol][com][com]{sec})}}

\newglossaryentry{ls}{
  name = {Teorema L\"owenheim--Skolem},
  description = {Menyatakan bahwa setiap himpunan kalimat yang dapat
    dipenuhi mempunyai model yang terhitung (lihat
    \olref[fol][com][dls]{sec})}}

\newglossaryentry{Church-Turing Theorem}{
  name = {Teorema Church--Turing},
  description = {Menyatakan bahwa tidak ada mesin Turing yang memutuskan
    apakah suatu kalimat logika orde pertama yang diberikan \gls{valid}
    atau tidak (lihat \olref[tur][und][uns]{sec})}}

\newglossaryentry{decision problem}{
  name = {masalah keputusan},
  description = {Masalah memutuskan apakah suatu kalimat logika orde
    pertama yang diberikan \gls{valid} atau tidak (lihat \gls{Church-Turing
    Theorem})}}

\newglossaryentry{completeness-theorem}{
  name = {teorema kelengkapan},
  description = {Menyatakan bahwa logika orde pertama bersifat lengkap:
    setiap himpunan kalimat yang \gls{consistent} \gls{satisfiable}}}
'''

README = r'''# Himpunan, Logika, Komputasi

_Himpunan, Logika, Komputasi_ adalah terjemahan bahasa Indonesia dari
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_, buku
teks pengantar metalogika karya Richard Zach. Buku ini mencakup teori
himpunan naif, logika orde pertama, kalkulus sekuen dan deduksi alami,
teorema kelengkapan, kekompakan, dan Löwenheim–Skolem, mesin Turing,
serta ketakterputusan masalah penghentian dan logika orde pertama. Buku
ini ditujukan bagi mahasiswa sarjana yang sudah memiliki sedikit latar
belakang logika formal, misalnya yang dibahas dalam
_[forall x](https://forallx.openlogicproject.org)_.

Terjemahan ini dikerjakan oleh kecerdasan artifisial dan belum ditinjau
oleh manusia. Prakata, ringkasan bab, dan glosarium buku ini
diterjemahkan oleh Gemini 4 Neon (Google) dengan upaya ekstra tinggi
(extra high effort); bab-babnya berasal dari [terjemahan bahasa
Indonesia Open Logic Project](../../README.md) (koleksi KokunoYumeto),
yang README-nya mencantumkan model-model yang menerjemahkannya.

Direktori ini hanya memuat berkas-berkas LaTeX dan ilustrasi khusus
untuk buku ini. Materi selebihnya terdapat dalam
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ dan
terjemahan bahasa Indonesianya.

Untuk mengompilasinya:

- Unduh _Open Logic Text_ dari
  [GitHub](https://github.com/OpenLogicProject/OpenLogic/), beserta
  [foto-foto](https://github.com/OpenLogicProject/photos) di
  `assets/photos` dan [potret-potret](https://github.com/OpenLogicProject/portraits)
  di `assets/portraits`.
- Klon terjemahan bahasa Indonesia sebagai `locale/id` di dalam salinan
  tersebut.
- Di dalam `locale/id/textbooks/sets-logic-computation/`, jalankan
  `latexmk -r ../../latexmkrc slc-screen.tex`, atau cukup `make`.

Dengan git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-id.git id
cd id/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` menghasilkan versi berwarna untuk dibaca di layar
(`slc-screen-id.pdf`), dan `slc-print.tex` menghasilkan versi hitam
putih untuk dicetak (`slc-print-id.pdf`). Keduanya memuat `slc.tex`,
yang berisi teks buku itu sendiri; berkas tersebut selanjutnya menyertakan
teks-teks terjemahan dari `locale/id/content/`.

[![Lisensi Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.id)

_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ karya
[Richard Zach](https://richardzach.org/) didistribusikan berdasarkan
[Lisensi Internasional Creative Commons Atribusi
4.0](https://creativecommons.org/licenses/by/4.0/deed.id); demikian pula
terjemahan ini. Potret-potret pada sampul dan ilustrasi dibuat oleh
Matthew Leadbeater dengan lisensi CC BY-NC 4.0; foto-foto memiliki
ketentuan masing-masing yang dicantumkan dalam kredit foto.

---
title: 'Himpunan, Logika, Komputasi: Pengantar Terbuka Metalogika'
lang: id
author:
- Richard Zach
- Open Logic Project
description: |
  Terjemahan bahasa Indonesia oleh kecerdasan artifisial dari Sets, Logic, Computation, buku teks terbuka tentang metalogika karya Richard Zach: teori bukti dan teori model logika orde pertama, teorema kelengkapan, komputabilitas dengan mesin Turing, serta ketakterputusan logika orde pertama
---
'''

RELNOTE = r'''Teks lengkap dan buku teks dalam bahasa Indonesia, ditata huruf dari revisi [`{SHORT}`]({URL}), dengan tata letak terjemahan OpenLogic.

- *Himpunan, Logika, Komputasi* (terjemahan dari *Sets, Logic, Computation* karya Richard Zach): `slc-screen-{ID}.pdf` (layar), `slc-print-{ID}.pdf` dan `slc-print-cover-{ID}.pdf` (cetak)
- Teks lengkap: `open-logic-complete-{ID}.pdf`

Pembaruan dalam rilis ini: buku teks, pada `textbooks/sets-logic-computation`, dengan prakata, ringkasan bab, dan glosarium yang telah diterjemahkan; bab-babnya berasal dari teks terjemahan.

Teks asli adalah karya [Open Logic Project](https://openlogicproject.org/) dan para kontributornya. Penerjemahan dan penataan huruf dikerjakan oleh kecerdasan artifisial tanpa tinjauan manusia: teks khusus buku teks oleh Gemini 4 Neon (Google) dengan upaya ekstra tinggi (extra high effort); bab-babnya oleh model-model yang disebutkan dalam [README](https://github.com/KokunoYumeto/OpenLogic-id#kredit-dan-lisensi). Lisensi: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.id); foto-foto memiliki ketentuan masing-masing yang dicantumkan di akhir setiap jilid.
'''

NOTES = [
    r"preface: 'Logic and metalogic is historically connected' (plural subject: 'are').",
    r"preface: 'link these two characterization.' (plural: 'characterizations').",
    r"preface: 'to find a more ingenious methods' (mixed number: 'a more ingenious method' or 'more ingenious methods').",
    r"preface: 'Graham Leach-Krouses's' (double s: 'Graham Leach-Krouse's').",
    r"summary-1: 'every element of~$X$ is an element of~$Y$' where $A$ and $B$ are meant; kept $X$ and $Y$.",
    r"summary-2: 'consider $R$ as the sets of pairs' (singular: 'the set of pairs'); 'certain features which makes them' ('make'); 'if $Rxy$ and $Ryz$ guarantees~$Rxz$' / 'if $Rxy$ and $Ryx$ guarantees~$x=y$' ('guarantee'); '(Generally, a relation with this property is \emph{connected}).' (period outside parentheses).",
    r"summary-3: 'the notion of a \emph{partial functions}' (singular: 'partial function').",
    r"summary-4: 'the sets of pairs of elements of countably infinite sets is also countable' ('the set of pairs'); 'If this is possible, than a hypothetical enumeration' ('then').",
    r"summary-6: 'Function and constant symbols take a specified number of arguments.' (meant 'Function and predicate symbols', since constant symbols take no arguments; translated faithfully as written).",
    r"summary-7: 'relation symbols by relation on the domain' (plural: 'relations'); 'is \emph{entailed} by set of sentences' (missing article: 'a set of sentences').",
    r"summary-8: 'set of sentences they are models of, this is' (comma splice); 'say $\Gamma$ is \emph{axiomatized} by~$\Delta$ is $\Gamma$ consists' ('if'); 'to (almost) prove every mathematical theorem' (misplaced modifier: 'to prove (almost) every mathematical theorem').",
    r"summary-11: 'consists of a tree formulas' (missing 'of': 'a tree of formulas'); 'any occurrences of~$!A$ as assumptions ... may be discharged, and is given a label' ('are given').",
    r"summary-12: 'define a structure~$\Struct{M}$ such that $\Sat{M(\Gamma^*)}{!A}$' (introduces $\Struct{M}$ then writes $\Struct{M(\Gamma^*)}$; kept as written).",
    r"summary-14: 'on the Tape of a Turing machine' (stray capitalization of 'Tape').",
    r"summary-15: ``of the form ``can $X$ be accomplished using Turing machines.''`` and 'is there a Turing machine that can decide if a given sentence is valid or not.' (periods instead of question marks).",
    r"glossary inverse: '$f^-1(y) =$' (missing braces around -1: '$f^{-1}(y)$'); kept '$f^-1(y)$'.",
    r"glossary connected: 'if for all $x, y\in A$ with $x \neq y$, then either $Rxy$ or~$Ryx$' (stray 'then').",
    r"glossary enumeration: defines formal enumeration as '$f\colon \Nat \to A$', whereas summary-4 and the cited section \olref[sfr][siz][enm]{sec} use '$f\colon \PosInt \to A$'; kept '$f\colon \Nat \to A$'.",
    r"glossary consistent: ends with a period ('it is inconsistent.'), unlike all other glossary entries.",
    r"glossary sentence: 'with no \gls{free} variable. (see ...)' (stray period before parenthetical 'see').",
]

# the title takes three lines and pushes the subtitle into the coloured band (the print cover 33.7pt too high, and on the
# screen title page the subtitle wraps into the band): smaller type, as for Tamil (Claude fork 1, 21 Dec 2026)
COVER_SCREEN = r'\renewcommand*{\OLPtitlecoverfont}{\fontsize{40pt}{46pt}\sffamily\bfseries}\renewcommand*{\OLPsubtitlecoverfont}{\fontsize{21pt}{25pt}\sffamily\bfseries}'
COVER_PRINT = r'\renewcommand*{\OLPtitlecoverfont}{\fontsize{38pt}{44pt}\sffamily\bfseries}\renewcommand*{\OLPsubtitlecoverfont}{\fontsize{21pt}{25pt}\sffamily\bfseries}'
