import re
from lang.common import *
from lang.carried import EN
babel='indonesian'; REPO='OpenLogic-id'
fonts_main=T1MAIN; fonts_short=T1SHORT
title_complete='Teks Lengkap'; title_debug='Versi Debug'
title_lang=r'\quad (bahasa Indonesia~/ \ollangid)'; title_rev='Diterjemahkan oleh kecerdasan artifisial (koleksi KokunoYumeto)\\\\\n'+r'Revisi\gitRel: \gitAbbrevHash{} (\gitBranch)\\'
def config(t):
    s,d=terms(t); o=[]
    note={r'\settexttoken{element}':'% Keanggotaan himpunan selalu disebut "anggota himpunan".\n',
     r'\settexttoken{injective}':'% Istilah fungsi mengikuti buku teks Konsep Dasar Matematika (UIN KHAS): fungsi\n% injektif, surjektif, bijektif; nominanya injeksi, surjeksi, bijeksi.\n',
     r'\settexttoken{hp}':'% hp: singkatan baku untuk height-preserving (mempertahankan tinggi).\n',
     r'\settexttoken{enumerable}':'% UIN KHAS membedakan himpunan terhitung dari himpunan takterhitung; "terbilang"\n% dipakai untuk himpunan tak hingga yang berkorespondensi satu-satu dengan bilangan asli.\n',
     r'\settexttoken{computably enumerable}':'% Berbeda dari "terhitung": di sini enumerasinya dihasilkan secara efektif.\n',
     r'\settexttoken{predicate}':'% Simbol nonlogis, bukan ekstensi atau operasi yang menafsirkannya.\n',
     r'\settexttoken{free for}':'% Substitusi suku itu tidak menangkap variabel bebas.\n'}
    for x in s:
        for k,c in note.items():
            if x.startswith(k): o.append('\n'+c.rstrip())
        o.append(x)
    return r'''% Istilah terjemahan bahasa Indonesia. Berkas ini dimuat sesudah
% open-logic-config.sty milik proyek dan hanya memuat yang berbeda. Bentuk
% tunggal dan jamak sama.
'''+'\n'.join(o).lstrip('\n')+r'''

% Bahasa Indonesia tidak memakai artikel tak tentu. Di awal kalimat beberapa
% istilah didahului kata "Suatu".
'''+'\n'.join(d)+'\n'+NOARTICLE+r'''
% Kata-kata dalam aturan dan dalam pembuktian menurut kasus
\RenewDocumentCommand{\TAss}{}{Asumsi}
\RenewDocumentCommand{\Hyp}{}{\textsc{Hip}}
'''+indcase('atomik','latihan.')+r'''
% Asas-asas tentang tahap dalam hierarki himpunan
'''+stages(helpers('id'))+r'''
% Nama logika tidak berubah di kepala halaman (G2i, bukan G2I)
'''+NOCASE+r'''
% Tata letak: baris yang lebih lentur
\setlength{\emergencystretch}{3em}
'''
def locale(t,names):
    i=t.index('% Nama yang ditambahkan cleveref'); j=t.index('% Teks lisensi dan atribusi.'); k=t.index('% Keep the repository URL')
    cap=t[:i]; cap=cap[cap.index(r'\setlocalecaption'):].rstrip()+'\n'
    lic=t[j:k].replace('% Teks lisensi dan atribusi. Perintah ini sudah didefinisikan oleh\n% berkas lokal Inggris, sehingga pelokalan harus memperbaruinya.\n','% Teks lisensi dan atribusi\n').replace('% Teks baku untuk sampul dan halaman awal open-logic-book.','% Teks untuk sampul dan halaman awal buku').rstrip(); a=lic.index(r'\renewcommand*{\olbookrevision}')
    lic=lic[:a]+r'''\renewcommand*{\olbookrevision}
  {Versi \emph{\OLPbooktitle} ini dihasilkan dari revisi
  \gitAbbrevHash{} (\gitAuthorDate) terjemahan bahasa Indonesia. Unduh gratis
  di:\\[.5ex]
  \url{\OLPsourcelink}}
'''
    return '% Teks tetap terjemahan bahasa Indonesia.\n\n'+cap+'\n'+names+'\n'+lic+'\n\\usetikzlibrary{babel}\n'
latexmkrc=latexmkrc(1,'id','Pengaturan latexmk untuk teks lengkap, buku teks, dan petikan','Tambahkan bahasa pada nama PDF: open-logic-complete-id.pdf','Glosarium buku teks')
makefile=makefile('id','Indonesian',1,'Bagian, bab, subbab','Revisi Git')
files={'.gitignore':GITIGNORE,'README.md':'''# Open Logic Text dalam bahasa Indonesia

Terjemahan bahasa Indonesia dari [Open Logic Text](https://openlogicproject.org/), buku logika yang bebas dan modular untuk mahasiswa yang sudah mengikuti kuliah pengantar logika formal. Isinya: himpunan, relasi, dan fungsi; logika proposisional dan logika orde pertama; teori model; komputabilitas; mesin Turing; ketaklengkapan; logika orde kedua; kalkulus lambda; logika bernilai banyak, modal, intuisionistik, dan kontrafaktual; teori bukti; teori himpunan; metode pembuktian; dan sejarah logika.

**[Unduh teks lengkap (PDF)](%s)**

## Mengompilasi

Repositori ini mengikuti tata letak pelokalan OpenLogic ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): klonlah sebagai `locale/id` di dalam repositori OpenLogic. Diperlukan distribusi TeX yang mutakhir dengan latexmk. Berkas `latexmkrc` memilih pdfLaTeX dan menambahkan `-id` pada nama PDF.

```sh
%s
```

Dua baris terakhir mengompilasi satu bab. Subbab atau bagian dikompilasi dengan cara yang sama.

%s

## Mengoreksi

Kirimkan koreksi teks sebagai *pull request* untuk berkas di `content/`. Jika suatu istilah sebaiknya diterjemahkan dengan kata lain, bukalah sebuah *issue*: “X sebaiknya diterjemahkan sebagai Y”. Istilah-istilah terdapat dalam `open-logic-config.sty` dan [TERMS.tsv](TERMS.tsv).

Teks ini masih memuat koreksi yang kami usulkan untuk teks Inggris dan belum ada di sana (antara lain *pull request* 470–484). Koreksi itu sedang dikeluarkan; [daftarnya](https://github.com/KokunoYumeto/OpenLogic-id/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv) ada di cabang arsip.

## Kredit dan lisensi

Teks asli adalah karya [Open Logic Project](https://openlogicproject.org/) dan para kontributornya. Asal setiap bagian dicantumkan dalam berkas di `content/`.

Penerjemahan, revisi, dan penataan huruf dikerjakan oleh kecerdasan artifisial (koleksi KokunoYumeto) dan belum ditinjau oleh manusia. Terjemahan awal: OpenAI 5.6 Sol, mode Ultra. Penyelarasan dengan teks Inggris Desember 2026: GPT-6 Astra (mode Pro ChatGPT). Tata letak sekarang: Claude Opus 5.5 (Anthropic, effort max). Versi terdahulu beserta catatan dan rekamannya ada di cabang [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-id/tree/archive/edition-2026-12) dan di halaman [rilis](https://github.com/KokunoYumeto/OpenLogic-id/releases).

Teks ini diedarkan dengan [lisensi Creative Commons Atribusi 4.0 Internasional](https://creativecommons.org/licenses/by/4.0/deed.id). [Foto-foto](https://github.com/OpenLogicProject/photos) mempunyai ketentuan masing-masing, yang disebutkan dalam kredit foto di akhir buku.

[Terjemahan lain](https://kokunoyumeto.github.io/OpenLogic-translations/)
'''%(pdf(REPO,'id'),CLONE%(REPO,'id','id'),ENGLISH%('id','pdfLaTeX')+EN%('[list](https://github.com/KokunoYumeto/OpenLogic-id/blob/archive/edition-2026-12/PROPOSED_CORRECTIONS_CARRIED.tsv)')),
'INDEX.md':'''# Open Logic Project dalam bahasa Indonesia

Situs ini memuat PDF yang dikompilasi dari [sumber LaTeX](https://github.com/KokunoYumeto/OpenLogic-id) terjemahan bahasa Indonesia [Open Logic Text](https://openlogicproject.org/).

Open Logic Text tersedia dalam [beberapa bahasa](https://builds.openlogicproject.org/locale/).

## Teks lengkap

Teks lengkap menghimpun seluruh isi dalam urutan yang wajar, disertai komentar para penulis. Ini bukan buku teks, tetapi memperlihatkan apa saja yang ada dalam proyek ini.

- [Open Logic Text, teks lengkap](open-logic-complete-id.pdf): satu PDF besar berisi seluruh teks, tanpa penanda tambahan.
- [Open Logic Text, versi debug](open-logic-debug-id.pdf): satu PDF besar dengan penanda yang menunjukkan berkas sumber dan perintah khusus Open Logic Text.

Terjemahan ini dikerjakan oleh kecerdasan artifisial (koleksi KokunoYumeto).

---
title: 'Open Logic Project dalam bahasa Indonesia'
lang: id
author:
- Open Logic Project
description: |
  PDF yang dikompilasi dari sumber LaTeX terjemahan bahasa Indonesia Open Logic Text
---
''','CITATION.cff':cff('Open Logic Text dalam bahasa Indonesia','Terjemahan bahasa Indonesia dari Open Logic Text dalam tata letak pelokalan OpenLogic. Terjemahan, revisi, dan penataan huruf oleh kecerdasan artifisial; belum ditinjau oleh manusia.',REPO,'Untuk mengutip terjemahan ini, sebutkan Open Logic Project sebagai penulis dan versi yang dipakai.',['OpenAI 5.6 Sol, Ultra mode'])}
PE='Open Logic Project telah memperoleh izin untuk memuat gambar ini\ndalam materi nonkomersial yang berasal dari proyek ini.'
photocredits={
'cantor-georg':r'''Potret Georg Cantor karya Otto Zeth, atas kebaikan
\href{http://www.archiv.uni-halle.de/}{Universit\"atsarchiv,
Martin-Luther Universit\"at Halle--Wittenberg}. UAHW Rep.~40-VI, Nr.~3
Bild~102.''',
'church-alonzo':r'''Potret Alonzo Church, tanpa tanggal, fotografer tidak diketahui. Alonzo
Church Papers; 1924--1995, (C0948) Box~60,
Folder~3. \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscripts
Division, Department of Rare Books and Special Collections, Princeton
University Library}. \copyright{} Princeton University. '''+PE+r''' Pemakaian lain memerlukan izin dari Princeton
University.''',
'gentzen-gerhard':r'''Foto Gerhard Gentzen sedang bermain tenis meja, atas kebaikan Ekhart
Mentzler-Trott.''',
'goedel-kurt':r'''Potret Kurt G\"odel, ca.~1925, fotografer tidak diketahui. Dari
\href{https://library.ias.edu/archives}{Shelby White and Leon Levy
Archives Center, Institute for Advanced Study}, Princeton, NJ, Amerika
Serikat, disimpan di Princeton University
Library, \href{http://rbsc.princeton.edu/divisions/manuscripts-division}{Manuscript
Division, Department of Rare Books and Special Collections}, Kurt
G\"odel Papers, (C0282), Box 14b, \#110000. Open Logic Project telah
memperoleh izin dari pusat arsip Institute for Advanced Study untuk memuat
gambar ini dalam materi nonkomersial yang berasal dari proyek ini.
Pemakaian lain memerlukan izin dari pusat arsip tersebut.''',
'noether-emmy':r'''Potret Emmy Noether, ca.~1922, atas kebaikan
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen}, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~14 Nr.~73. Dipulihkan dari pindaian aslinya oleh Joel Fuller.''',
'peter-rozsa':r'''Potret R\'ozsa P\'eter, tanpa tanggal, fotografer tidak diketahui. Atas
kebaikan B\'ela Andr\'asfai.''',
'robinson-julia':r'''Potret Julia Robinson, fotografer tidak diketahui, atas kebaikan Neil
D.~Reid. '''+PE+r''' Pemakaian lain memerlukan izin.''',
'russell-bertrand':r'''Potret Bertrand Russell, ca.~1907, atas kebaikan William Ready
Division of Archives and Research Collections, McMaster University
Library. \href{http://www.mcmaster.ca/russdocs/russell.htm}{Bertrand Russell Archives}, Box 2, f.~4.''',
'tarski-alfred':r'''Foto paspor Alfred Tarski, 1939. Dipotong dan dipulihkan dari pindaian
paspor Tarski oleh Joel Fuller. Aslinya atas kebaikan
\href{http://www.lib.berkeley.edu/libraries/bancroft-library}{Bancroft
  Library, University of California, Berkeley}. Alfred Tarski Papers,
Banc MSS~84/49. '''+PE+r''' Pemakaian lain memerlukan izin dari Bancroft
Library.''',
'turing-alan':r'''Potret
\href{http://www.npg.org.uk/collections/search/portrait/mw63680/Alan-Mathison-Turing?}{Alan
Mathison Turing} karya Elliott \& Fry, 29 Maret 1951, NPG
x82217, \copyright{} National Portrait Gallery, London. Digunakan
berdasarkan
\href{http://creativecommons.org/licenses/by-nc-nd/3.0/}{lisensi Creative
Commons BY-NC-ND 3.0}.''',
'zermelo-ernst':r'''Potret Ernst Zermelo, ca.~1922, atas kebaikan
\href{http://www.sub.uni-goettingen.de/en/contact/departments-a-z/departmental-and-unit-details/abteilunggruppe/handschriften-und-seltene-drucke/}{Abteilung
f\"ur Handschriften und Seltene Drucke, Nieders\"achsische Staats- und
Universit\"atsbibliothek G\"ottingen}, Cod.\ Ms.\ D.~Hilbert~754,
Bl.~6 Nr.~25.''',
}

# the textbook: lines of formulas run over the margin with pdfLaTeX too, so the fitting block of mktb is on (21 Dec 2026)
TB_FIT = True

# CREDIT_20261221: the pass of 21 Dec 2026 that took our corrections out of the translation, and the textbook's own
# texts by Gemini, named in the credits of the README
_r=files['README.md']; _k=_r.index('Penerjemahan, revisi, dan penataan huruf dikerjakan oleh kecerdasan artifisial'); _e=_r.index('\n\n',_k)
files['README.md']=_r[:_e]+' '+'Pada 21 Desember 2026, Gemini 4 Neon (Google, effort extra high) membandingkan terjemahan dengan teks Inggris (revisi `0c87d6b9`) dan mengeluarkan dari terjemahan koreksi yang kami usulkan untuk teks Inggris, sehingga terjemahan kembali mengikuti teks Inggris; Claude Opus 5.5 (Anthropic, effort max) memeriksa dan menggabungkannya. Prakata, ringkasan bab, dan glosarium buku ajar diterjemahkan oleh Gemini 4 Neon (Google, effort extra high).'+_r[_e:]

# Since the second passes of 20-21 Dec 2026 the text carries none of our proposals: the README sentences that said so are dropped
from lang.carried import drop
files['README.md']=drop(files['README.md'])

# The label of the start arrow in the state diagrams, in this edition's word (21 Dec 2026)
START_LABEL='% Label panah keadaan awal pada diagram mesin\n\\AtBeginDocument{\\tikzset{initial text/.try=mulai}}'
_config_before_start=config
def config(t): return _config_before_start(t).rstrip('\n')+'\n\n'+START_LABEL+'\n'
