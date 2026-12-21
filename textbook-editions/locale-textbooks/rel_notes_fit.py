"""rel_notes_fit.py : release notes and the release table for the margin-fitting releases (fork 1, 21 Dec 2026).
Reads rel/fit_input.tsv (lang, commit, tag, title) and, for each language, the notes of its previous release (rel/<l>_rel_tb7.md;
French rel/fr_rel_140.md): the same text with the new commit, and the changes section replaced by the bullets below.
Writes rel/<l>_rel_fit.md and rel/fit_releases.tsv (lang, repo, commit, tag, title, prev), as publish_release.sh <l> fit reads them."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rel_notes_fit_more import MORE, FILES_AFTER

R = Path('F:/olp_lang_20261220/rel')
SLC = {'es': '*Conjuntos, lógica, computación*', 'id': '*Himpunan, Logika, Komputasi*', 'fr': '*Ensembles, logique et calcul*',
       'zh': '《集合、逻辑、计算》', 'hi': '*समुच्चय, तर्कशास्त्र, संगणना*', 'te': '*సమితులు, తర్కం, గణన*', 'tr': '*Kümeler, Mantık, Hesaplama*',
       'ps': '*سټونه، منطق، محاسبه*', 'pnb': '*سیٹ، منطق، حساب*', 'ta': '*கணங்கள், தருக்கம், கணக்கீடு*'}
B = {
 'es': "- Las líneas que sobresalían del margen en los otros seis libros de texto y en el texto completo (fórmulas, tablas, derivaciones, tableaux y árboles de demostración demasiado anchos) se reducen ahora al ancho del texto, como ya se hacía en {slc}; una tabla más alta que la página se reduce para que quepa en ella.",
 'id': "- Baris yang melewati margin di enam buku teks lainnya dan di teks lengkap (rumus, tabel, derivasi, tableau, dan pohon bukti yang terlalu lebar) kini diperkecil selebar teks, seperti yang sudah dilakukan di {slc}; tabel yang lebih tinggi daripada halaman diperkecil agar muat di halaman.",
 'fr': "- Les lignes qui dépassaient la marge dans les six autres manuels et dans le texte intégral (formules, tables, dérivations, tableaux et arbres de preuve trop larges) sont désormais réduites à la largeur du texte, comme c'était déjà le cas dans {slc} ; une table plus haute que la page est réduite pour y tenir.",
 'zh': "- 其余六本教科书和完整版中超出页边的行（过宽的公式、表格、推导、语义树和证明树）现在会缩小到正文宽度，与{slc}中已有的做法相同；高于页面的表格会缩小到页面之内。",
 'hi': "- बाकी छह पाठ्यपुस्तकों और संपूर्ण पाठ में हाशिये से बाहर निकलने वाली पंक्तियाँ (बहुत चौड़े सूत्र, तालिकाएँ, व्युत्पत्तियाँ, सत्य-वृक्ष और प्रमाण-वृक्ष) अब पाठ की चौड़ाई तक छोटी की जाती हैं, जैसा {slc} में पहले से होता था; पृष्ठ से ऊँची तालिका पृष्ठ में समाने के लिए छोटी की जाती है।",
 'te': "- మిగిలిన ఆరు పాఠ్యపుస్తకాల్లో, పూర్తి పాఠంలో అంచు దాటిన పంక్తులు (మరీ వెడల్పైన సూత్రాలు, పట్టికలు, వ్యుత్పత్తులు, టాబ్లోలు, నిరూపణ వృక్షాలు) ఇప్పుడు {slc}లో ఇప్పటికే చేసినట్లుగా పాఠం వెడల్పుకు తగ్గించబడతాయి; పేజీ కంటే ఎత్తైన పట్టిక పేజీలో పట్టేలా తగ్గించబడుతుంది.",
 'tr': "- Diğer altı ders kitabında ve tam metinde kenar boşluğunu aşan satırlar (fazla geniş formüller, tablolar, türetimler, tableau ağaçları ve ispat ağaçları) artık {slc}'da zaten yapıldığı gibi metin genişliğine küçültülüyor; sayfadan yüksek bir tablo sayfaya sığacak biçimde küçültülüyor.",
 'ps': "- په نورو شپږو درسي کتابونو او بشپړ متن کښې هغه کرښې چې له څنډې وتلې وې (ډېر پلن فورمولونه، جدولونه، اشتقاقونه، تابلوګانې او د ثبوت ونې) اوس د متن تر پلنوالي پورې کوچنۍ کېږي، لکه څنګه چې په {slc} کښې دمخه کېدل؛ هغه جدول چې له پاڼې لوړ وي، داسې کوچنی کېږي چې په پاڼه کښې ځای شي.",
 'pnb': "- باقی چھ درسی کتاباں تے پورے متن وچ حاشیے توں باہر نکلن والیاں سطراں (بہت چوڑے فارمولے، جدول، اخذ، تابلو تے ثبوت دے رُکھ) ہُن متن دی چوڑائی تک چھوٹیاں کیتیاں جاندیاں نیں، جیویں {slc} وچ پہلاں توں ہوندا سی؛ صفحے توں اُچا جدول صفحے وچ سما جان لئی چھوٹا کیتا جاندا اے۔",
 'ta': "- மற்ற ஆறு பாடநூல்களிலும் முழு உரையிலும் ஓரத்தைத் தாண்டி நீண்ட வரிகள் (மிக அகலமான சூத்திரங்கள், அட்டவணைகள், வருவித்தல்கள், அட்டவணை மரங்கள், நிறுவல் மரங்கள்) இப்போது {slc} நூலில் ஏற்கெனவே செய்யப்பட்டது போல உரையின் அகலத்துக்குச் சுருக்கப்படுகின்றன; பக்கத்தைவிட உயரமான அட்டவணை பக்கத்துக்குள் அடங்கும்படி சுருக்கப்படுகிறது.\n"
       "- நீண்ட தமிழ்ச் சொற்களால் வரிக்குள் அடங்காத எண்ணிடப்பட்ட காட்சிச் சமன்பாடுகள் சிறிய எழுத்தில் அமைக்கப்படுகின்றன; வாழ்க்கைக் குறிப்புகளில் படங்களுக்கு அருகிலுள்ள இடமும் இணைப்புகளில் உள்ள இணைய முகவரிகளின் வரி முறிப்பும் இப்போது {slc} நூலில் உள்ளது போலவே உள்ளன.",
}
HEAD = {'es': 'Cambios respecto a `{prev}`:', 'id': 'Perubahan dibandingkan dengan `{prev}`:', 'fr': 'Changements depuis la version {prevv} :',
        'zh': '与 `{prev}` 相比的改动：', 'hi': '`{prev}` की तुलना में बदलाव:', 'te': '`{prev}` విడుదలతో పోలిస్తే మార్పులు:',
        'tr': '`{prev}` sürümüne göre değişen:', 'ps': 'د `{prev}` په پرتله په دې نسخه کښې بدلونونه:', 'pnb': '`{prev}` دے مقابلے وچ تبدیلیاں:',
        'ta': '`{prev}` பதிப்புடன் ஒப்பிடுகையில் மாற்றங்கள்:'}

def main():
    prev_rows = {r.split('\t')[0]: r.split('\t') for r in (R / 'tb7_releases.tsv').read_text(encoding='utf-8').splitlines() if r}
    out = []
    for row in (R / 'fit_input.tsv').read_text(encoding='utf-8').splitlines():
        if not row.strip(): continue
        l, commit, tag, title = row.split('\t')
        if l == 'fr':
            src = R / 'fr_rel_140.md'; repo = 'OpenLogic-fr'; prev = 'v1.4.0'; oldc = '6fb1dd82'
        else:
            src = R / f'{l}_rel_tb7.md'; repo = prev_rows[l][1]; prev = prev_rows[l][3]; oldc = prev_rows[l][2]
        t = src.read_text(encoding='utf-8')
        # the commit: full hash and its 7-character form, in the first paragraph
        full_old = re.search(r'tree/([0-9a-f]{40})', t).group(1)
        assert full_old.startswith(oldc[:7]), (l, full_old, oldc)
        t = t.replace(full_old, commit).replace('`' + full_old[:7] + '`', '`' + commit[:7] + '`')
        lines = t.split('\n')
        # the changes section: from its heading to the paragraph after its bullets
        i = next(k for k, x in enumerate(lines) if x.strip().endswith((':', '：')) and ('`v' in x or 'version 1.3.1' in x or 'version' in x and l == 'fr'))
        j = i + 1
        while j < len(lines) and (lines[j].strip() == '' or lines[j].startswith('- ') or lines[j].startswith('  ')): j += 1
        head = HEAD[l].format(prev=prev, prevv=prev.lstrip('v'))
        new = [head, ''] + (B[l].format(slc=SLC[l]) + '\n' + MORE[l]).split('\n') + ['']
        lines = lines[:i] + new + lines[j:]
        if l in FILES_AFTER:   # a further files line (Punjabi: the Naskh PDFs), after the complete text
            k = next(n for n, x in enumerate(lines) if x.startswith('- ') and ('`open-logic-complete-%s.pdf`' % l) in x)
            lines.insert(k + 1, FILES_AFTER[l])
        (R / f'{l}_rel_fit.md').write_text('\n'.join(lines), encoding='utf-8')
        out.append('\t'.join([l, repo, commit, tag, title, prev]))
        print(l, 'notes', len(lines), 'lines; changes section was lines', i + 1, '-', j)
    (R / 'fit_releases.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')

if __name__ == '__main__':
    main()
