import { readFile, readdir, stat } from "node:fs/promises";
import { createHash } from "node:crypto";
import { resolve } from "node:path";
import { checkPublicRecord } from './modern-catalogue.mjs';
import { editionRouting } from './catalogue-render.mjs';

const root = resolve(import.meta.dirname, "..");
const failures = [];
const check = (condition, message) => { if (!condition) failures.push(message); };
const read = path => readFile(resolve(root, path), "utf8");

const [html, css, script, rawCatalogue, hosting] = await Promise.all([
  read("index.html"),
  read("site.css"),
  read("site.js"),
  read("catalogue/editions.json"),
  read(".openai/hosting.json")
]);
const catalogue = JSON.parse(rawCatalogue);
checkPublicRecord(catalogue);
const hostingConfig = JSON.parse(hosting);

check(Array.isArray(catalogue.editions), "catalogue.editions must be an array");
check(catalogue.editions.length >= 20, "expected at least 20 edition records");
check(new Set(catalogue.editions.map(item => item.id)).size === catalogue.editions.length, "edition IDs must be unique");
for (const edition of catalogue.editions.filter(item=>item.metadata_sources)) {
  const product=edition.products?.find(item=>item.tag===edition.release_tag);
  const manifestAsset=edition.release_facts?.assets.find(item=>item.name==='release.json');
  check(product && product.reader_units===edition.standalone_reader_units, `${edition.id}: selected product must retain its recorded reader scope`);
  check(manifestAsset?.url===product?.manifest.url && manifestAsset?.sha256===product?.manifest.sha256, `${edition.id}: selected release manifest must match the public asset identity`);
  for(const file of edition.ordered_downloads||[])check(product?.assets.some(asset=>asset.name===file.name && asset.url===file.url && asset.bytes===file.bytes && asset.sha256===file.sha256), `${edition.id}: current reader download must match its verified release manifest`);
  check(edition.products.every(item=>item.all_gates_pass===item.gates.every(g=>g.status==='pass')), `${edition.id}: preserve failed and unperformed checks`);
}
// Historical checks of the 14 Oct reflowable card stay bound to the files they checked; the card is on the sync
// release of 30 Nov 2026 since that day (its PDFs carry the English changes and the two Cauchy corrections).
const indonesianSourceEdition = JSON.parse(await read("evidence/INDONESIAN_20260814_CATALOGUE_SNAPSHOT_20261130.json"));
const indonesianLive = catalogue.editions.find(item => item.id === "openlogic-id");
if (["id-olp-0722-sync-20261130", "id-olp-0722-english-errata-20261130"].includes(indonesianLive.release_tag)) {
  // 30 Nov 2026: the day's second release (the six older English errata) has the same files, pages and links.
  const idSync = JSON.parse(await read(indonesianLive.evidence.current_format_readback));
  check(idSync.files.length === 9 && idSync.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Indonesian sync release needs nine anonymous release-file matches");
  check(indonesianLive.ordered_downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP" && indonesianLive.ordered_downloads.every(item => idSync.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Indonesian sync downloads must match the readback");
  check(indonesianLive.readers[0].pages === 1275 && indonesianLive.source_units_translated === 722, "Indonesian sync: 722 units in the standalone PDF");
  check(indonesianLive.supplementary_downloads[0].downloads.every(item => idSync.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Indonesian main and supplement PDFs must match the readback");
  const reflowable = indonesianLive.supplementary_downloads.find(group => group.downloads.some(item => item.format === "HTML"));
  // 1 Dec 2026: the HTML and EPUB rebuilt on the text of 30 Nov, with the hosted HTML equal to the release's 09d.
  const idReflow = JSON.parse(await read(indonesianLive.evidence.reflowable_current_readback));
  check(idReflow.files.length === 5 && idReflow.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Indonesian reflowable release needs five anonymous release-file matches");
  check(reflowable && reflowable.downloads.filter(item => item.format !== "HTML").length === 3 && reflowable.downloads.filter(item => item.format !== "HTML").every(item => idReflow.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Indonesian HTML/EPUB files must match the readback");
  check(idReflow.hosted_html.files.length === 124 && idReflow.files.some(file => file.name === idReflow.hosted_html.from && file.sha256 === idReflow.hosted_html.from_sha256), "Indonesian hosted HTML must come from the release's HTML ZIP");
  for (const item of idReflow.hosted_html.files) check(createHash("sha256").update(await readFile(resolve(root,"readers/id-722",item.name))).digest("hex") === item.sha256, "Indonesian online reader differs from the release's HTML: " + item.name);
  check(indonesianLive.public_source_checkpoint.commit === idSync.tag_commit && indonesianLive.metadata_language === "id" && indonesianLive.ui_labels.source_zip === "Sumber ZIP", "Indonesian sync: source checkpoint at the tag commit, localized labels");
}
const indonesianSourceAudit = JSON.parse(await read(indonesianSourceEdition.evidence.source_preservation_readback));
const indonesianHistorical = indonesianSourceEdition.supplementary_downloads.find(x => x.title === "PDF historis dan sumbernya").downloads;
check(indonesianHistorical.map(x => x.format).join(",") === "PDF,TEX,ZIP", "Historical Indonesian PDF must retain its exact paired TEX/full ZIP");
check(indonesianSourceEdition.ordered_downloads.map(x => x.format).join(",") === "TEX,ZIP,HTML,EPUB", "Reflowable Indonesian reader needs direct complete source, ZIP, online HTML and EPUB");
const indonesianExport = JSON.parse(await read(indonesianSourceEdition.evidence.reflowable_readback));
check(indonesianExport.cakupan.unit_unik === 722 && indonesianExport.cakupan.berkas_native === 771 && indonesianExport.pemeriksaan.reproduksi_bita_identik && indonesianExport.pemeriksaan.pesan_epubcheck === 0, "Indonesian export must preserve all sources and reproduce the validated EPUB");
for (const item of indonesianSourceEdition.ordered_downloads.filter(x => x.format !== "HTML")) check(indonesianExport.public_downloads.some(x => x.url === item.url && x.bytes === item.bytes && x.sha256 === item.sha256 && x.status === "PASS"), "Every Indonesian reflowable download needs anonymous byte verification");
// The hosted files of 14 Oct were replaced on 1 Dec 2026 by those of the release of that day (checked above); the export of 14 Oct stays in its release.
check(indonesianSourceAudit.cakupan.unit_unik === 722 && indonesianSourceAudit.cakupan.berkas_native === 771 && indonesianSourceAudit.source_zip_members === 786, "Indonesian source preservation needs actual coverage and package replay");
check(indonesianSourceAudit.pemeriksaan.teks_1255_halaman_sama && indonesianSourceAudit.pemeriksaan.semua_tujuan_tautan_sama && indonesianSourceAudit.pemeriksaan.jumlah_tautan === 3359, "Indonesian reconstruction must preserve complete text and navigation");
for (const item of indonesianHistorical.slice(1)) check(indonesianSourceAudit.public_downloads.some(x => x.url === item.url && x.bytes === item.bytes && x.sha256 === item.sha256 && x.status === "PASS"), "Indonesian historical source links need anonymous byte readback");
check(indonesianSourceEdition.metadata_language === "id" && indonesianSourceEdition.ui_labels.source_zip === "Sumber ZIP", "Indonesian source access must be localized");
check(indonesianSourceAudit.zenodo_source_mirror === false && indonesianSourceEdition.evidence.source_preservation_zenodo_mirrored === true && indonesianExport.zenodo_mirrored === true && indonesianSourceAudit.full_linguistic_certification === false, "Do not overclaim Indonesian mirror or linguistic review");
check(indonesianSourceEdition.evidence.zenodo_anonymous_all_files_verified === true && indonesianExport.zenodo_all_public_bytes_verified === true && indonesianExport.zenodo_public_downloads.length === 26 && new Set(indonesianExport.zenodo_public_downloads.map(x => x.name)).size === 26 && indonesianExport.zenodo_public_downloads.every(x => x.status === "PASS" && /^[a-f0-9]{64}$/.test(x.sha256) && x.bytes > 0), "Indonesian Zenodo completion requires 26 distinct successful anonymous byte checks");
const accessible = catalogue.infrastructure.find(item => item.id === "openlogic-accessible-book");
check(accessible?.language_tag === "en" && accessible.readers.some(item => item.format === "EPUB"), "accessible English needs a selectable language label and explicit EPUB download");
check(accessible.name === "English — accessible / compatibility edition", "compatibility must be explicit in the edition name");
check(catalogue.editions.find(item => item.id === "openlogic-en-frozen-722")?.related_editions?.some(item => item.url === "#openlogic-accessible-book"), "English preservation card must point directly to the compatibility edition");
// The Iranian Persian edition now has two a699128f downloads. Keep all R11 tests on the R11 files below.
const faLive = catalogue.editions.find(item => item.id === "openlogic-fa-ir");
const faOld = faLive.historical_r11;
const persian = faOld ? {...faLive, ...faOld, ordered_downloads: faLive.supplementary_downloads.at(-1).downloads} : faLive;
if (faOld) {
  const files = faLive.ordered_downloads;
  const allAssets = faLive.release_facts.assets;
  const releaseURL = faLive.repository + '/releases/tag/' + faLive.release_tag;
  const matching = (a,b) => ['name','bytes','sha256','url'].every(k => a[k] === b[k]);
  check(faOld.release_tag === 'fa-ir-olp-0722-complete-r11-20261001' && faLive.previous_public_release === faOld.release,
    'Keep the R11 reader evidence attached to the October publication');
  if (faLive.layout === 'openlogic-locale-0c87d6b9') {
    check(faLive.release === releaseURL && faLive.release_facts.tag === faLive.release_tag && faLive.source_units_translated === 722 && faLive.standalone_reader_units === 722,
      'Persian 0c87d6b9 locale publication identity and 722-unit scope');
    check(files.every(f=>f.format === 'PDF') && files.length >= 3 && files[0].pages > 0 && files.every(f=>allAssets.some(a=>matching(f,a))),
      'Persian 0c87d6b9 downloads must match published release assets');
    check(faLive.download_summary.includes('بازبینی زبانی کل کتاب ادامه دارد') && faLive.evidence.complete_linguistic_certification === false &&
      faLive.ai_disclosure && faLive.ai_attribution,
      'Retain Persian coverage caveat and AI credits');
    const receipt = JSON.parse(await read(faLive.evidence.current_format_readback));
    check(receipt.mode === 'public' && receipt.editions['openlogic-fa-ir']?.tag === faLive.release_tag &&
      files.every(f=>receipt.files.some(r=>matching(f,r) && r.anonymous === true && r.matches === true)),
      'Persian 0c87d6b9 publication requires anonymous release receipt');
  } else if (marathiCurrent?.layout === "openlogic-locale-0c87d6b9" && marathiCurrent?.release_tag !== "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.["openlogic-mr-deva-in"]?.tag === m.release_tag && m.layout === "openlogic-locale-0c87d6b9", "Marathi 0c87d6b9 seven-book locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.length === 8 && d.every(x => x.format === "PDF") && d[0].pages > 0, "Marathi 0c87d6b9 complete PDF + seven screen textbooks");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "openlogic-mr-deva-in" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi 0c87d6b9 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else if (marathiCurrent?.release_tag === "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.mr?.tag === "v2026-12-21" && m.layout === "openlogic-locale-0c87d6b9", "Marathi v2026-12-21 0c87d6b9 locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.map(x=>x.format).join(",") === "PDF,PDF,PDF,ZIP" && d[0].pages === 799 && d[1].pages === 410 && d[2].pages === 513, "Marathi v2026-12-21 complete PDF (799p), SLC (410p), IL (513p) and source ZIP");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "mr" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi v2026-12-21 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else {
  check(/^fa-ir-olp-0722-a699128f-[0-9]{8}$/.test(faLive.release_tag) && faLive.release === releaseURL &&
    faLive.release_facts.tag === faLive.release_tag && faLive.layout === 'openlogic-locale-26.12',
    'Persian catalogue and release selection must identify the complete locale publication');
  check(faLive.source_units_translated === 722 && faLive.standalone_reader_units === 722 &&
    files.map(f=>f.format).join(',') === 'PDF,ZIP' && files.every(f=>f.scope_kind === 'complete' && f.source_units === 722)
    && files[0].pages > 0 && faLive.readers.length === 1 && matching(files[0],faLive.readers[0])
    && matching(files[1],faLive.source_archive), 'The Persian PDF and repository must each cover 722 units');
  check(allAssets.length === 3 && allAssets.some(f=>f.name === 'SHA256SUMS.txt') &&
    allAssets.every(f=>f.bytes > 0 && /^[0-9a-f]{64}$/.test(f.sha256) && f.url === faLive.repository + '/releases/download/' + faLive.release_tag + '/' + f.name) &&
    files.every(f=>allAssets.some(a=>matching(f,a))), 'Persian downloads must match the three published asset identities');
  check(faLive.download_summary.includes('بازبینی زبانی کل کتاب ادامه دارد') && faLive.evidence.complete_linguistic_certification === false &&
    faLive.ai_disclosure && faLive.ai_attribution && faLive.limitations.some(t=>t.includes('PROPOSED_CORRECTIONS_CARRIED.tsv')),
    'Retain Persian coverage caveat, AI credits and list of proposed corrections');
  const faReceipt = faLive.evidence.current_format_readback;
  check(/^evidence\/OLP_A699128F_LOCALE_FA_READBACK_[0-9]{8}\.json$/.test(faReceipt), 'The new Persian record needs a separate readback path');
  if (process.argv.includes('--fa-local-preview')) {
    check(faLive.current_local_configured_reader.public_release_sync_verified === false,
      'A local Persian preview cannot claim public verification');
  } else if (marathiCurrent?.layout === "openlogic-locale-0c87d6b9" && marathiCurrent?.release_tag !== "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.["openlogic-mr-deva-in"]?.tag === m.release_tag && m.layout === "openlogic-locale-0c87d6b9", "Marathi 0c87d6b9 seven-book locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.length === 8 && d.every(x => x.format === "PDF") && d[0].pages > 0, "Marathi 0c87d6b9 complete PDF + seven screen textbooks");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "openlogic-mr-deva-in" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi 0c87d6b9 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else if (marathiCurrent?.release_tag === "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.mr?.tag === "v2026-12-21" && m.layout === "openlogic-locale-0c87d6b9", "Marathi v2026-12-21 0c87d6b9 locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.map(x=>x.format).join(",") === "PDF,PDF,PDF,ZIP" && d[0].pages === 799 && d[1].pages === 410 && d[2].pages === 513, "Marathi v2026-12-21 complete PDF (799p), SLC (410p), IL (513p) and source ZIP");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "mr" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi v2026-12-21 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else {
    const receipt = await read(faReceipt).then(JSON.parse, err=>{if(err.code === 'ENOENT') return null; throw err;});
    check(receipt && receipt.mode === 'public' && !receipt.preview_not_a_readback &&
      receipt.tag === faLive.release_tag && /^[0-9a-f]{40}$/.test(receipt.tag_commit) && receipt.files.length === 3 &&
      allAssets.every(a=>receipt.files.some(f=>matching(a,f) && f.anonymous === true && f.matches === true &&
        (f.name !== files[1].name || f.zip_crc_ok === true))), 'Persian publication requires the genuine anonymous release receipt');
  }
  }
}
for (const [id, count] of [["openlogic-fa-ir", 2], ["openlogic-interfarsi", 4]]) {
  const samples = (id === "openlogic-fa-ir" ? persian : catalogue.editions.find(item => item.id === id))?.readers?.filter(item => item.format === "EPUB" && item.scope_kind === "sample") || [];
  check(samples.length === count && samples.every(item => item.scope_kind === "sample" && item.source_units === 1 && item.source_unit_ids?.[0] === "OLP-0005"), `${id}: sample EPUBs must not be presented as complete readers`);
}
check(script.includes("[...accessible, ...data.editions]"), "accessible editions must be first-class selector/card entries");
const priorities = await read("PRIORITIES.md");
const persianPriority = priorities.split("\n").find(line => line.startsWith("1. **")) || "";
check(persianPriority.includes(persian.release) && persianPriority.includes(persian.evidence.manager_public_readback), "Persian priority must link its current published reader and evidence");
check(persianPriority.includes("all 722 source units") && persianPriority.includes("۷۲۲") && persianPriority.includes("does not establish full linguistic or human review"), "Persian priority must distinguish complete coverage from linguistic review");
check(persian.download_layout === "compact-grouped" && (persian.download_summary.includes("بازبینی همهٔ انتخاب‌های ترجمه") || persian.download_summary.includes("بازبینی زبانی کل کتاب") || persian.download_summary.includes("بازبینی زبانی و قراردادهای نمایشیِ باقی‌مانده")) && persian.download_summary.includes("ادامه دارد"), "Persian compact downloads must retain the localized review caveat");
check(persian.metadata_language === "fa-IR" && persian.metadata_direction === "rtl", "Persian metadata needs language and direction");
check(html.includes('site.js?v=20260930-interface-ps') && script.includes('edition.ui_labels?.complete_edition') && script.includes('edition.ui_labels?.script_samples'), "Localized navigation and current publication evidence must reach browsers");
check(persian.search_aliases?.includes("Persian") && persian.search_aliases?.includes("Farsi"), "Localized Persian must remain searchable by its English aliases");
check(persian.ui_labels?.script_samples?.includes("یک واحد") && persian.ui_labels?.publication_and_evidence, "Persian sample and metadata navigation must be localized");
const persianAudit = JSON.parse(await read(persian.evidence.manager_public_readback));
const persianMirror = JSON.parse(await read(persian.evidence.mirror_public_readback)).public_readback;
const persianR10Audit = JSON.parse(await read(persian.evidence.retained_reflowable_readback));
const persianGuide = await read(persian.reader_guide);
check(persianMirror.record_id === 23087813, "Persian current PDF needs exact R11 mirror evidence");
check(persianMirror.anonymous && persianMirror.all_assets_matched && persianMirror.files.length === 3 && persianMirror.files.every(f => f.github_matches && f.zenodo_matches && /^[0-9a-f]{64}$/.test(f.sha256)), "Persian R11 needs three files verified anonymously on both mirrors");
check(script.includes('item.scope_kind === "sample"') && script.includes('"download-samples"') && script.includes('download.setAttribute("aria-label", fullLabel)'), "Compact downloads need separate samples and full accessible labels");
check(persianGuide.includes('lang="fa-IR" dir="rtl"') && persianGuide.includes(persian.release) && persianGuide.includes(persian.evidence.manager_public_readback.split('/').pop()), "Persian guide must bind the current release and evidence");
check(persian.release_tag === persianAudit.release_tag && persian.release_commit === persianAudit.release_commit, "Persian release and evidence must agree");
check(persianAudit.package_checks.passed && persianAudit.package_checks.crc_passed && persianAudit.package_checks.source_manifest_entries_verified === 844 && persianAudit.package_checks.source_zip_entries === 845 && persianAudit.package_checks.embedded_sources_verified === 790 && persianAudit.package_checks.active_units_verified === 722 && persianAudit.package_checks.expected_ids_exact, "Persian R11 needs actual ZIP and cumulative-source byte/coverage replay");
check(persian.ordered_downloads.slice(0,3).map(x => x.format).join(',') === 'PDF,TEX,ZIP', "Persian PDF needs its matching direct LaTeX and source ZIP");
const persianCurrentDownloads = persian.ordered_downloads.filter(x => x.scope_kind !== 'sample');
check(persianCurrentDownloads.length === 3 && persianCurrentDownloads.every(x => x.download_label.includes("R11")), "Current Persian primary files must be explicitly R11");
for (const download of persianCurrentDownloads) check(persianMirror.files.some(f => f.name === download.name && f.url === download.url && f.bytes === download.bytes && f.sha256 === download.sha256 && f.github_matches && f.zenodo_matches), "Persian current download must match both public mirrors");
check(persianAudit.package_checks.direct_source_sha256 === persianCurrentDownloads[1].sha256 && persianAudit.package_checks.reproduction_summary.content.target_pdf_sha256 === persianCurrentDownloads[0].sha256, "Persian direct source and reproduction proof must bind the released files");
const persianCurrentReflowable = persian.supplementary_downloads?.[1]?.downloads || [];
const persianR11ReflowableAudit = JSON.parse(await read(persian.evidence.reflowable_readback));
check(persianCurrentReflowable.map(x => x.format).join(',') === 'TEX,ZIP,EPUB,HTML' && persianCurrentReflowable.every(x => x.download_label.includes('R11')), 'Current Persian reflowable readers need direct LaTeX, full source ZIP and explicit R11 labels');
check(persianR11ReflowableAudit.source_units === 722 && persianR11ReflowableAudit.reading_occurrences === 774 && persianR11ReflowableAudit.native_mathml === 42550 && persianR11ReflowableAudit.proof_svgs === 789 && persianR11ReflowableAudit.uncached_native_reproduction && persianR11ReflowableAudit.epubcheck.exit_code === 0 && persianR11ReflowableAudit.runtime.status === 'PASS', 'R11 reflowable evidence must bind native reconstruction, all math and runtime checks');
for (const download of persianCurrentReflowable) check(persianR11ReflowableAudit.github_files.some(f => f.name === download.name && f.url === download.url && f.bytes === download.bytes && f.sha256 === download.sha256 && f.status === 'PASS'), 'Every R11 reflowable asset requires exact anonymous GitHub readback');
check(persianR11ReflowableAudit.zenodo_new_files_mirrored === false && persianR11ReflowableAudit.full_linguistic_certification === false, 'Do not overclaim the pending R11 format mirror or linguistic audit');
const persianReflowable = persian.supplementary_downloads?.[2]?.downloads || [];
check(persianReflowable.map(x => x.format).join(',') === 'EPUB,TEX,ZIP,HTML' && persianReflowable.every(x => x.download_label.includes("R10")), "Retained reflowable files must expose matched EPUB/TEX/ZIP/HTML and explicit R10 labels");
check(persian.supplementary_downloads[2].note.includes("R11") && persian.public_assets.reflowable_revision === 'R11+sequent-reviewed-20261015' && persian.download_summary.includes("R11") && persianAudit.retained_reflowable.r11_corrections_integrated === false, "Retained historical R10 evidence must not be rewritten as R11 evidence");
for (const download of persianReflowable) check(persianR10Audit.public_readback.files.some(f => f.name === download.name && f.url === download.url && f.bytes === download.bytes && f.sha256 === download.sha256 && f.github_matches && f.zenodo_matches), "Retained R10 download must retain its own dual-mirror evidence");
check(persianR10Audit.package_checks.namespace_check.pass && persianR10Audit.package_checks.namespace_check.xhtml_documents === 777 && persianR10Audit.package_checks.namespace_check.mathml_roots === 42607, "Retained Persian R10 EPUB needs actual MathML namespace evidence");
check(persianR10Audit.package_checks.passed && persianR10Audit.package_checks.epub.distinct_units === 722 && persianR10Audit.package_checks.html.units === 722, "Retained Persian EPUB/HTML need actual 722-unit structural evidence");
check(persianR10Audit.package_checks.source_packages.length === 2 && persianR10Audit.package_checks.source_packages.every(p => p.crc_passed && p.direct_source_matches.length > 0), "Historical R10 source packages must retain matching LaTeX evidence");
// New corrected reader evidence supplements, never replaces, historical R11/R10 checks.
const persianCorrected = JSON.parse(await read(persian.evidence.corrected_reflowable_readback));
const persianCorrectedDownloads = persian.supplementary_downloads[0].downloads;
check(persianCorrectedDownloads.map(x => x.format).join(',') === 'TEX,ZIP,HTML,EPUB,ZIP', 'Corrected Persian reader requires direct full source, full reconstruction ZIP, HTML, EPUB and offline reader');
check(persianCorrected.source_units === 722 && persianCorrected.reading_occurrences === 774 && persianCorrected.correction_occurrences === 365 && persianCorrected.changed_units === 54 && persianCorrected.new_correction_occurrences === 188 && persianCorrected.explicit_math_repairs === 32 && persianCorrected.localized_navigation_links === 36 && persianCorrected.native_mathml === 42571 && persianCorrected.proof_svgs === 789, 'Corrected reader must bind full source coverage and its bounded correction scope');
const persianReviewedDisplays=['0060-FOL','0061-FOL','0062-FOL','0065-PL','0065-FOL','0066-PL','0066-FOL','0068-PL','0068-FOL','0078-PL','0078-FOL','0081-PL','0081-FOL','0080-FOL','0082-FOL','0083-FOL'];
check(persianCorrected.uncached_native_reproduction === 'PASS_COMPOSED_NATIVE_TO_CHAPTER_HTML_REPRODUCTION' && persianCorrected.runtime.status === 'PASS' && persianCorrected.runtime.runs.length === 2 && persianCorrected.runtime.runs.every(r => r.samples.length === 27 && persianReviewedDisplays.every(id => r.samples.some(s => s.href === 'text/unit-OLP-'+id+'.xhtml' && s.needle && s.reachable && s.math > 0)) && r.internalReference && r.nextButtonTarget) && persianCorrected.runtime.offline_file_open === 'PASS', 'Corrected HTML needs native reconstruction, both proof-system and sequent contexts, prior propositional samples, inline math reachability and interactive/offline tests');
for (const file of persianCorrected.online_files) check(file.status === 'PASS' && createHash('sha256').update(await readFile(resolve(root,'readers/fa-ir-sequent-reviewed-20261015',file.name))).digest('hex') === file.sha256, 'Online Persian file must match anonymous bytes: ' + file.name);
check(persianCorrected.online_files.length === 9 && persianCorrected.source_zip_entries === 5335 && persianCorrected.preserved_original_source_entries === 5315, 'Complete browser source must preserve all original source entries');
for (const d of persianCorrectedDownloads.filter(x => x.format !== 'HTML')) check(persianCorrected.github_files.some(f => f.name === d.name && f.url === d.url && f.bytes === d.bytes && f.sha256 === d.sha256 && f.status === 'PASS'), 'Every corrected Persian download requires exact public readback');
check(persianCorrectedDownloads.find(x => x.format === 'HTML').url === persianCorrected.online_url && persian.readers.some(x => x.format === 'HTML' && x.url === persianCorrected.online_url) && persian.related_editions.some(x => x.url === persianCorrected.online_url), 'Corrected online reader must be discoverable on the Persian card');
check(persianCorrected.full_linguistic_certification === false && persianCorrected.zenodo_mirrored === false, 'Do not claim full linguistic review or an unpublished Zenodo mirror');
const priorPersianCorrected = JSON.parse(await read(persian.evidence.previous_corrected_reflowable_readback));
const priorPersianDownloads = persian.supplementary_downloads.find(g => g.title.includes('۱۴ اکتبر ۲۰۲۶')).downloads;
for (const d of priorPersianDownloads.filter(d => d.format !== 'HTML')) check(priorPersianCorrected.github_files.some(f => f.name === d.name && f.url === d.url && f.sha256 === d.sha256), 'Preserve previously published corrected Persian downloads');
const functionsChoices = JSON.parse(await read(persian.evidence.functions_choice_ledger));
check(functionsChoices.reviewed_paragraphs === 46 && functionsChoices.choice_rules === 15 && functionsChoices.full_corpus_language_acceptance === false, 'Functions audit retains bounded canon-use claims');
const persianSampleAudit = JSON.parse(await read(persian.evidence.retained_sample_readback));
for (const download of persian.ordered_downloads.filter(x => x.scope_kind === 'sample')) {
  check(persianSampleAudit.public_readback.files.some(f => f.url === download.url && f.bytes === download.bytes && f.sha256 === download.sha256 && f.matches), "Retained Persian sample must retain its original GitHub proof");
}
check(persian.readers.some(x => x.format === 'EPUB' && x.scope_kind === 'complete' && x.source_units === 722 && x.download_label.includes("اصلاح‌شده")), "Persian needs a separately labelled complete corrected EPUB");
check(persianAudit.full_linguistic_certification === false && persian.evidence.complete_linguistic_certification === false, "Persian structural coverage must not imply complete canon review");
check(html.includes('href="#openlogic-accessible-book"') && html.includes('class="featured-reader"'), "accessible edition needs prominent top navigation and reading links");
check(script.includes('"Download EPUB"'), "EPUB downloads must be exposed on edition cards");
if (accessible.currentness_checked?.speech_repair_successor_published === true) {
  const delivery = JSON.parse(await read(accessible.evidence.public_readback));
  check(delivery.status === "PASS_PUBLIC_DELIVERY" && delivery.github_downloads.files.length === 9, "published repair claim needs its verified public delivery receipt");
  check(delivery.html.commit === accessible.currentness_checked.html_commit, "online repair claim must match its published reader commit");
  for (const format of accessible.readers.filter(item => item.format === "EPUB" || /\.zip(?:\?|$)/.test(item.url))) {
    check(delivery.github_downloads.files.some(file => file.url === format.url && file.bytes === format.bytes && file.sha256 === format.sha256 && file.matches), "each download must match its public byte receipt");
  }
} else check(accessible.currentness_checked?.speech_repair_successor_published === false, "repair publication status must be explicit");
check(catalogue.editions.every(item => item.id && item.name && item.language_tag), "every edition needs id, name, and language tag");
const french = catalogue.editions.find(item => item.id === "openlogic-fr");
const punjabi = catalogue.editions.find(item => item.id === "openlogic-pnb-arab-pk");
const currentLinkBytes = JSON.parse(await read("evidence/BASELINE_LINK_BYTES_20261113.json"));
if (punjabi?.release_tag === "v0.2.0") {
  check(punjabi.standalone_reader_units === 7 && punjabi.source_units_translated === 26, "Punjabi reader7/source26 scope must remain distinct");
  check(punjabi.ordered_downloads?.[0]?.format === "PDF" && punjabi.ordered_downloads?.[1]?.format === "TEX" && punjabi.ordered_downloads?.[2]?.format === "ZIP", "Punjabi needs PDF, direct cumulative LaTeX, then full source ZIP");
  check(punjabi.ordered_downloads?.[2]?.sha256 === "64bec0f191b943279e6bfa728c65104c11b871911afa79e941c6a92d92de6a9f", "Punjabi must link the corrected cumulative-source ZIP");
  check(punjabi.readers?.some(item => item.format === "EPUB" && item.source_units === 7 && item.sha256 === "fd8a878c1d6159cd5917444449a6fb56c7551f61719182d010448ad6893fa0ba"), "Punjabi needs its verified seven-unit EPUB");
  const intake = JSON.parse(await read(punjabi.evidence.public_readback));
  const punjabiFiles = intake.files.filter(file => file.lane === "pnb-Arab-PK");
  check(punjabiFiles.length === 13 && punjabiFiles.every(file => file.matches), "Punjabi intake needs eleven Zenodo files and two GitHub masters verified");
  for (const item of punjabi.ordered_downloads) check(currentLinkBytes.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.matches && file.anonymous), "Punjabi download not in current public receipt");
  check(script.includes("orderedDownloads.forEach"), "Renderer must preserve edition download order");
}
if (punjabi?.release_tag === "v0.4.2") {
  // 1 Dec 2026: v0.4.2 adds the EPUB and the offline HTML with the text of v0.4.1; the PDFs and their LaTeX are v0.4.1's.
  const pnb042 = JSON.parse(await read(punjabi.evidence.current_format_readback));
  const inPnb = item => pnb042.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes);
  check(pnb042.files.length === 9 && pnb042.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Punjabi v0.4.2 needs nine anonymous release-file matches");
  check(punjabi.ordered_downloads.map(item => item.format).join(",") === "PDF,PDF,TEX,TEX,ZIP,EPUB,HTML" && punjabi.ordered_downloads.every(inPnb), "Punjabi v0.4.2 downloads must match the readback");
  check(punjabi.readers[0].pages === 1317 && punjabi.readers[1].pages === 1018 && punjabi.standalone_reader_units === 722 && punjabi.source_units_translated === 722 && punjabi.epub_reader_units === 722, "Punjabi v0.4.2: 722 units in the PDFs and the EPUB");
}
// Punjabi on its Open Logic a699128f locale release: Nastaliq and Naskh PDFs built from the edition repository placed at
// OpenLogic/locale/pnb, and that repository as a ZIP, all read back anonymously; the v0.4.2 files stay offered as a supplementary group.
if (punjabi?.release_tag === "v0.5.0-olp-a699128f") {
  const pnbLocale = JSON.parse(await read(punjabi.evidence.current_format_readback));
  check(punjabi.layout === "openlogic-locale-26.12" && pnbLocale.layout === "openlogic-locale-26.12" && pnbLocale.tag === punjabi.release_tag && pnbLocale.tag_commit === punjabi.public_source_checkpoint_commit, "Punjabi 26.12 locale release identity");
  check(punjabi.ordered_downloads.map(x => x.format).join(",") === "PDF,PDF,ZIP", "Punjabi 26.12 offers its Nastaliq PDF, Naskh PDF and repository ZIP");
  for (const asset of punjabi.ordered_downloads) check(pnbLocale.files.some(f => f.url === asset.url && f.bytes === asset.bytes && f.sha256 === asset.sha256 && f.anonymous && f.matches), "Punjabi 26.12 download needs its anonymous readback");
  check(pnbLocale.book.units_included === 722 && punjabi.readers[0].pages === pnbLocale.book.nastaliq_pages && punjabi.readers[1].pages === pnbLocale.book.naskh_pages && pnbLocale.files.some(f => f.name.endsWith(".zip") && f.zip_crc_ok), "Punjabi 26.12 PDFs: 722 units and their page counts");
  const pnbPrevious = (punjabi.supplementary_downloads || []).find(g => g.title.includes("v0.4.2"))?.downloads || [];
  const pnbPrevReadback = JSON.parse(await read(punjabi.evidence.previous_format_readback));
  check(pnbPrevious.map(x => x.format).join(",") === "PDF,PDF,TEX,TEX,ZIP,EPUB,HTML" && pnbPrevious.every(item => pnbPrevReadback.files.some(f => f.url === item.url && f.sha256 === item.sha256 && f.bytes === item.bytes && f.matches)), "Punjabi v0.4.2 files stay offered with their readback");
  check(punjabi.ai_disclosure.startsWith("AI-translated by ") && punjabi.ai_disclosure.endsWith("No independent human or native-speaker review is claimed.") && !/AI-assisted|Astra Pro|\(Ultra\)/.test([punjabi.ai_disclosure, ...punjabi.limitations].join(" ")), "Punjabi exact AI disclosure");
}
if (["v0.4.0", "v0.4.1"].includes(punjabi?.release_tag)) {
  // 30 Nov 2026: the day's second release (the six older English errata) has the same files, pages and links.
  // 30 Nov 2026: v0.4.0 carries the English changes of 30 Nov in both PDFs and their LaTeX; its EPUB and offline HTML
  // were not rebuilt, so v0.3.1's 722-unit EPUB and HTML stay offered as supplementary downloads.
  const punjabi040 = JSON.parse(await read(punjabi.evidence.current_format_readback));
  check(punjabi040.files.length === 6 && punjabi040.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Punjabi v0.4.0 needs six anonymous release-file matches");
  check(punjabi040.source_package_translation_units === 722 && punjabi.source_units_translated === 722 && punjabi.standalone_reader_units === 722, "Punjabi v0.4.0: 722 translated units in every reader");
  check(punjabi.ordered_downloads.every(item => punjabi040.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Punjabi v0.4.0 downloads must match the readback");
  check(punjabi.readers.filter(item => item.format === "PDF").length === 2, "Punjabi v0.4.0 needs both PDFs");
  check((punjabi.supplementary_downloads || []).flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722 && item.url.includes("/v0.3.1/")), "Punjabi v0.4.0 keeps v0.3.1's 722-unit EPUB offered");
  check(punjabi.public_source_checkpoint_commit === punjabi040.tag_commit, "Punjabi source link must be the v0.4.0 tag commit");
}
if (punjabi?.release_tag === "v0.3.1") {
  // 28 Nov 2026: v0.3.1 (13 Nov) holds all 722 units in every format; anonymous readback of all eight release files.
  const punjabi031 = JSON.parse(await read(punjabi.evidence.current_format_readback));
  check(punjabi031.files.length === 8 && punjabi031.files.every(file => file.anonymous && file.matches), "Punjabi v0.3.1 needs eight anonymous release-file matches");
  check(punjabi031.source_package_translation_units === 722 && punjabi.source_units_translated === 722 && punjabi.standalone_reader_units === 722, "Punjabi v0.3.1: 722 translated units in every reader");
  check(punjabi.ordered_downloads.every(item => punjabi031.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Punjabi v0.3.1 downloads must match the readback");
  check(punjabi.readers.filter(item => item.format === "PDF").length === 2 && punjabi.readers.some(item => item.format === "EPUB" && item.source_units === 722), "Punjabi v0.3.1 needs both PDFs and the 722-unit EPUB");
  check(punjabi.public_source_checkpoint_commit === punjabi031.tag_commit, "Punjabi source link must be the v0.3.1 tag commit");
}
check(french?.language_tag === "fr", "French catalogue entry missing");
if (french?.release_tag === "v0.1.0-ensembles") {
  check(french.source_units_translated === 7 && french.standalone_reader_units === 7, "French v0.1.0 contains exactly 7/722 units");
  check(french.status?.includes("partial") && french.readers?.[0]?.pages === 11, "French v0.1.0 is an 11-page partial edition, not a complete reader");
}
if (french?.release_tag === "v0.2.0-ensembles-relations") {
  check(french.source_units_translated === 16 && french.standalone_reader_units === 16, "French v0.2.0 contains exactly 16/722 units");
  check(french.status?.includes("partial") && french.readers?.[0]?.pages === 22, "French v0.2.0 is a 22-page partial edition");
  check(french.evidence?.documented_editorial_choices === 50, "French v0.2.0 bundles 50 editorial choices, not the later private audit");
}
check(script.includes('"fr": "Français"'), "French native-language selector label missing");
if (french?.release_tag === "v0.3.0-ensembles-relations-fonctions") {
  check(french.source_units_translated === 23 && french.standalone_reader_units === 23, "French v0.3.0 contains exactly 23/722 released units");
  check(french.status?.includes("partial") && french.readers?.[0]?.pages === 31, "French v0.3.0 is a 31-page partial edition");
  check(french.evidence?.documented_editorial_choices === 249, "French v0.3.0 bundles 249 editorial choices");
  check(french.readers?.[0]?.sha256 === "b4dd8366ea46b69e7e05183bfba40c968609a799ba7e992eeee8247e814602f7", "French v0.3.0 reader identity mismatch");
  check(french.limitations?.some(text => text.includes("uniqueness")), "French inherited cross-reference finding must remain disclosed");
}
const romanceReaderIntake = JSON.parse(await read("evidence/ROMANCE_READERS_722_LOCAL_INTAKE_20260920.json"));
const romancePublic = JSON.parse(await read("evidence/ROMANCE_READERS_PUBLIC_20260925.json"));
for (const [id, pages, bytes, sha256] of [
  ["openlogic-es", 1140, 6173137, "7c58463f0e74ebcbb2a17dfd8696a09aae56b29bc8502347a5bd1c2504ae3a46"],
  ["openlogic-pt-br", 1124, 6134799, "1ea7bb4707f6e348336354f2d3444ade6c6829643230db70f2e88d0ea599e534"]
]) {
  const edition = catalogue.editions.find(item => item.id === id);
  const intake = romanceReaderIntake.editions.find(item => item.id === id);
  check(edition?.source_units_translated === 722, `${id}: target-tree count must be 722`);
  check(edition?.standalone_reader_units === 722 && edition.retained_units_outside_reader === 0, `${id}: complete local reader must be listed as 722+0`);
  check(edition?.current_local_configured_reader?.complete_for_configuration === true && edition.current_local_configured_reader.source_units_rendered === 722 && edition.current_local_configured_reader.alternate_units_outside_reader === 0 && edition.current_local_configured_reader.integrates_all_722_units === true, `${id}: local reader must integrate all 722 translated units`);
  check(edition?.current_local_configured_reader?.pages === pages && edition.current_local_configured_reader.bytes === bytes && edition.current_local_configured_reader.sha256 === sha256, `${id}: wrong local complete-reader PDF identity`);
  check(edition?.current_local_reader_recorded_paths === 722 && edition.current_local_reader_missing_paths === 0, `${id}: reader recorder closure must be 722/722`);
  check(edition?.current_local_configured_reader?.public_release_sync_verified === true, `${id}: public722 delivery required`);
  const delivery = romancePublic.editions[id];
  check(delivery.github.complete && delivery.zenodo.complete && delivery.source_units === 722, `${id}: both mirrors verified`);
  // The Spanish card is on its Open Logic a699128f locale release since 10 Dec 2026. These two checks stay bound to the 25 Sep reader,
  // whose files the card keeps offering as a supplementary group.
  const romanceDownloads = id === "openlogic-es" && (["v2026-12-10-olp-a699128f", "v2026-12-11-olp-a699128f", "v2026-12-21.2", "v2026-12-21.4"].includes(edition.release_tag) || edition.layout === "openlogic-locale-0c87d6b9") ? (edition.supplementary_downloads || []).find(group => group.title.includes("1140"))?.downloads || [] : edition.ordered_downloads;
  check(romanceDownloads.slice(0,3).map(x=>x.format).join(",") === "PDF,TEX,ZIP", `${id}: download order`);
  for (const asset of romanceDownloads) check(delivery.github.public_readback.some(f=>f.url===asset.url && f.bytes===asset.bytes && f.sha256===asset.sha256 && f.matches), `${id}: unmatched download`);
  check(delivery.zenodo.anonymous_public_readback.some(f=>f.sha256===sha256 && f.bytes===bytes && f.matches), `${id}: Zenodo PDF identity`);
  check(delivery.direct_tex_target_files === 722 && edition.public_reader_verification.source_archive_complete, `${id}: complete editable sources required`);
  check(intake?.loaded_target_files === 722 && intake.unloaded_target_paths === 0 && intake.missing_target_files === 0 && intake.ledger_hash_mismatches === 0 && intake.locale_skipped_files === 0, `${id}: exact local closure evidence failed`);
  check(intake?.reader_pages === pages && intake.reader_bytes === bytes && intake.reader_sha256 === sha256 && intake.visual_result.startsWith("PASS"), `${id}: catalogue identity must match the visually checked intake`);
}
// Cards on the Open Logic 26.12 locale releases of 6 Dec 2026: the complete PDF built from the edition repository placed at
// OpenLogic/locale/<langid>, and that repository at the release as a ZIP, both read back anonymously; the files the cards offered
// before stay offered as supplementary groups of their releases.
for (const [id, tag, pages] of [["openlogic-es", "v2026-12-10-olp-a699128f", 925], ["openlogic-es", "v2026-12-11-olp-a699128f", 925], ["openlogic-ta-taml-in", "v2.0.0-olp-a699128f", 1121], ["openlogic-ta-taml-in", "v2.0.1-olp-a699128f", 1118], ["openlogic-ta-taml-in", "v2.0.2-olp-a699128f", 1118], ["openlogic-tr", "tr-olp-0722-a699128f-20261210", 897], ["openlogic-tr", "tr-olp-0722-a699128f-20261211", 897], ["openlogic-te-telu-in", "v2.0.0-olp-a699128f", 872], ["openlogic-te-telu-in", "v2.0.1-olp-a699128f", 872], ["openlogic-id", "id-olp-0722-26.12-20261206", 957], ["openlogic-hi", "HI-OLP-PUB-0012", 833], ["openlogic-zh-hans-cn", "ZH-OLP-PUB-0010", 801]]) {
  const edition = catalogue.editions.find(item => item.id === id);
  if (edition?.release_tag !== tag) continue;
  const readback = JSON.parse(await read(edition.evidence.current_format_readback));
  check(edition.ordered_downloads.map(x => x.format).join(",") === "PDF,ZIP", `${id}: the 26.12 locale release offers its PDF and repository ZIP`);
  for (const asset of edition.ordered_downloads) check(readback.files.some(f => f.url === asset.url && f.bytes === asset.bytes && f.sha256 === asset.sha256 && f.anonymous && f.matches), `${id}: 26.12 download needs its anonymous readback`);
  check(edition.readers[0].pages === pages && readback.book.units_included === 722 && readback.book.pages === pages && readback.files.some(f => f.name.endsWith(".zip") && f.zip_crc_ok), `${id}: the 26.12 book has 722 units and ${pages} pages`);
  check((edition.supplementary_downloads || []).some(group => group.downloads.some(item => item.format === "PDF")), `${id}: the earlier complete PDF stays offered`);
}
const romance = catalogue.editions.find(item => item.id === "openlogic-romance-interlanguage");
check(romance?.canon_admitted_units === 55 && romance.canon_pending_units === 667, "Romance admission snapshot must remain 55+667");
check(romance?.canon_admission_snapshot?.event_id === "RSC-EVT-000486", "Romance counts need their exact admission snapshot");
check(romance?.current_local_configured_reader?.source_units_rendered === 722 && romance.current_local_configured_reader.public === false && romance.standalone_reader_units !== 722, "Romance local provisional reader must not be promoted to a public/canon-complete reader");
const romanceIntake = JSON.parse(await read(romance.evidence.local_reader_intake));
check(romanceIntake.checks.length === 15 && romanceIntake.checks.every(item => item.pass) && romanceIntake.deterministic_failures.length === 0, "Romance local reader needs its replayed identity/coverage checks");
check(romanceIntake.structural_coverage.loaded_targets === 722 && romanceIntake.translation_ledger_states.SOURCE_CRITICAL_COMPLETE === 55, "Romance loaded targets and admitted ledger rows must remain separate");
check(romance.current_local_configured_reader.sha256 === romanceIntake.reader.sha256.toLowerCase() && romance.current_local_configured_reader.bytes === romanceIntake.reader.bytes, "Romance catalogue must match current R2 bytes");
check(romance.local_reader_label === "Provisional standalone reader (local)" && script.includes("edition.local_reader_label"), "Romance local standalone-reader status must be visible");
const frGuDelivery = JSON.parse(await read("evidence/FRENCH_GUJARATI_PUBLIC_DELIVERY_20260919.json"));
const frGuSources = JSON.parse(await read("evidence/FRENCH_GUJARATI_SOURCE_PACKAGE_CHECKS_20260919.json"));
const guFulltextDelivery = JSON.parse(await read("evidence/GUJARATI_FULLTEXT_PUBLIC_READBACK_20260919.json"));
const guFulltextChecks = JSON.parse(await read("evidence/GUJARATI_FULLTEXT_SOURCE_CHECKS_20260919.json"));
const guModelsDelivery = JSON.parse(await read("evidence/GUJARATI_MODELS_THEORIES_PUBLIC_READBACK_20260920.json"));
const guModelsChecks = JSON.parse(await read("evidence/GUJARATI_MODELS_THEORIES_PACKAGE_CHECKS_20260920.json"));
const guBeyondDelivery = JSON.parse(await read("evidence/GUJARATI_BEYOND_PUBLIC_READBACK_20260920.json"));
const guBeyondChecks = JSON.parse(await read("evidence/GUJARATI_BEYOND_PACKAGE_CHECKS_20260920.json"));
const guBeyondSample = JSON.parse(await read("evidence/GUJARATI_BEYOND_CANON_SOURCE_SAMPLE_20260920.json"));
const gu199Delivery = JSON.parse(await read("evidence/GUJARATI199_PUBLIC_READBACK_20260921.json"));
const gu199Checks = JSON.parse(await read("evidence/GUJARATI199_SOURCE_PACKAGE_CHECKS_20260921.json"));
const gu270Delivery = JSON.parse(await read("evidence/GUJARATI270_PUBLIC_READBACK_20260927.json"));
const gu270Historical = JSON.parse(await read("evidence/GUJARATI_BEFORE_COMPLETE_20260930.json"));
const gu722 = JSON.parse(await read("evidence/GUJARATI722_MANAGER_INTAKE_20260930.json"));
const gu722Canon = JSON.parse(await read("evidence/GUJARATI722_CANON_SAMPLE_20260930.json"));
const gu270Checks = JSON.parse(await read("evidence/GUJARATI270_PACKAGE_CHECKS_20260927.json"));
const gu270Canon = JSON.parse(await read("evidence/GUJARATI270_CANON_SAMPLE_20260927.json"));
const french74 = JSON.parse(await read("evidence/FRENCH_READER74_MANAGER_INTAKE_20260920.json"));
check(french74.files.length === 8 && french74.files.every(file => file.matches), "French74 needs all eight anonymous mirror matches");
check(french74.source_package.static_assembly_matches_direct_tex && french74.source_package.complete_embedded_body_count === 74 && french74.source_package.external_body_imports === 0, "French74 needs complete matching cumulative source");
check(french74.source_package.frozen_english_files_matched === 722 && french74.qa.failures === 0, "French74 needs frozen source and structural checks");
const french111 = JSON.parse(await read("evidence/FRENCH_READER111_MANAGER_INTAKE_20261001.json"));
check(!JSON.stringify(french111).includes("\uFFFD"), "French111 public verification text must not contain replacement characters");
check(french111.files.length === 8 && french111.files.every(file => file.matches), "French111 needs eight anonymous mirror matches");
check(french111.source_package.static_assembly_matches_direct_tex && french111.source_package.complete_embedded_body_count === 111 && french111.source_package.external_body_imports === 0, "French111 requires complete cumulative source");
check(french111.source_package.frozen_english_files_matched === 722 && french111.source_package.aligned_draft_units === 132 && french111.qa.failures === 0, "French111 requires frozen-source and draft-alignment evidence");
check(french.metadata_language === "fr" && french.name === "Français" && french.ui_labels?.details === "Contenu et limites", "French card metadata must be in French");
const french111Current = french.release_tag === "v0.11.0-first-order-introduction";
if (french111Current) check(french.source_units_translated === 132 && french.reader_excluded_drafts.length === 21, "French source drafts must remain distinct from loaded reader units");
if (french.release_tag === "v1.0.0") {
  // 27 Nov 2026: v1.0.0 (13 Nov) holds all 722 units in its sources; its PDF and EPUB assemble 717.
  const french100 = JSON.parse(await read("evidence/CURRENT_FR_V100_FORMATS_20261127.json"));
  check(french100.files.length === 3 && french100.files.every(file => file.anonymous && file.matches), "French v1.0.0 needs three anonymous release-file matches");
  check(french.source_units_translated === 722 && french.standalone_reader_units === 717, "French v1.0.0: 722 source units, 717 in the reader");
  check(french.ordered_downloads.map(item => item.format).join(",") === "PDF,EPUB,ZIP", "French v1.0.0: PDF, EPUB, then the source ZIP");
  check(french.readers.some(item => item.format === "EPUB" && item.source_units === 717), "French v1.0.0: the 717-unit EPUB");
  for (const item of french.ordered_downloads) check(french100.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.matches), "French v1.0.0: download lacks matching byte evidence");
  check(french100.files.find(file => file.name === "openlogic-fr.pdf")?.pages === french.readers.find(item => item.format === "PDF")?.pages, "French v1.0.0: PDF page count must match its readback");
}
if (french.release_tag === "v1.1.0") {
  // 30 Nov 2026: v1.1.0 carries the English changes of 30 Nov (upstream 2e19d095 and the corrections proposed upstream);
  // the same reader plan as v1.0.0 (722 units in the sources, 717 in the PDF and EPUB).
  const french110 = JSON.parse(await read("evidence/CURRENT_FR_V110_FORMATS_20261130.json"));
  check(french110.files.length === 3 && french110.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "French v1.1.0 needs three anonymous release-file matches");
  check(french.source_units_translated === 722 && french.standalone_reader_units === 717, "French v1.1.0: 722 source units, 717 in the reader");
  check(french.ordered_downloads.map(item => item.format).join(",") === "PDF,EPUB,ZIP", "French v1.1.0: PDF, EPUB, then the source ZIP");
  check(french.readers.some(item => item.format === "EPUB" && item.source_units === 717), "French v1.1.0: the 717-unit EPUB");
  for (const item of french.ordered_downloads) check(french110.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.matches), "French v1.1.0: download lacks matching byte evidence");
  check(french110.files.find(file => file.name === "openlogic-fr.pdf")?.pages === french.readers.find(item => item.format === "PDF")?.pages, "French v1.1.0: PDF page count must match its readback");
}
check(frGuDelivery.files.length === 22 && frGuDelivery.files.every(file => file.matches), "French/Gujarati need all22 anonymous release-file checks");
for (const [id, units] of [...(french111Current ? [["openlogic-fr",111]] : []),["openlogic-gu-gujr-in",270]]) {
  const edition = id === "openlogic-gu-gujr-in" ? gu270Historical : catalogue.editions.find(item => item.id === id);
  check(edition.source_units_translated === (id === "openlogic-fr" ? 132 : units) && edition.standalone_reader_units === units, `${id}: source/reader scopes must match the verified package`);
  check(edition.ordered_downloads.slice(0,3).map(item => item.format).join(",") === "PDF,TEX,ZIP", `${id}: retain PDF/TeX/source-ZIP link order`);
  check(edition.readers.some(item => item.format === "EPUB" && item.source_units === units), `${id}: scoped EPUB missing`);
  const delivery = id === "openlogic-gu-gujr-in" ? gu270Delivery : french111;
  for (const item of edition.ordered_downloads) check(delivery.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.matches), `${id}: download lacks matching byte evidence`);
}
check(frGuSources.french.direct_tex_unique_embedded_sources === 51 && frGuSources.french.external_content_imports === 0, "French cumulative LaTeX must contain the51-unit body");
if (french111Current) check(french.direct_cumulative_source.sha256 === french.ordered_downloads[1].sha256, "French direct-source metadata must describe the current release");
// Preserve the tests of the historically inspected source package at its exact edition.
const gujaratiCurrent = JSON.parse(await read("evidence/GUJARATI_V101_CATALOGUE.json"));
check(gujaratiCurrent.source_units_translated === 722 && gujaratiCurrent.standalone_reader_units === 722 && gujaratiCurrent.readers[0].pages === 960, "Gujarati full reader requires722 units and960 pages");
check(gujaratiCurrent.version_doi === "10.5281/zenodo.23030256" && gujaratiCurrent.release_tag === "full-edition-v1.0.1", "Gujarati current lineage matches intake");
check(gujaratiCurrent.ordered_downloads.map(x=>x.format).join(",") === "PDF,TEX,ZIP", "Gujarati keeps PDF/direct LaTeX/source ZIP order");
check(gu722.files.length === 6 && gu722.files.every(x=>x.matches) && gu722.failures.length === 0, "Gujarati needs six fresh anonymous core matches and no package failures");
for (const item of gujaratiCurrent.ordered_downloads) check(gu722.files.some(x=>x.url===item.url && x.sha256===item.sha256 && x.bytes===item.bytes && x.matches), "Gujarati download requires byte evidence");
check(gu722.package.inventory_members===2829 && gu722.package.frozen_sources===722 && gu722.package.native_targets===722 && gu722.package.materialized_bodies===722 && gu722.package.current_segment_bindings===6732 && gu722.package.binding_failures.length===0, "Gujarati complete source and segment identities required");
check(gujaratiCurrent.epub_reader_units===270 && gujaratiCurrent.readers.find(x=>x.format==="EPUB").source_units===270 && gujaratiCurrent.status.includes("full-epub-pending") && !gu722.package.epub_in_this_release, "Gujarati old EPUB is not full722");
check(gujaratiCurrent.supplementary_downloads[0].downloads.every(x=>x.source_units===270 && x.scope_kind==="partial"), "Gujarati historical digital downloads remain partial");
check(!gu722.independent_full_linguistic_certification && !gu722.tex_rerun && gu722.visual.manager_pdf_pages.length===3, "Gujarati intake is not full linguistic certification or a new build");
check(gu722Canon.segment_id==="OLP-0576-B004" && gu722Canon.passages.every(x=>x.hash_matches && x.substantial_lines_match_original) && gu722Canon.glossary.render_matches && gu722Canon.math_multiset_exact && gu722Canon.references_exact, "Gujarati sample replays canon, source and target");
check(frGuSources.gujarati.native_content_files === 163 && frGuSources.gujarati.verified_exact_source_target_spans === 3630 && frGuSources.gujarati.ledger_binding_failures.length === 0, "Gujarati package needs163 sources and3630 exact source/target span checks");
check(guFulltextDelivery.files.length === 16 && guFulltextDelivery.files.every(file => file.matches), "Gujarati full-text repair needs all16 public file readbacks");
check(guFulltextChecks.full_text_reconstruction_byte_identical && guFulltextChecks.complete_direct_text_packaging_defect_closed && guFulltextChecks.unresolved_cumulative_body_imports.length === 0, "Gujarati full-text assembly must be verified");
check(guModelsDelivery.complete && guModelsDelivery.files.length === 16 && guModelsDelivery.files.every(file => file.matches), "Gujarati Models and Theories needs all16 public file matches");
check(guModelsChecks.failures.length === 0 && guModelsChecks.source.inventory_entries_verified === 1252 && guModelsChecks.source.frozen_english_sources === 722 && guModelsChecks.source.native_target_files === 170 && guModelsChecks.source.source_target_span_checks === 3738, "Gujarati current package needs complete inventory/source/target bindings");
check(guModelsChecks.source.complete_fulltext_reconstruction && guModelsChecks.source.unresolved_body_imports.length === 0, "Gujarati direct source must be the exact complete text, not the thin master");
check(guModelsChecks.epub.mathml_nodes === 9653 && guModelsChecks.epub.mathml_structures_match_html && guModelsChecks.epub.tex_annotations_exact === 9653 && guModelsChecks.epub.broken_internal_links.length === 0, "Gujarati EPUB math and links must match");
check(guBeyondDelivery.complete && guBeyondDelivery.files.length === 16 && guBeyondDelivery.files.every(file => file.matches), "Gujarati Beyond needs all16 public file matches");
check(guBeyondChecks.failures.length === 0 && guBeyondChecks.source.inventory_entries_verified === 1285 && guBeyondChecks.source.native_target_files === 178 && guBeyondChecks.source.frozen_english_sources === 722 && guBeyondChecks.source.source_target_span_checks === 3882, "Gujarati Beyond needs exact inventory and source-target bindings");
check(guBeyondChecks.source.complete_fulltext_reconstruction && guBeyondChecks.source.unresolved_body_imports.length === 0, "Current Gujarati direct cumulative source must match reconstructed text");
check(guBeyondChecks.epub.mathml_nodes === 10000 && guBeyondChecks.epub.mathml_structures_match_html && guBeyondChecks.epub.tex_annotations_exact === 10000 && guBeyondChecks.epub.broken_internal_links.length === 0, "Gujarati Beyond EPUB mathematics and internal links must match");
check(guBeyondSample.checks.length === 48 && guBeyondSample.checks.every(item => item.pass) && guBeyondSample.segments.length === 7 && guBeyondSample.terminology_decision.status === "provisional_contextual", "Gujarati bounded canon/source sample must retain uncertainty");
check(gu270Historical.build_master.role === "build-master-not-cumulative-full-text" && gu270Historical.version_doi === "10.5281/zenodo.22985707" && gu270Historical.readers[0].pages === 333, "Retain labelled build master, correct DOI and333-page historical reader");
check(gujaratiCurrent.metadata_language === 'gu-IN' && gujaratiCurrent.ui_labels.repository === 'પ્રોજેક્ટ' && gujaratiCurrent.search_aliases.includes('Gujarati'), 'Gujarati metadata must be localized and discoverable');
check(gu270Delivery.files.length === 16 && gu270Delivery.files.every(x => x.matches), 'Gujarati270 needs all sixteen anonymous public matches');
check(gu270Checks.status === 'PASS' && gu270Checks.inventory_entries === 1612 && gu270Checks.frozen_english_files === 722 && gu270Checks.native_target_files === 270 && gu270Checks.direct_fulltext_matches && gu270Checks.direct_fulltext_sha256 === gu270Historical.direct_latex.sha256, 'Gujarati270 needs exact package and cumulative-source evidence');
check(gu270Canon.segment_id === 'OLP-0273-B023' && gu270Canon.canon.length === 3 && gu270Canon.canon.every(x => x.passage_matches_original_html), 'Gujarati bounded canon replay must match the actual scholarly originals');
const jv = catalogue.editions.find(item => item.id === "openlogic-jv-latn-id");
check((jv.layout === "openlogic-locale-0c87d6b9" || jv.products?.some(item=>item.tag===jv.release_tag && item.reader_units===722)) && jv.source_units_translated === 722 && jv.standalone_reader_units === 722, "Javanese current reader must cover 722 source units in its verified manifest");
// An EPUB is a current download only when the selected release's verified manifest carries one (v0.4.1 has none:
// its v0.3.1 EPUB predates that release's text and stays a supplementary download of the earlier releases).
const jvProduct = jv.products?.find(item => item.tag === jv.release_tag);
const jvCurrentEpub = jvProduct?.assets.some(item => item.format === "EPUB");
// v0.5.0 (7 Dec 2026) is the Open Logic 26.12 locale release: PDF and repository ZIP; the cumulative LaTeX of v0.4.2 and the
// EPUB of v0.4.3 stay offered as supplementary groups.
const jvLocale2612 = jv.release_tag === "v0.5.0";
const jvLocale0c87 = jv.release_tag === "v2026-12-21";
const jvLocale0c87Tb7 = jv.layout === "openlogic-locale-0c87d6b9" && jv.release_tag !== "v2026-12-21";
check(jv.ordered_downloads.map(item => item.format).join(",") === (jvLocale0c87Tb7 ? "PDF,PDF,PDF,PDF,PDF,PDF,PDF,PDF" : jvLocale0c87 ? "PDF,PDF,ZIP" : jvLocale2612 ? "PDF,ZIP" : jvCurrentEpub ? "PDF,TEX,ZIP,EPUB" : "PDF,TEX,ZIP"), "Javanese current formats require the reader and its editable sources, and the EPUB when the selected release has one");
const jvPdf = jv.ordered_downloads[0];
const jvZip = jv.ordered_downloads.find(item => item.format === "ZIP");
check(jvPdf.pages > 0 && (jvLocale0c87Tb7 || jvZip.bytes > 0), "Javanese current PDF and source archive need concrete scope and file size");
const jv030Assets=jv.supplementary_downloads.flatMap(group=>group.downloads).filter(item=>item.url?.includes('/v0.3.0/'));
check(jv030Assets.some(item=>item.format==='PDF' && item.pages===967 && item.bytes===5846641 && item.sha256==='a73918e5a25fc11d749effce7ad31a6ecaffa696accf381a5963b4bcb9f0463d'), 'Historical Javanese v0.3.0 PDF must retain its original byte evidence');
check(jv030Assets.some(item=>item.format==='ZIP' && item.bytes===7091846 && item.sha256==='f499e715382677b64fcbd2449ef6f025a6f6e61fb4426b937c273b3f063c9338'), 'Historical Javanese v0.3.0 sources must remain available');
check(jv.evidence.previous_complete_release.evidence.package_manifest_entries_replayed === 1513 && jv.evidence.previous_complete_release.evidence.paired_unit_hashes_replayed === 1444, "Historical Javanese package replay retains its exact scope");
check(jv.evidence.paired_unit_hashes_replayed === 1444 && !jv.evidence.manager_full_semantic_rereview, "Current Javanese source pairing must not imply full semantic certification");
const jvEpub722InReaders = jv.readers.some(item => item.format === "EPUB" && item.source_units === 722);
const jvEpub722Earlier = jv.supplementary_downloads.flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722);
const jvEarlierTex722 = jv.supplementary_downloads.flatMap(group => group.downloads).some(item => item.format === "TEX" && item.source_units === 722);
check((jvCurrentEpub ? jvEpub722InReaders : !jvEpub722InReaders && jvEpub722Earlier) && (jvLocale2612 || jvLocale0c87 || jvLocale0c87Tb7 ? jvEarlierTex722 : jv.direct_cumulative_source?.source_units === 722), "The Javanese 722-unit EPUB (current, or an earlier release's as a supplementary download) and the direct cumulative LaTeX must be exposed");
check(jv.epub_coverage_note.includes("722") && jv.epub_coverage_note.includes("24") && !jv.status.includes("full-epub-pending"), "Full EPUB must remain distinct from historical partial downloads");
const jvHistorical = jv.supplementary_downloads.find(group => group.downloads.some(item => item.url.includes("/v0.2.0/")))?.downloads || [];
check(jvHistorical.map(item => item.format).join(",") === "PDF,TEX,ZIP,EPUB" && jvHistorical.every(item => item.url.includes("/v0.2.0/")), "Javanese historical downloads must stay available separately");
check(jvHistorical.find(item => item.format === "EPUB").source_units === 24, "The historical Javanese EPUB is a 24-unit edition");
check(jv.metadata_language === "jv-Latn-ID" && jv.ui_labels.details === "Ragam lan watesan" && jv.evidence.manager_public_readback === jv.release, "Javanese navigation must remain localized and reach the current edition");
const tamil722 = JSON.parse(await read("evidence/TAMIL_BEFORE_UNIFIED_20260929.json"));
const tamil722Audit = JSON.parse(await read("evidence/TAMIL722_MANAGER_AUDIT_20260928.json"));
check(tamil722.source_units_translated === 722 && tamil722.standalone_reader_units === 695 && tamil722.companion_units === 27 && tamil722.combined_reader_units === 722, "Tamil source722 must distinguish main695 and companion27");
check(tamil722Audit.scope.single_standalone_722_reader === false && tamil722Audit.scope.frozen_source_files_verified === 722 && tamil722Audit.scope.target_files_verified === 722 && tamil722Audit.scope.packaged_file_hashes_verified === 1559 && tamil722Audit.scope.direct_tex_exact_archive_matches === 2, "Tamil released source/package identity must be independently replayed");
check(tamil722Audit.files.length === 10 && tamil722.ordered_downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP,PDF,TEX", "Tamil requires ten public matches and paired editable sources");
for (const item of tamil722.ordered_downloads) check(tamil722Audit.files.filter(file => file.name === item.name && file.sha256 === item.sha256 && file.bytes === item.bytes && file.anonymous).length === 2, "Every Tamil download must match on both mirrors");
check(!tamil722.readers.some(item => item.format === "EPUB") && tamil722.epub_status === "in-progress-not-published", "Tamil unpublished EPUB must not be advertised as available");
check(tamil722.metadata_language === "ta-IN" && tamil722.ordered_downloads.every(item => /[\u0B80-\u0BFF]/.test(item.download_label)), "Tamil entry and download labels must be localized");
check(tamil722.limitations.some(item => item.includes("tamil-complete.pdf") && item.includes("tamil-source-companion.pdf")), "Tamil offline PDF filename workaround must remain visible until repaired");
// Historical v1.1.1 checks stay bound to the files they checked; the card is on v1.2.0 since 30 Nov 2026.
const taUnified = JSON.parse(await read("evidence/TAMIL_V111_CATALOGUE_SNAPSHOT_20261130.json"));
const taUnifiedAudit = JSON.parse(await read("evidence/TAMIL722_UNIFIED_AUDIT_20260929.json"));
check(["source_units_translated","standalone_reader_units","pdf_reader_units","epub_reader_units","zenodo_reader_units"].every(k=>taUnified[k]===722), "Tamil standalone PDF/EPUB722 scope");
check(taUnified.ordered_downloads.map(x=>x.format).join(",")==="PDF,TEX,ZIP,EPUB", "Tamil direct cumulative source ordering");
check(taUnifiedAudit.files.length===20 && taUnifiedAudit.files.every(x=>x.matches && x.anonymous), "Tamil needs20 exact anonymous matches");
for (const item of taUnified.ordered_downloads) check(taUnifiedAudit.files.filter(x=>x.name===item.name && x.sha256===item.sha256 && x.bytes===item.bytes).length===2, "Tamil current downloads must match both mirrors");
check(taUnifiedAudit.pdf.failures.length===0 && taUnifiedAudit.pdf.annotation_actions_compared===2823 && taUnifiedAudit.pdf.outline_entries_compared===718 && taUnifiedAudit.pdf.pages_compared===1227, "Tamil navigation and page identities need full replay");
check(taUnifiedAudit.source_archive.manifest_hashes_verified===1574 && taUnifiedAudit.source_archive.frozen_hashes_verified===722 && taUnifiedAudit.source_archive.target_hashes_verified===722 && taUnifiedAudit.cumulative_tex.exact_component_unit_blocks===722, "Tamil complete editable source identity");
check(taUnifiedAudit.source_replay.new_component_tex_rebuild.status==="not-run-slot-unavailable" && taUnifiedAudit.manager_whole_language_certification===false, "Tamil audit limits must remain honest");
check(taUnified.metadata_language==="ta-IN" && taUnified.ordered_downloads.every(x=>/[\u0B80-\u0BFF]/.test(x.download_label)) && taUnified.version_doi==="10.5281/zenodo.23025099", "Tamil local-language access and exact DOI");
const taLive = catalogue.editions.find(item => item.id === "openlogic-ta-taml-in");
if (["v1.2.0-complete-722", "v1.2.1-complete-722"].includes(taLive.release_tag)) {
  // 30 Nov 2026: the day's second release (the six older English errata) has the same files, pages and links.
  // 30 Nov 2026: v1.2.0 carries the English changes of 30 Nov in the complete PDF, its LaTeX and source ZIP and the
  // two-volume PDFs; the EPUBs were not rebuilt, so v1.1.1's stay offered as the earlier text.
  const ta120 = JSON.parse(await read(taLive.evidence.current_format_readback));
  check(ta120.files.length === 7 && ta120.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Tamil v1.2.0 needs seven anonymous release-file matches");
  check(taLive.ordered_downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP", "Tamil v1.2.0: PDF, direct cumulative LaTeX, source ZIP");
  check(taLive.ordered_downloads.every(item => ta120.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Tamil v1.2.0 downloads must match the readback");
  check(taLive.readers[0].pages === 1246 && ["source_units_translated","standalone_reader_units","pdf_reader_units"].every(key => taLive[key] === 722), "Tamil v1.2.0: 722 units in the complete PDF");
  check(taLive.supplementary_downloads[1].downloads.filter(item => item.format !== "EPUB").every(item => ta120.files.some(file => file.url === item.url && file.sha256 === item.sha256)), "Tamil v1.2.0 two-volume PDFs and LaTeX must match the readback");
  check(taLive.supplementary_downloads.flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722 && item.url.includes("/v1.1.1-complete-722/")), "Tamil v1.2.0 keeps v1.1.1's 722-unit EPUB offered");
  check(taLive.public_source_checkpoint.commit === ta120.tag_commit && taLive.metadata_language === "ta-IN" && taLive.ordered_downloads.every(item => /[஀-௿]/.test(item.download_label)), "Tamil v1.2.0: source checkpoint at the tag commit, Tamil labels");
}
if (taLive.release_tag === "v1.2.2-complete-722") {
  // 1 Dec 2026: v1.2.2 adds the three EPUBs with the text of v1.2.1 and title pages that name the update of 30 Nov.
  const ta122 = JSON.parse(await read(taLive.evidence.current_format_readback));
  const inTa = item => ta122.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes);
  check(ta122.files.length === 11 && ta122.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Tamil v1.2.2 needs eleven anonymous release-file matches");
  check(taLive.ordered_downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP,EPUB" && taLive.ordered_downloads.every(inTa), "Tamil v1.2.2 downloads must match the readback");
  check(taLive.readers[0].pages === 1246 && ["source_units_translated","standalone_reader_units","pdf_reader_units","epub_reader_units"].every(key => taLive[key] === 722), "Tamil v1.2.2: 722 units in the PDF and the EPUB");
  check(taLive.supplementary_downloads[1].downloads.every(inTa), "Tamil v1.2.2 two-volume PDFs, LaTeX and EPUBs must match the readback");
  check(taLive.public_source_checkpoint.commit === ta122.tag_commit && taLive.metadata_language === "ta-IN" && taLive.ordered_downloads.every(item => /[\u0B80-\u0BFF]/.test(item.download_label)), "Tamil v1.2.2: source checkpoint at the tag commit, Tamil labels");
}
if (taLive.release_tag === "v2.0.0-olp-a699128f") {
  // 10 Dec 2026: v2.0.0-olp-a699128f moves Tamil to the Open Logic a699128f common locale layout (1,121-page PDF and repository ZIP); v1.2.2's 722-unit EPUB stays offered in supplementary_downloads.
  const ta200 = JSON.parse(await read(taLive.evidence.current_format_readback));
  const inTa200 = item => ta200.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.anonymous && file.matches);
  check(ta200.files.length === 2 && ta200.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Tamil v2.0.0-olp-a699128f needs two anonymous release-file matches");
  check(taLive.ordered_downloads.map(item => item.format).join(",") === "PDF,ZIP" && taLive.ordered_downloads.every(inTa200), "Tamil v2.0.0-olp-a699128f: PDF and repository ZIP must match the readback");
  check(taLive.readers[0].pages === 1121 && ["source_units_translated","standalone_reader_units","pdf_reader_units"].every(key => taLive[key] === 722), "Tamil v2.0.0-olp-a699128f: 722 units and 1,121 pages");
  check(taLive.supplementary_downloads.flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722 && item.url.includes("/v1.2.2-complete-722/")), "Tamil v2.0.0-olp-a699128f keeps v1.2.2's 722-unit EPUB offered");
  check(taLive.public_source_checkpoint.commit === ta200.tag_commit && taLive.metadata_language === "ta-IN" && taLive.ordered_downloads.every(item => /[\u0B80-\u0BFF]/.test(item.download_label)), "Tamil v2.0.0-olp-a699128f: source checkpoint at the tag commit, Tamil labels");
}
if (["v2.0.1-olp-a699128f", "v2.0.2-olp-a699128f"].includes(taLive.release_tag)) {
  // 10 Dec 2026: v2.0.1-olp-a699128f reverts 215 edits from proposals not accepted upstream, returning Tamil to accepted English a699128f (1,118-page PDF and repository ZIP); v1.2.2's 722-unit EPUB stays offered in supplementary_downloads.
  const ta201 = JSON.parse(await read(taLive.evidence.current_format_readback));
  const inTa201 = item => ta201.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.anonymous && file.matches);
  check(ta201.files.length === 2 && ta201.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Tamil v2.0.1-olp-a699128f needs two anonymous release-file matches");
  check(taLive.ordered_downloads.map(item => item.format).join(",") === "PDF,ZIP" && taLive.ordered_downloads.every(inTa201), "Tamil v2.0.1-olp-a699128f: PDF and repository ZIP must match the readback");
  check(taLive.readers[0].pages === 1118 && ["source_units_translated","standalone_reader_units","pdf_reader_units"].every(key => taLive[key] === 722), "Tamil v2.0.1-olp-a699128f: 722 units and 1,118 pages");
  check(taLive.supplementary_downloads.flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722 && item.url.includes("/v1.2.2-complete-722/")), "Tamil v2.0.1-olp-a699128f keeps v1.2.2's 722-unit EPUB offered");
  check(taLive.public_source_checkpoint.commit === ta201.tag_commit && taLive.metadata_language === "ta-IN" && taLive.ordered_downloads.every(item => /[\u0B80-\u0BFF]/.test(item.download_label)), "Tamil v2.0.1-olp-a699128f: source checkpoint at the tag commit, Tamil labels");
}
const newDelivery = JSON.parse(await read("evidence/PASHTO_BENGALI_PUBLIC_DELIVERY_20260919.json"));
const sourceProgress = JSON.parse(await read("evidence/SOURCE_PROGRESS_TE270_MR163_20260919.json"));
check(sourceProgress.source_readbacks.length === 26 && sourceProgress.source_readbacks.every(file => file.match), "Telugu/Marathi source readbacks must all match");
const marathiBeforeComplete = JSON.parse(await read("evidence/MARATHI_BEFORE_COMPLETE_20260929.json"));
check(marathiBeforeComplete.source_units_translated === 270 && marathiBeforeComplete.standalone_reader_units === 194, "Preserve historical Marathi source270/reader194 evidence");
const bengaliRepair = JSON.parse(await read("evidence/BENGALI_SOURCE_REPAIR_20260919.json"));
const marathi194 = marathiBeforeComplete; // Historical edition, not current reader.
const marathi194Evidence = JSON.parse(await read(marathi194.evidence.public_readback));
check(marathi194Evidence.files.length === 8 && marathi194Evidence.files.every(item => item.github_matches && item.zenodo_matches), "Marathi194 needs eight byte-matched assets on both public mirrors");
check(marathi194Evidence.source_archive.manifest_entries_replayed === 2177 && marathi194Evidence.source_archive.translated_target_files_replayed === 194 && marathi194Evidence.source_archive.frozen_source_files_replayed === 722 && marathi194Evidence.source_archive.identity_failures.length === 0, "Marathi194 needs source-package identity replay");
check(marathi194.ordered_downloads.slice(0,4).map(item => item.format).join(",") === "PDF,TEX,ZIP,EPUB" && marathi194.readers[0].pages === 264, "Marathi194 reader identity and editable-source download order");
check(marathi194.ordered_downloads.every(item => /[\u0900-\u097f]/.test(item.download_label || '')), "Every Marathi download label, including HTML-ZIP, must be localized");
for (const item of marathi194.ordered_downloads) check(marathi194Evidence.files.some(file => file.url === item.url && file.bytes === item.bytes && file.sha256 === item.sha256), "Marathi194 download must match readback");
check(marathi194Evidence.full_semantic_reaudit === false && marathi194Evidence.packaging_observations.length === 2, "Marathi194 bounded evidence must retain its limitations");
const marathi722 = JSON.parse(await read("evidence/MARATHI_V11_CATALOGUE_SNAPSHOT_20261113.json")); // Historical v1.1 checks remain bound to their actual files.
const marathi722Audit = JSON.parse(await read(marathi722.evidence.public_readback));
check(["source_units_translated","standalone_reader_units","pdf_reader_units","html_reader_units","zenodo_reader_units"].every(k=>marathi722[k]===722), "Marathi complete PDF/HTML/source scope");
check(marathi722Audit.files.length===110 && marathi722Audit.files.every(f=>f.match && f.anonymous), "Marathi v1.1 needs16 GitHub and94 Zenodo exact anonymous matches");
check(marathi722Audit.github_reused_78.length===78 && marathi722Audit.github_reused_78.every(f=>f.prior_match && !f.fresh_github_download), "Preserve78 prior GitHub identities without claiming fresh downloads");
check(marathi722Audit.source_routing.disjoint && marathi722Audit.source_routing.exact_source_manifest_union && marathi722Audit.source_routing.units===722, "Marathi reader routing must partition frozen source");
check(marathi722Audit.structural_audit.source_units===722 && marathi722Audit.structural_audit.aligned_segments===6644 && marathi722Audit.structural_audit.failed_checks.length===0, "Marathi source and segment identity");
check(marathi722.ordered_downloads.map(f=>f.format).join(",")==="PDF,TEX,ZIP,EPUB" && marathi722.readers[0].pages===921, "Marathi PDF/direct-TeX/source-ZIP/EPUB order");
for (const f of [...marathi722.ordered_downloads,...marathi722.supplementary_downloads[0].downloads]) {
  check(marathi722Audit.files.filter(r=>r.name===f.name && r.bytes===f.bytes && r.sha256===f.sha256).length===2, "Marathi download must match both mirrors");
  check(/[\u0900-\u097f]/.test(f.download_label), "Marathi localized labels");
}
check(marathi722.readers.find(f=>f.format==="EPUB")?.source_units===722 && marathi722.epub_reader_units===722 && marathi722Audit.epub.complete_available && marathi722Audit.epub.reading_documents===98, "Marathi complete EPUB722 must be the current reader");
check(marathi722.supplementary_downloads[1].downloads[0].source_units===194, "Historical EPUB194 access retained");
const marathiCurrent = catalogue.editions.find(item => item.id === "openlogic-mr-deva-in");
const marathiCurrentBytes = JSON.parse(await read(marathiCurrent.evidence.current_format_readback));
const marathiV14 = JSON.parse(await read("evidence/MARATHI_V14_PUBLIC_READBACK_20261113.json"));
const matchesMarathiAsset = (assets, file) => assets.some(asset =>
  asset.name === file.name && asset.url === file.url && asset.bytes === file.bytes && asset.sha256 === file.sha256);
const completeMarathiAssetNames = [
  "01-openlogic-mr-complete.pdf", "02-openlogic-mr-complete.tex", "03-openlogic-mr-complete-editable-sources.zip",
  "04-openlogic-mr-complete-html.zip", "06-openlogic-mr-complete.epub", "RELEASE_MANIFEST.json",
  "SHA256SUMS.txt", "SOURCE_PACKAGE_README.md"
];
const namesMatch = (assets, names) => assets.map(asset => asset.name).sort().join(",") === [...names].sort().join(",");
const marathiUpstream = "1e960beff9ed7835bf3e3f1335e21af3439cd107";
check(marathiV14.release === `${marathiCurrent.repository}/releases/tag/complete-v1.4`
  && namesMatch(marathiV14.assets, completeMarathiAssetNames)
  && marathiV14.scope.source_units === 722 && marathiV14.scope.pdf_pages === 957
  && marathiV14.scope.epub_content_documents === 98 && marathiV14.scope.epub_mathml_expressions === 40124,
  "Historical Marathi v1.4 scope stays bound to its own receipt");
check(marathiV14.bounded_format_comparison.term_reference === "16.5.1"
  && marathiV14.bounded_format_comparison.html_and_epub_proof_text_equal,
  "Preserve the historical Marathi v1.4 corrected numbering specimen");
const marathiV15 = JSON.parse(await read("evidence/MARATHI_T15_COMPLETE_PUBLIC_READBACK_20261114.json"));
check(marathiV15.mode === "public" && marathiV15.tag === "complete-v1.5"
  && marathiV15.upstream_revision === marathiUpstream && namesMatch(marathiV15.assets, completeMarathiAssetNames)
  && marathiV15.scope.pdf_pages === 953 && marathiV15.scope.source_units === 722
  && marathiV15.scope.epub_content_documents === 98 && marathiV15.scope.epub_mathml_expressions === 40085,
  "Historical Marathi v1.5 scope and downloads stay bound to the T15 receipt");
if (marathiCurrent?.release_tag === "complete-v2.0.0-olp-a699128f") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  const preview = process.argv.includes("--local-preview-mr");
  const hashMr = value => createHash("sha256").update(value).digest("hex");
  check(r.schema === "openlogic.locale-release-readback.v1" && r.edition === m.id && r.language_tag === m.language_tag
    && m.repository === "https://github.com/KokunoYumeto/OpenLogic-mr-Deva-IN" && r.repository === m.repository && m.release === m.repository + "/releases/tag/" + r.tag
    && m.layout === "openlogic-locale-26.12" && r.layout === m.layout && r.tag === m.release_tag && r.upstream_english_commit === "a699128f"
    && /^[a-f0-9]{40}$/.test(r.tag_commit) && r.tag_commit === m.public_source_checkpoint_commit
    && m.public_source_checkpoint.commit === r.tag_commit && m.source_progress.commit === r.tag_commit,
    "Marathi locale, release, English and source pins");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && r.book.units_included === 722
    && m.readers.length === 1 && m.readers[0].pages === r.book.pdf_pages && d[0].pages === r.book.pdf_pages
    && Number.isInteger(r.book.pdf_pages) && r.book.pdf_pages > 0 && m.current_local_configured_reader.pages === r.book.pdf_pages
    && !m.evidence.complete_linguistic_certification, "Marathi complete scope and bounded review");
  check(d.map(x=>x.format).join(",") === "PDF,ZIP" && namesMatch(d, ["01-open-logic-mr-complete-a699128f.pdf","02-open-logic-mr-source-a699128f.zip"])
    && matchesMarathiAsset(d,m.readers[0]) && matchesMarathiAsset(d,m.source_archive)
    && namesMatch(r.files, ["01-open-logic-mr-complete-a699128f.pdf","02-open-logic-mr-source-a699128f.zip","SHA256SUMS.txt","release.json"]) && r.files.some(x=>x.name === "02-open-logic-mr-source-a699128f.zip" && x.zip_crc_ok === true)
    && d.every(x=>x.source_units === 722 && /[\u0900-\u097f]/.test(x.download_label) && matchesMarathiAsset(r.files,x)),
    "Marathi localized PDF and editable source downloads, checksum list and archive integrity");
  for (const facts of [m.release_facts,m.available_release]) {
    check(facts.tag === r.tag && facts.url === m.release && namesMatch(facts.assets,r.files.map(x=>x.name))
      && facts.assets.every(x=>matchesMarathiAsset(r.files,x) && x.url === m.repository + "/releases/download/" + r.tag + "/" + x.name
        && Number.isSafeInteger(x.bytes) && x.bytes > 0 && /^[a-f0-9]{64}$/.test(x.sha256)), "Marathi file identities");
  }
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
  check(hashMr(m.ai_disclosure) === "41fed5507428715db27a55671f709e95d9d3a9f18b1e209622588ee107057269" && hashMr(m.public_metadata.attribution) === "125681abf117d36ba30005d5a2478d4f753ca3b2a5b466959894e70bf883c087"
    && m.profiles.includes(m.public_metadata.attribution), "Marathi role and setting attribution must match this edition");
  if (preview) {
    check(r.preview_not_a_readback === true && r.mode === "local-stage" && r.files.every(x=>!("anonymous" in x) && !("matches" in x))
      && m.current_local_configured_reader.public_release_sync_verified === false, "Marathi staging must make no public-readback claim");
  } else if (marathiCurrent?.layout === "openlogic-locale-0c87d6b9" && marathiCurrent?.release_tag !== "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.["openlogic-mr-deva-in"]?.tag === m.release_tag && m.layout === "openlogic-locale-0c87d6b9", "Marathi 0c87d6b9 seven-book locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.length === 8 && d.every(x => x.format === "PDF") && d[0].pages > 0, "Marathi 0c87d6b9 complete PDF + seven screen textbooks");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "openlogic-mr-deva-in" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi 0c87d6b9 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else if (marathiCurrent?.release_tag === "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.mr?.tag === "v2026-12-21" && m.layout === "openlogic-locale-0c87d6b9", "Marathi v2026-12-21 0c87d6b9 locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.map(x=>x.format).join(",") === "PDF,PDF,PDF,ZIP" && d[0].pages === 799 && d[1].pages === 410 && d[2].pages === 513, "Marathi v2026-12-21 complete PDF (799p), SLC (410p), IL (513p) and source ZIP");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "mr" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi v2026-12-21 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else {
    check(!r.preview_not_a_readback && r.mode === "public" && Number.isFinite(Date.parse(r.checked_utc))
      && r.files.every(x=>x.anonymous === true && x.matches === true)
      && m.current_local_configured_reader.public_release_sync_verified === true, "Marathi publication requires verified anonymous public downloads and source sync");
  }
} else if (marathiCurrent?.layout === "openlogic-locale-0c87d6b9" && marathiCurrent?.release_tag !== "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.["openlogic-mr-deva-in"]?.tag === m.release_tag && m.layout === "openlogic-locale-0c87d6b9", "Marathi 0c87d6b9 seven-book locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.length === 8 && d.every(x => x.format === "PDF") && d[0].pages > 0, "Marathi 0c87d6b9 complete PDF + seven screen textbooks");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "openlogic-mr-deva-in" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi 0c87d6b9 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else if (marathiCurrent?.release_tag === "v2026-12-21") {
  const m = marathiCurrent, r = marathiCurrentBytes, d = m.ordered_downloads;
  check(r.mode === "public" && r.editions?.mr?.tag === "v2026-12-21" && m.layout === "openlogic-locale-0c87d6b9", "Marathi v2026-12-21 0c87d6b9 locale release identity");
  check(m.source_units_translated === 722 && m.standalone_reader_units === 722 && d.map(x=>x.format).join(",") === "PDF,PDF,PDF,ZIP" && d[0].pages === 799 && d[1].pages === 410 && d[2].pages === 513, "Marathi v2026-12-21 complete PDF (799p), SLC (410p), IL (513p) and source ZIP");
  check(d.every(x => /[\u0900-\u097f]/.test(x.download_label) && r.files.some(f => f.edition === "mr" && f.name === x.name && f.url === x.url && f.bytes === x.bytes && f.sha256 === x.sha256 && f.anonymous && f.matches)), "Marathi v2026-12-21 downloads need localized labels and anonymous readback");
  const oldFiles = m.supplementary_downloads.find(g=>g.title.includes("complete-2026-11-17"))?.downloads || [];
  check(["PDF","TEX","ZIP","EPUB","HTML-ZIP"].every(fmt=>oldFiles.some(x=>x.format === fmt && matchesMarathiAsset(m.previous_release_facts.assets,x)))
    && m.supplementary_downloads.some(g=>g.downloads.some(x=>x.source_units === 194)), "Preserve previous complete and partial Marathi formats");
} else {
const marathiCollection = marathiCurrent.products.find(product => product.product_group === "olp-complete");
check(marathiCurrentBytes.mode === "public" && marathiCollection?.tag === marathiCurrentBytes.tag
  && marathiCollection.commit === marathiCurrentBytes.commit && marathiCollection.pins.olp.commit === marathiCurrentBytes.upstream_revision
  && marathiCurrent.release_tag === marathiCurrentBytes.tag && marathiCurrent.release === marathiCurrentBytes.release
  && marathiCollection.release_url === marathiCurrentBytes.release && /^[0-9a-f]{40}$/.test(marathiCurrentBytes.commit),
  "Current Marathi collection must match its own public source pin, tag and receipt");
check(marathiCurrent.ordered_downloads.map(file => file.format).join(",") === "PDF,TEX,ZIP,EPUB"
  && marathiCurrent.readers[0].pages === marathiCurrentBytes.scope.pdf_pages && marathiCurrentBytes.scope.pdf_pages > 0,
  "Current Marathi reader and editable-source order");
check(marathiCurrent.standalone_reader_units === 722 && marathiCurrent.epub_reader_units === 722
  && marathiCollection.source_units === 722 && marathiCollection.reader_units === 722
  && marathiCurrentBytes.scope.source_units === 722 && marathiCurrentBytes.scope.chapters === 79 && marathiCurrentBytes.scope.sections === 613
  && marathiCurrentBytes.scope.epub_content_documents >= marathiCurrentBytes.scope.chapters && marathiCurrentBytes.scope.epub_mathml_expressions > 0,
  "Current Marathi cumulative reader scope");
check(marathiCurrent.release_facts.tag === marathiCurrentBytes.tag
  && !/^slc(?:-|$)/i.test(marathiCurrent.available_release.tag)
  && namesMatch(marathiCurrentBytes.assets, [...marathiCollection.assets.map(file=>file.name), "release.json"])
  && namesMatch(marathiCurrent.release_facts.assets, marathiCurrentBytes.assets.map(file=>file.name))
  && marathiCurrent.release_facts.assets.every(file => matchesMarathiAsset(marathiCurrentBytes.assets, file)),
  "Every current Marathi release file, including chapter sources, must match anonymous readback");
check(marathiCurrentBytes.assets.some(asset => asset.name === "release.json"
  && asset.url === marathiCurrent.evidence.release_manifest && asset.sha256 === marathiCurrent.evidence.release_manifest_sha256
  && asset.sha256 === marathiCollection.manifest.sha256),
  "Current Marathi release manifest must match its public readback");
const marathiHtmlDownloads = marathiCurrent.supplementary_downloads[0].downloads.filter(file => file.format === "HTML-ZIP");
check(marathiHtmlDownloads.length === 1, "Current Marathi offline HTML ZIP must remain available");
const marathiPrimaryAndHtml = [...marathiCurrent.ordered_downloads, ...marathiHtmlDownloads];
for (const f of marathiPrimaryAndHtml) {
  check(matchesMarathiAsset(marathiCurrentBytes.assets, f), "Current Marathi file differs from anonymous readback");
  check(/[\u0900-\u097f]/.test(f.download_label), "Current Marathi download labels remain localized");
}
check(marathiCurrent.supplementary_downloads[1].downloads[0].source_units===194 && !marathiCurrent.evidence.complete_linguistic_certification, "Historical access and linguistic limitations remain explicit");
}
check(marathi722Audit.canon.empty_direct_passage_rows===5 && marathi722Audit.canon.retrospective_contexts===101 && !marathi722.evidence.complete_linguistic_certification && !marathi722Audit.pdf.whole_pdf_visual_certification, "Marathi scoped retrospective evidence and audit limits");
check(marathi722.version_doi==="10.5281/zenodo.23044506" && marathi722.current_local_configured_reader.public_release_sync_verified, "Marathi current record and sync");
const marathiGuide = await read(marathi722.evidence.manager_public_readback);
check(marathiGuide.includes('lang="mr"') && marathiGuide.includes("१०१") && marathiGuide.includes("१९४") && marathiGuide.includes("GPT-6 Astra") && marathiGuide.includes("06-openlogic-mr-complete.epub"), "Marathi native current EPUB guide with preserved history and limitations");
const teBeforeComplete = JSON.parse(await read("evidence/TE_BEFORE_COMPLETE_20260928.json"));
const telugu276 = teBeforeComplete; // Historical276-unit scope, not the current release.
const telugu276Evidence = JSON.parse(await read(telugu276.evidence.public_readback));
const teluguPrevious = JSON.parse(await read(telugu276.evidence.previous_276_intake));
check(telugu276.source_units_translated === 410 && telugu276.standalone_reader_units === 276, "Telugu public source410 must remain distinct from reader276");
check(telugu276.readers.find(item => item.format === "EPUB")?.source_units === 276 && telugu276.source_progress.html_reader_units === 23, "Telugu EPUB276 must not inflate HTML23");
check(telugu276Evidence.epub.units === 276 && telugu276Evidence.integrity_failures.length === 0 && telugu276Evidence.files.length === 15 && telugu276Evidence.all_public_assets_match, "Telugu repaired assets require actual package and byte evidence");
check(teluguPrevious.new_source_batch.missing_passage_mapping.length === 3 && telugu276.source_progress.canon_mapping_gaps === 3, "Keep frozen Telugu canon-mapping gaps explicit");
check(telugu276Evidence.source_companion.hashes_verified === 54 && telugu276Evidence.source_companion.unique_units === 276, "Telugu direct TeX and PDF dependencies must be checked");
const teluguRepair = JSON.parse(await read(telugu276.evidence.bounded_repair_readback));
check(telugu276Evidence.bibliography_defects.length === 4, "Preserve the historical bibliography-defect evidence");
check(teluguRepair.all_public_assets_match && teluguRepair.files.length === 16 && teluguRepair.source_entries === 1386, "Telugu repair needs actual public-byte and source-package evidence");
check(telugu276.source_packaging_status === "pdf-epub-direct-LaTeX-and-complete-source-companion-verified" && teluguRepair.new_linguistic_certification === false, "Bounded source repair must not imply new linguistic certification");
check(telugu276.ordered_downloads.slice(0,4).map(x=>x.format).join(",") === "PDF,TEX,ZIP,EPUB", "Telugu download order");
for (const file of telugu276.ordered_downloads) check(teluguRepair.files.some(item => item.url === file.url && item.bytes === file.bytes && item.sha256 === file.sha256 && item.matches), "Telugu download must match current anonymous readback");
const psSource = JSON.parse(await read("evidence/PASHTO_SOURCE247_MANAGER_READBACK_20260920.json"));
const psEdition = JSON.parse(await read("evidence/PASHTO_BEFORE_COMPLETE_CATALOGUE_20261113.json")); // Historical checks retain their exact source edition.
check(psSource.source_files_verified === 722 && psSource.target_files_verified === 247 && psSource.failures === 0 && psSource.new_batch_exact_block_checks === 376, "Pashto source checkpoint requires frozen-source, target and actual new-batch block checks");
check(psEdition.previous_v051_release_snapshot.source_progress.archive_sha256 === psSource.archive.sha256 && psEdition.previous_v051_release_snapshot.source_progress.commit === psSource.commit && psSource.reader_units === 82 && psSource.reader_files_changed === false, "Retain the historical Pashto source247/reader82 distinction");
const psV070 = JSON.parse(await read("evidence/PASHTO_V070_MANAGER_AUDIT_20260927.json"));
const psV071 = JSON.parse(await read("evidence/PASHTO_V071_MANAGER_AUDIT_20260928.json"));
const psCurrent = JSON.parse(await read("evidence/PASHTO_V060_MANAGER_AUDIT_20260920.json"));
check(psCurrent.files.length === 6 && psCurrent.files.every(item => item.matches) && psCurrent.github_assets_independently_matched === 6, "Pashto v0.6.0 needs six matched GitHub assets");
check(psCurrent.static_package.frozen_sources_checked === 722 && psCurrent.static_package.translated_units === 255 && psCurrent.static_package.aligned_blocks === 4010 && psCurrent.static_package.canon_bound_language_segments === 2549 && psCurrent.static_package.failures.length === 0, "Pashto255 exact source/alignment/canon-reference package check required");
check(psEdition.previous_v060_release_snapshot.source_progress.commit === psCurrent.commit && psEdition.previous_v060_release_snapshot.source_archive.sha256 === psEdition.previous_v060_release_snapshot.source_progress.archive_sha256 && psEdition.previous_v060_release_snapshot.readers[0].pages === 326, "Pashto255 release identity and page count must agree");
check(psCurrent.bounded_language_sample.segment_id === "OLP-0254-B005" && psCurrent.bounded_language_sample.canon_pages_actually_inspected.length === 2 && psCurrent.visual_sample.whole_pdf_visual_certification === false, "Keep the Pashto sample audit bounded");
check(psCurrent.zenodo.manager_anonymous_byte_check.includes("not independently verified") && psEdition.evidence.manager_full_semantic_rereview === false, "Do not promote owner or bounded evidence to independent full certification");
const bnFullReader = JSON.parse(await read("evidence/BN722_HTML_READER_PUBLIC_20260928.json"));
const bnFullEpub = JSON.parse(await read("evidence/BN722_V051_READER_PUBLIC_20260928.json"));
const bnBeforeComplete = JSON.parse(await read("evidence/BN722_BEFORE_COMPLETE_20260928.json"));
const bnComplete = catalogue.editions.find(item => item.id === "openlogic-bn-beng-in");
const bnCompleteEvidence = JSON.parse(await read("evidence/BN722_COMPLETE_MANAGER_20260928.json"));
const bnProduct=bnComplete.products?.find(item=>item.tag===bnComplete.release_tag);
check((bnComplete.layout === "openlogic-locale-0c87d6b9" || bnProduct?.source_units === 722) && bnComplete.previous_complete_release_snapshot.release_tag === "v1.0.0-complete-edition", "Bengali current manifest and historical release identity");
check(bnComplete.source_units_translated === 722 && bnComplete.standalone_reader_units === 722 && bnComplete.pdf_reader_units === 722 && bnComplete.html_reader_units === 722 && bnComplete.epub_reader_units === 722, "Bengali current complete format scopes");
// Since 9 Dec 2026 the card is on the Open Logic a699128f locale release (PDF and repository ZIP, 826 pages); the 26.12 locale
// release and the combined LaTeX, HTML and EPUB of the earlier releases stay offered as supplementary groups.
const bnLocaleA699128f = bnComplete.release_tag === "complete-a699128f-2026-12-11";
const bnLocale0c87 = bnComplete.release_tag === "v2026-12-21";
const bnLocale0c87Tb7 = bnComplete.layout === "openlogic-locale-0c87d6b9" && bnComplete.release_tag !== "v2026-12-21";
const bnEarlier = (bnComplete.supplementary_downloads || []).flatMap(group => group.downloads);
check(bnComplete.full_pdf_published && bnComplete.pertinent_pdf_exists && (bnLocale0c87Tb7 ? bnComplete.ordered_downloads.length === 8 && bnComplete.ordered_downloads.every(x=>x.format === "PDF") && bnComplete.readers[0]?.pages > 0 && ["TEX", "HTML", "EPUB"].every(f => bnEarlier.some(item => item.format === f)) : bnLocale0c87 ? bnComplete.ordered_downloads.map(x=>x.format).join(",") === "PDF,PDF,ZIP" && bnComplete.readers[0]?.pages === 785 && ["TEX", "HTML", "EPUB"].every(f => bnEarlier.some(item => item.format === f)) : bnLocaleA699128f ? bnComplete.ordered_downloads.map(x=>x.format).join(",") === "PDF,ZIP" && bnComplete.readers[0]?.pages === 826 && ["TEX", "HTML", "EPUB"].every(f => bnEarlier.some(item => item.format === f)) && bnEarlier.some(item => item.name === "openlogic-bn-Beng-IN-complete-26.12.pdf") : bnComplete.ordered_downloads.slice(0,3).map(x=>x.format).join(",") === "PDF,TEX,ZIP"), "Bengali PDF/direct-LaTeX/source-ZIP order");
check(bnCompleteEvidence.files.length === 14 && bnCompleteEvidence.files.every(x=>x.matches) && bnCompleteEvidence.public_inventory_unchanged, "Bengali historical complete edition retains its fourteen anonymous byte matches");
for (const asset of bnComplete.previous_complete_release_snapshot.ordered_downloads) check(bnCompleteEvidence.files.some(x=>x.host === "github" && x.url === asset.url && x.bytes === asset.bytes && x.sha256 === asset.sha256 && x.matches), "Bengali historical download must retain its exact original byte evidence");
check(bnCompleteEvidence.source_package.frozen_exact_local_matches === 722 && bnCompleteEvidence.source_package.target_exact_local_matches === 722 && bnCompleteEvidence.source_package.failures.length === 0 && bnCompleteEvidence.source_recheck.source_members === 1528, "Bengali final source package scope");
check(bnCompleteEvidence.source_recheck.unit_ids === 722 && bnCompleteEvidence.source_recheck.direct_tex_matches_archive && bnCompleteEvidence.source_recheck.epub_unique_unit_anchors === 722 && bnCompleteEvidence.source_recheck.crc_failure === null, "Bengali exact cumulative source and EPUB unit containers");
check(bnCompleteEvidence.source_recheck.metadata.revision === 6 && bnCompleteEvidence.source_recheck.metadata.description_sha256 === "db69b4ec91f5988a215f6046961ba283363657f775fc077ba3c8c6c6270488d5" && bnCompleteEvidence.full_linguistic_certification === false, "Bengali localized metadata identity and review limits");
const ps500Evidence = JSON.parse(await read("evidence/PASHTO500_MANAGER_AUDIT_20260928.json"));
const ps515Evidence = JSON.parse(await read("evidence/PASHTO515_MANAGER_AUDIT_20260929.json"));
const ps520Evidence = JSON.parse(await read("evidence/PASHTO520_MANAGER_AUDIT_20260929.json"));
const ps546Evidence = JSON.parse(await read("evidence/PASHTO546_MANAGER_AUDIT_20260929.json"));
const ps586Evidence = JSON.parse(await read("evidence/PASHTO586_MANAGER_AUDIT_20260929.json"));
const ps595Evidence = JSON.parse(await read("evidence/PASHTO595_MANAGER_AUDIT_20260930.json"));
const ps606Evidence = JSON.parse(await read("evidence/PASHTO606_MANAGER_AUDIT_20260930.json"));
const ps608Evidence = JSON.parse(await read("evidence/PASHTO608_REAUDIT_INTAKE_20260930.json"));
const ps612Evidence = JSON.parse(await read("evidence/PASHTO612_PUBLIC_INTAKE_20260930.json"));
const ps622Evidence = JSON.parse(await read("evidence/PASHTO622_PUBLIC_INTAKE_20260930.json"));
const ps632Evidence = JSON.parse(await read("evidence/PASHTO632_PUBLIC_INTAKE_20260930.json"));
const ps635Evidence = JSON.parse(await read("evidence/PASHTO635_PUBLIC_INTAKE_20260930.json"));
const ps638Evidence = JSON.parse(await read("evidence/PASHTO638_PUBLIC_INTAKE_20260930.json"));
const ps642Evidence = JSON.parse(await read("evidence/PASHTO642_PUBLIC_INTAKE_20260930.json"));
const ps644Evidence = JSON.parse(await read("evidence/PASHTO644_PUBLIC_INTAKE_20260930.json"));
const ps648Evidence = JSON.parse(await read("evidence/PASHTO648_PUBLIC_INTAKE_20260930.json"));
const ps652Evidence = JSON.parse(await read("evidence/PASHTO652_PUBLIC_INTAKE_20260930.json"));
const ps654Evidence = JSON.parse(await read("evidence/PASHTO654_PUBLIC_INTAKE_20260930.json"));
const ps659Evidence = JSON.parse(await read("evidence/PASHTO659_PUBLIC_INTAKE_20260930.json"));
const ps664Evidence = JSON.parse(await read("evidence/PASHTO664_PUBLIC_INTAKE_20261001.json"));
const ps668Evidence = JSON.parse(await read("evidence/PASHTO668_PUBLIC_INTAKE_20261001.json"));
const ps674Evidence = JSON.parse(await read("evidence/PASHTO674_PUBLIC_INTAKE_20261001.json"));
const ps678Evidence = JSON.parse(await read("evidence/PASHTO678_PUBLIC_INTAKE_20261001.json"));
const ps686Evidence = JSON.parse(await read("evidence/PASHTO686_PUBLIC_INTAKE_20261001.json"));
check(ps686Evidence.changed_files.length===40 && ps686Evidence.changed_files.every(f=>f.matches) && ps686Evidence.targets_verified===686 && ps686Evidence.frozen_sources_verified===722 && ps686Evidence.delta_from_hub678.new_language_bearing_blocks===71 && ps686Evidence.new_blocks_by_classification["unchanged-structural"]===41 && ps686Evidence.revised_blocks_by_classification["translated-content"]===39 && !ps686Evidence.full_language_certification, "Pashto current source bytes, meaningful delta and limits");
check(ps678Evidence.changed_files.length===42 && ps678Evidence.changed_files.every(f=>f.matches) && ps678Evidence.targets_verified===678 && ps678Evidence.frozen_sources_verified===722 && ps678Evidence.delta_from_hub674.new_language_bearing_blocks===47 && ps678Evidence.new_blocks_by_classification["unchanged-structural"]===21 && ps678Evidence.revised_blocks_by_classification["translated-content"]===3 && !ps678Evidence.full_language_certification, "Pashto current source bytes, meaningful delta and limits");
check(ps674Evidence.changed_files.length===39 && ps674Evidence.changed_files.every(f=>f.matches) && ps674Evidence.delta_from_hub668.new_language_bearing_blocks===38 && ps674Evidence.new_blocks_by_classification["unchanged-structural"]===32 && ps674Evidence.revised_blocks_by_classification["translated-content"]===10 && ps674Evidence.reader_guide_choice_records.length===6 && !ps674Evidence.full_language_certification, "Pashto674 public bytes, scoped source delta and localized review");
check(ps674Evidence.targets_verified===674 && ps674Evidence.frozen_sources_verified===722 && ps674Evidence.whole_reaudit.owner_reviewed_units===41 && ps674Evidence.whole_reaudit.pending_units===258 && ps674Evidence.reader_units===321 && ps674Evidence.release_source_units===405, "Pashto674 source and reader boundaries");
check(ps668Evidence.changed_files.length===44 && ps668Evidence.changed_files.every(f=>f.matches) && ps668Evidence.delta_from_hub664.new_language_bearing_blocks===27 && ps668Evidence.new_blocks_by_classification["unchanged-structural"]===19 && ps668Evidence.revised_blocks_by_classification["translated-content"]===8 && ps668Evidence.reader_guide_choice_records.length===6 && !ps668Evidence.full_language_certification, "Pashto668 public bytes, scoped source delta and localized review");
check(ps668Evidence.targets_verified===668 && ps668Evidence.frozen_sources_verified===722 && ps668Evidence.whole_reaudit.owner_reviewed_units===35 && ps668Evidence.whole_reaudit.pending_units===264 && ps668Evidence.reader_units===321 && ps668Evidence.release_source_units===405, "Pashto668 source and reader boundaries");
check(ps664Evidence.changed_files.length===37 && ps664Evidence.changed_files.every(f=>f.matches) && ps664Evidence.delta_from_hub659.new_language_bearing_blocks===37 && ps664Evidence.new_blocks_by_classification["unchanged-structural"]===22 && ps664Evidence.reader_guide_choice_records.length===6 && !ps664Evidence.full_language_certification, "Pashto664 public bytes, scoped source delta and localized review");
check(ps664Evidence.targets_verified===664 && ps664Evidence.frozen_sources_verified===722 && ps664Evidence.whole_reaudit.owner_reviewed_units===31 && ps664Evidence.whole_reaudit.pending_units===268 && ps664Evidence.reader_units===321 && ps664Evidence.release_source_units===405, "Pashto664 source and reader boundaries");
check(ps659Evidence.changed_files.length===41 && ps659Evidence.changed_files.every(f=>f.matches) && ps659Evidence.delta_from_hub656.new_language_bearing_blocks===41 && ps659Evidence.new_blocks_by_classification["unchanged-structural"]===16 && ps659Evidence.reader_guide_choice_records.length===6 && !ps659Evidence.full_language_certification, "Pashto659 public source identity, language-bearing delta and scoped review");
const ps656Evidence = JSON.parse(await read("evidence/PASHTO656_PUBLIC_INTAKE_20260930.json"));
check(ps656Evidence.changed_files.length===43 && ps656Evidence.changed_files.every(f=>f.matches) && ps656Evidence.delta_from_hub654.new_language_bearing_blocks===55 && ps656Evidence.reader_guide_choice_records.length===6 && !ps656Evidence.full_language_certification, "Pashto656 changed public bytes and scope");
check(ps654Evidence.changed_files.length===46 && ps654Evidence.changed_files.every(f=>f.matches) && ps654Evidence.delta_from_hub652.source_units===2 && ps654Evidence.math_sample.formula_containers===267 && ps654Evidence.reader_guide_choice_records.length===6, "Pashto654 verified changed bytes and bounded review");
check(ps652Evidence.changed_files.length===44 && ps652Evidence.changed_files.every(f=>f.matches) && ps652Evidence.delta_from_hub648.source_units===4 && ps652Evidence.math_sample.formula_containers===227 && ps652Evidence.reader_guide_choice_records.length===6, "Pashto652 verified changed bytes and bounded review");
check(ps648Evidence.targets_verified === 648 && ps648Evidence.frozen_sources_verified === 722 && ps648Evidence.changed_files.length === 46 && ps648Evidence.changed_files.every(f=>f.matches) && ps648Evidence.failures.length === 0, "Pashto648 public source/archive bytes");
check(ps648Evidence.whole_unit_reaudit_owner_count === 18 && ps648Evidence.whole_unit_reaudit_remaining === 281 && ps648Evidence.reader_units === 321 && !ps648Evidence.reader_accepted && !ps648Evidence.full_semantic_reaudit, "Pashto648 source-only and incomplete review scope");
check(ps648Evidence.aligned_blocks === 9593 && ps648Evidence.canon_records === 6068 && ps648Evidence.canon_sample.pages_actually_viewed.length === 3 && ps648Evidence.reader_guide_choice_records.length === 9, "Pashto648 alignment, actual canon sample and localized guide choices");

check(ps644Evidence.targets_verified === 644 && ps644Evidence.frozen_sources_verified === 722 && ps644Evidence.changed_files.length === 49 && ps644Evidence.changed_files.every(f=>f.matches) && ps644Evidence.failures.length === 0, "Pashto644 public source/archive bytes");
check(ps644Evidence.whole_unit_reaudit_owner_count === 16 && ps644Evidence.whole_unit_reaudit_remaining === 283 && ps644Evidence.reader_units === 321 && !ps644Evidence.manager_full_semantic_rereview && ps644Evidence.metadata_findings.length === 0, "Pashto644 review limits and corrected native arithmetic");
check(ps642Evidence.targets_verified === 642 && ps642Evidence.frozen_sources_verified === 722 && ps642Evidence.changed_files.length === 46 && ps642Evidence.changed_files.every(f=>f.matches) && ps642Evidence.byte_verification_failures.length === 0, "Pashto642 exact source/archive bytes");
check(ps642Evidence.reader_units === 321 && ps642Evidence.whole_unit_reaudit_owner_count === 15 && ps642Evidence.whole_unit_reaudit_remaining === 299-15 && !ps642Evidence.manager_full_semantic_rereview && ps642Evidence.metadata_findings[0].displayed_remaining === 280, "Pashto642 separates accurate hub arithmetic from reported native-status defect");
check(ps638Evidence.targets_verified === 638 && ps638Evidence.frozen_sources_verified === 722 && ps638Evidence.changed_files.length === 38 && ps638Evidence.changed_files.every(f=>f.matches) && ps638Evidence.failures.length === 0, "Pashto638 exact source/archive bytes");
check(ps638Evidence.reader_units === 321 && ps638Evidence.whole_unit_reaudit_owner_count === 14 && ps638Evidence.whole_unit_reaudit_remaining === 285 && !ps638Evidence.manager_full_semantic_rereview && ps638Evidence.independent_replay.canon_linked_language_blocks === 9, "Pashto638 preserves reader and bounded canon-review limits");
check(ps635Evidence.targets_verified === 635 && ps635Evidence.frozen_sources_verified === 722 && ps635Evidence.changed_files.length === 89 && ps635Evidence.changed_files.every(f=>f.matches) && ps635Evidence.failures.length === 0, "Pashto635 exact source/archive bytes");
check(ps635Evidence.reader_units === 321 && ps635Evidence.whole_unit_reaudit_owner_count === 11 && ps635Evidence.whole_unit_reaudit_remaining === 288 && !ps635Evidence.manager_full_semantic_rereview, "Pashto635 preserves reader and review limits");
check(ps632Evidence.source_units===632 && ps632Evidence.source_unit_delta===10 && ps632Evidence.changed_files.length===39 && ps632Evidence.changed_files.every(f=>f.matches) && ps632Evidence.failures.length===0, "Pashto632 public source bytes");
check(ps632Evidence.reader_units===321 && ps632Evidence.whole_sol6_units_reaudited===10 && ps632Evidence.whole_sol6_units_pending===289 && ps632Evidence.canon_sample.pages_actually_viewed.length===2 && !ps632Evidence.full_linguistic_certification, "Pashto632 reader, review and canon scope");
check(ps622Evidence.source_units === 622 && ps622Evidence.source_unit_delta === 10 && ps622Evidence.changed_files.length === 27 && ps622Evidence.changed_files.every(f=>f.matches) && ps622Evidence.aligned_blocks_verified === 9217 && ps622Evidence.canon_record_hash_bindings === 5834 && ps622Evidence.failures.length === 0, "Pashto622 public source/alignment evidence");
check(ps622Evidence.canon_sample.pages_actually_viewed.length === 2 && ps622Evidence.math_sample.new_unit_checks.length === 10 && ps622Evidence.whole_sol6_units_reaudited === 8 && ps622Evidence.whole_sol6_units_pending === 291 && !ps622Evidence.full_linguistic_certification && ps622Evidence.reader_units === 321, "Pashto622 bounded canon/math sample, incomplete full review and reader scope");
check(ps612Evidence.source_units === 612 && ps612Evidence.source_unit_delta === 4 && ps612Evidence.changed_files.length === 45 && ps612Evidence.changed_files.every(f=>f.matches) && ps612Evidence.aligned_blocks_verified === 9074 && ps612Evidence.canon_record_hash_bindings === 5761 && ps612Evidence.failures.length === 0, "Pashto612 needs exact public source/alignment evidence");
check(ps612Evidence.canon_sample.pages_actually_viewed.length === 2 && ps612Evidence.whole_sol6_units_reaudited === 8 && ps612Evidence.whole_sol6_units_pending === 291 && !ps612Evidence.full_linguistic_certification && ps612Evidence.reader_units === 321, "Pashto612 must retain canon sample and incomplete linguistic/reader scope");
check(ps608Evidence.failures.length === 0 && ps608Evidence.source_units === 608 && ps608Evidence.frozen_source_units === 722 && ps608Evidence.all44_archive_members_match_owner_public_receipt.length === 44 && ps608Evidence.all44_archive_members_match_owner_public_receipt.every(f=>f.matches), "Pashto608 needs anonymous archive/source/target and44-member identity evidence");
check(ps608Evidence.owner_new_reaudit_whole_units === 5 && ps608Evidence.owner_new_reaudit_pending === 294 && ps608Evidence.whole_unit_reaudit_segment_records === 43 && !ps608Evidence.whole_corpus_linguistic_certification && ps608Evidence.reader_units === 321, "Five reviewed units must not be promoted to full608 linguistic certification");
check(["OLSTH-024","OLSTH-031","OLSTH-032"].every(id=>ps608Evidence.correction_objects[id].status === "superseded"), "Withdrawn false positives must not remain active source findings");
check(ps606Evidence.failures.length === 0 && ps606Evidence.source_units === 606 && ps606Evidence.source_unit_delta === 11 && ps606Evidence.new_alignment_blocks === 211 && ps606Evidence.new_changed_blocks_with_canon === 153, "Pashto606 needs exact changed-source and alignment evidence");
check(ps606Evidence.archive.source_entries_crc_and_hash_verified === 722 && ps606Evidence.archive.target_entries_crc_and_hash_verified === 606 && ps606Evidence.archive.exact_target_scope_through606 && ps606Evidence.archive.unaccepted607_absent, "Pashto606 archive must preserve frozen722 sources and exclude unaccepted607");
check(ps606Evidence.public_readbacks.length === 28 && ps606Evidence.public_readbacks.every(f=>f.pass) && !ps606Evidence.whole_corpus_translation_certified && ps606Evidence.reader_units === 321, "Pashto606 public bytes do not constitute full linguistic or new-reader certification");
check(ps606Evidence.source_findings.withdrawn === "OLSTH-024" && ps606Evidence.manager.model === "gpt-6-astra" && ps606Evidence.manager.effort === "ultra", "Pashto606 needs the explicit retirement and actual audit model");
check(ps595Evidence.failures.length === 0 && ps595Evidence.source_units === 595 && ps595Evidence.source_unit_delta === 9 && ps595Evidence.new_alignment_blocks === 143 && ps595Evidence.new_changed_blocks_with_canon === 110, "Pashto595 changed-unit and alignment evidence");
check(ps595Evidence.archive_validation.crc_passed && ps595Evidence.archive_validation.frozen_sources_verified === 722 && ps595Evidence.archive_validation.targets_present === 595 && ps595Evidence.archive_validation.exact_through595, "Pashto595 archive must contain exactly the accepted scope and frozen sources");
check(ps595Evidence.previous_targets_unchanged === 585 && ps595Evidence.previous_target_repairs === 1 && ps595Evidence.semantic_repairs_closed.length === 2 && ps595Evidence.semantic_repairs_pending.length === 0, "Pashto595 must distinguish the verified repairs from unchanged targets");
check(ps595Evidence.new_targets.length === 9 && ps595Evidence.new_targets.every(x=>x.source_and_target_match) && ps595Evidence.public_files === 21 && !ps595Evidence.whole_corpus_translation_certified, "Pashto595 readback is bounded, not whole-language certification");
check(ps586Evidence.failures.length === 0 && ps586Evidence.source_units === 586 && ps586Evidence.source_unit_delta === 40 && ps586Evidence.previous_targets_unchanged === 546 && ps586Evidence.new_alignment_blocks === 527 && ps586Evidence.new_changed_blocks_with_canon === 383 && ps586Evidence.public_files === 32, "Pashto586 frozen-source/alignment/public-file delta evidence");
check(ps586Evidence.semantic_repair_pending.length === 2 && !ps586Evidence.whole_corpus_translation_certified && ps586Evidence.reader_units === 321, "Pashto586 must retain pending semantic repairs and reader321 boundary");
check(ps546Evidence.failures.length === 0 && ps546Evidence.source_units === 546 && ps546Evidence.frozen_source_units === 722 && ps546Evidence.source_unit_delta === 10 && ps546Evidence.aligned_block_delta === 121 && ps546Evidence.changed_content_canon_row_delta === 86 && ps546Evidence.previous_targets_unchanged === 536 && ps546Evidence.public_files_replayed === 52 && ps546Evidence.math_spans_verified === 220 && ps546Evidence.staged_units.length === 5, "Pashto546 must have exact changed-source, canon-reference and math evidence");
const ps536Evidence = JSON.parse(await read("evidence/PASHTO536_MANAGER_AUDIT_20260929.json"));
check(ps536Evidence.failures.length === 0 && ps536Evidence.accepted_draft_units === 536 && ps536Evidence.frozen_files === 722 && ps536Evidence.aligned_blocks === 7990 && ps536Evidence.canon_use_rows === 4977 && ps536Evidence.staged_unaccepted_units === 5 && ps536Evidence.delta_since520.units === 16 && ps536Evidence.unchanged_previous_targets === 519 && ps536Evidence.predicativity_repair_verified_exact_two_words, "Pashto536 source checkpoint must retain exact scope and predecessor bytes");
check(ps520Evidence.failures.length === 0 && ps520Evidence.accepted_draft_units === 520 && ps520Evidence.frozen_files === 722 && ps520Evidence.aligned_blocks === 7817 && ps520Evidence.canon_hash_bound_changed_blocks === 4882 && ps520Evidence.unaccepted_staged_units === 5 && ps520Evidence.rule_label_repair.manager_read_full_diff_and_macro_definition, "Pashto520 needs current public identity and concrete label-repair evidence");
const ps500 = psEdition; // Historical source checkpoints are not the new complete reader.
// Follow the current source checkpoint, not a hard-coded historical counter.
const psCurrentSourceEvidence = JSON.parse(await read(ps500.public_source_checkpoint.evidence));
const psDigits = value => String(value).replace(/\d/g, digit => "۰۱۲۳۴۵۶۷۸۹"[Number(digit)]);
const psCurrentEvidencePath = ps500.public_source_checkpoint.evidence;
check([ps500.source_progress.evidence, ps500.evidence.source_checkpoint_readback, ps500.evidence.manager_public_readback].every(path => path === psCurrentEvidencePath), "Pashto current evidence aliases must agree");
check(ps500.evidence.scope === ps500.source_progress.manager_scope && [psCurrentSourceEvidence.source_units, psCurrentSourceEvidence.whole_reaudit.owner_reviewed_units, psCurrentSourceEvidence.whole_reaudit.pending_units].every(count => ps500.evidence.scope.includes(psDigits(count))), "Pashto evidence prose must describe the current source and review scope");
check(psCurrentSourceEvidence.changed_files.every(file => file.matches) && psCurrentSourceEvidence.frozen_sources_verified === 722 && psCurrentSourceEvidence.targets_verified === psCurrentSourceEvidence.source_units && psCurrentSourceEvidence.failures.length === 0 && !psCurrentSourceEvidence.full_language_certification && !psCurrentSourceEvidence.expanded_reader_accepted, "Pashto current source evidence must retain verified bytes and reader limits");
check(psCurrentSourceEvidence.target_delta.filter(item => item.kind === "added").length === psCurrentSourceEvidence.source_units - psCurrentSourceEvidence.previous_source_units, "Pashto source delta must count actual newly present target files");
check(psCurrentSourceEvidence.whole_reaudit.owner_reviewed_units + psCurrentSourceEvidence.whole_reaudit.pending_units === psCurrentSourceEvidence.whole_reaudit.scope_units, "Pashto review accounting must reconcile");

check(ps500.previous_source_checkpoint_668.commit===ps668Evidence.commit && ps500.previous_source_progress_668.archive_sha256===ps668Evidence.archive.sha256, "Preserve historical Pashto668 evidence");
check(ps500.previous_source_checkpoint_664.commit===ps664Evidence.commit && ps500.previous_source_progress_664.archive_sha256===ps664Evidence.archive.sha256, "Preserve historical Pashto664 evidence");
check(ps500.previous_source_checkpoint_659.commit===ps659Evidence.commit && ps500.previous_source_progress_659.archive_sha256===ps659Evidence.archive.sha256, "Preserve historical Pashto659 evidence");
check(ps500Evidence.failures.length === 0 && ps500Evidence.source_files_verified === 722 && ps500Evidence.accepted_target_files_verified === 500, "Pashto500 requires actual source/target replay");
check(ps500Evidence.aligned_blocks_verified === 7561 && ps500Evidence.changed_blocks_with_canon_hash_references === 4734 && ps500Evidence.staged_unaccepted_files === 4, "Pashto500 alignment and staged scope");
check(ps500.previous_source_checkpoint_500.commit === ps500Evidence.commit, "Preserve historical Pashto500 checkpoint identity");
check([psCurrentSourceEvidence.source_units, psCurrentSourceEvidence.whole_reaudit.owner_reviewed_units, psCurrentSourceEvidence.whole_reaudit.pending_units].every(count => ps500.coverage_basis.includes(psDigits(count))), "Pashto current prose coverage cannot retain stale source/review counts");
check(ps500.previous_source_checkpoint_656.commit === ps656Evidence.commit && ps500.previous_source_progress_656.archive_sha256 === ps656Evidence.archive.sha256, "Preserve Pashto656 snapshot while advancing current source coverage");
check(ps515Evidence.failures.length === 0 && ps515Evidence.frozen_files === 722 && ps515Evidence.accepted_draft_units === 515 && ps515Evidence.aligned_blocks === 7765 && ps515Evidence.canon_hash_bound_changed_blocks === 4861 && ps515Evidence.unaccepted_staged_units === 4, "Pashto515 needs exact source/alignment/canon-reference replay");
check(ps500.previous_source_checkpoint_586.commit === ps586Evidence.commit && ps500.previous_source_progress_586.archive_sha256 === ps586Evidence.archive.sha256, "Preserve the historical Pashto586 source snapshot");
check(ps500.previous_source_checkpoint_595.commit === ps595Evidence.commit && ps500.previous_source_progress_595.archive_sha256 === ps595Evidence.archive.sha256, "Preserve historical Pashto595 identity");
check(ps500.independent_reaudit.owner_reviewed_units===psCurrentSourceEvidence.whole_reaudit.owner_reviewed_units && ps500.independent_reaudit.pending_units===psCurrentSourceEvidence.whole_reaudit.pending_units && ps500.independent_reaudit.reviewed_ids.length===ps500.independent_reaudit.owner_reviewed_units, "Pashto current review counts must agree");
check(ps500.public_source_checkpoint.commit === psCurrentSourceEvidence.commit && ps500.source_progress.archive_sha256 === psCurrentSourceEvidence.archive.sha256 && ps500.source_progress.archive_bytes === psCurrentSourceEvidence.archive.bytes, "Pashto current public source identity");
check(ps500.supplementary_downloads[0].downloads[0].url === psCurrentSourceEvidence.archive.url && !ps595Evidence.whole_corpus_translation_certified, "Pashto source ZIP needs a usable download and scoped claims");
check((await read(ps500.reader_guide)).includes('lang="ps-Arab-PK"') && !(await read("README.md")).includes("**پښتو (پاکستان): ۳۹۳"), "Historical Pashto guide stays available without foregrounding superseded defects");
check(ps500.reader_guide === `evidence/PASHTO${psCurrentSourceEvidence.source_units}_REVIEW.ps.html` && (await read(ps500.reader_guide)).includes('lang="ps-Arab-PK" dir="rtl"') && ps500.status.includes("bounded-terminology-repair-verified") && !ps500.status.includes("terminology-repair-pending"), "Pashto must expose its native guide and verified repair status");
for (const [id, sources, units, epubUnits] of [["openlogic-ps-arab-pk",psCurrentSourceEvidence.source_units,321,321],["openlogic-bn-beng-in",722,722,722]]) {
  const edition = id === "openlogic-bn-beng-in" ? bnBeforeComplete : psEdition;
  check(edition.source_units_translated === sources && edition.standalone_reader_units === units, `${id}: source and reader scope must stay distinct`);
  check(edition.readers.some(item => item.format === "EPUB" && item.source_units === epubUnits), `${id}: format-specific EPUB scope missing`);
  for (const item of edition.ordered_downloads) check([...newDelivery.files,...bengaliRepair.files,...psCurrent.files,...psV070.files,...psV071.files,...bnFullReader.files,...bnFullEpub.files].some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes && file.matches), `${id}: public download not verified`);
  if (id === "openlogic-ps-arab-pk") check(edition.ordered_downloads.slice(0,3).map(item => item.format).join(",") === "PDF,TEX,ZIP", "Pashto needs PDF/direct cumulative LaTeX/source ZIP order");
  else {
    check(edition.source_packaging_status === "direct-cumulative-LaTeX-and-full-source-ZIP-verified" && edition.pertinent_pdf_exists === false && edition.online_reading_preview, "Bengali needs full cumulative source and its no-PDF online preview");
    check(edition.ordered_downloads.slice(0,2).map(item=>item.format).join(',') === "TEX,ZIP", "Bengali no-PDF source order must be direct LaTeX then ZIP");
    check(bnFullReader.files.length === 12 && bnFullReader.files.every(f=>f.matches) && bnFullReader.failures.length === 0, "Bengali complete HTML needs twelve matched anonymous public files");
    check(bnFullReader.source_archive.members === 1510 && bnFullReader.source_archive.frozen_source_hash_matches === 722 && bnFullReader.source_archive.target_hash_matches === 722 && bnFullReader.source_archive.direct_tex_matches_archived, "Bengali full source archive must bind all 722 original and translated files and direct LaTeX");
    check(bnFullReader.reader_structure.tex_unique_units === 722 && bnFullReader.reader_structure.tex_properly_nested && bnFullReader.reader_structure.html_unique_units === 722 && bnFullReader.reader_structure.html_order_matches && bnFullReader.reader_structure.broken_internal_links === 0, "Bengali complete reader requires exact unit membership, nested TeX, ordered HTML and working internal links");
    check(edition.html_reader_units === 722 && edition.epub_reader_units === 722 && edition.full_pdf_published === false && edition.full_epub_published === true && edition.zenodo_reader_units === 299, "Bengali HTML/EPUB722 must preserve old Zenodo299 and pending full PDF");
    check(bnFullEpub.files.length === 12 && bnFullEpub.files.every(f=>f.matches) && bnFullEpub.failures.length === 0, "Bengali full EPUB needs anonymous exact public assets and clean bounded checks");
    check(bnFullEpub.epub.source_units === 722 && bnFullEpub.epub.mathml === 43521 && bnFullEpub.epub.epubcheck_messages === 0 && bnFullEpub.reader_structure.tex_properly_nested, "Bengali EPUB must bind all 722 units, MathML, exact EPUBCheck report and properly nested direct LaTeX");
    check(bnFullEpub.source_archive.members === 1515 && bnFullEpub.source_archive.frozen_source_hash_matches === 722 && bnFullEpub.source_archive.nonempty_targets === 722 && bnFullEpub.source_archive.direct_tex_matches_archived, "Bengali current source ZIP must bind the exact direct LaTeX and all sources/targets");
    check(bnFullEpub.ledger.rows === 7825 && bnFullEpub.ledger.exact_spans_checked === 15650 && bnFullEpub.ledger.canon_passage_references_resolve && bnFullEpub.source_archive.changed_targets.length === 5, "Bengali v0.5.1 needs exact segment bindings and bounded typography changes");
    check(bengaliRepair.github_files_matched === 6 && bengaliRepair.static_source_inspection.unique_units === 299, "Preserve historical Bengali299 source-repair evidence");
  }
}
check(newDelivery.files.length === 30 && newDelivery.files.every(item => item.matches), "Pashto/Bengali intake must preserve the thirty matched readbacks");
const currentSources = JSON.parse(await read("evidence/SOURCE_PROGRESS_BN390_TA561_TE344_PS300_20260921.json"));
const updatedBnTe = JSON.parse(await read("evidence/SOURCE_PROGRESS_BN496_TE394_20260926.json"));
const bengali514 = JSON.parse(await read("evidence/BN514_PUBLIC_SOURCE_20260926.json"));
check(bengali514.changed_units === 18 && bengali514.changed_segments === 167 && bengali514.changed_language_segments === 145 && bengali514.failures.length === 0, "Bengali514 requires exact changed-segment replay, not an owner count alone");
check(bengali514.bounded_semantic_check.source_correction_id === 'BN-SRC-411' && bengali514.canon_sample.original_visually_inspected && !bengali514.full_semantic_reaudit, "Keep Bengali source/canon sampling bounded and source-grounded");
const bnMrCurrent = JSON.parse(await read("evidence/BN599_MR270_SOURCE_CHECK_20260927.json"));
const bn722 = JSON.parse(await read("evidence/BN722_PUBLIC_SOURCE_20260928.json"));
const bn722Edition = bnBeforeComplete; // Historical source-only checkpoint, not the current reader.
check(bn722.inventory_objects === 1444 && bn722.unit_ids === 722 && bn722.failures.length === 0, "Bengali722 needs all frozen and target source objects, not an owner count alone");
check(bn722Edition.public_source_checkpoint_commit === bn722.commit && bn722.reader_units === 299 && !bn722.new_reader_release && !bn722.linguistic_certification, "Bengali722 source completion must not inflate reader coverage or linguistic assurance");
check(bnMrCurrent.bn.changed_units === 85 && bnMrCurrent.bn.changed_segments === 844 && bnMrCurrent.bn.changed_language_segments === 798, 'Bengali599 requires actual85-unit /844-segment replay');
check(bnMrCurrent.mr.targets_verified === 270 && bnMrCurrent.mr.reader_units === 194 && bnMrCurrent.mr.changed_segments === 634 && bnMrCurrent.mr.changed_language_segments === null, 'Marathi270 source coverage must not inflate readers or assert an unmeasured linguistic delta');
check(bnMrCurrent.mr_public_tree.selected_local_git_objects_matching_public_blob_ids === 999 && bnMrCurrent.mr_public_tree.anonymous_raw_byte_checks.length === 4, 'Marathi270 needs public Git object identities and bounded raw byte evidence');
check(bnMrCurrent.bn.canon_sample.original_page_visually_inspected && bnMrCurrent.mr.canon_sample.original_page_visually_inspected && !bnMrCurrent.full_semantic_reaudit && !bnMrCurrent.new_reader_release, 'Source/canon samples must retain their bounded scope');
check(bnMrCurrent.mr.pending_reader_defect.released194_contains_sample === false, 'Pending Marathi reader defect must not be attributed to the released194 reader');
for(const lane of ['bn','mr'])check(bnMrCurrent[lane].failures.length===0 && bnMrCurrent[lane].frozen_sources_verified===722, 'Each source checkpoint needs complete frozen-source identity replay');
const telugu410 = JSON.parse(await read("evidence/TE410_PUBLIC_SOURCE_MIRROR_20260926.json"));
check(telugu410.changed_units === 16 && telugu410.changed_segments === 247 && telugu410.changed_linguistic_segments === 141 && telugu410.failures.length === 0, "Telugu410 requires actual changed-segment replay");
check(telugu410.zenodo.latest_record === 22309234 && telugu410.zenodo.reader276_mirror === false, "Preserve the historical Telugu mirror-gap finding");
const teluguZenodoMirror = JSON.parse(await read(telugu276.evidence.zenodo_mirror_readback));
check(telugu276.version_doi === '10.5281/zenodo.22726674' && teluguZenodoMirror.record_id === 22726674 && teluguZenodoMirror.anonymous && teluguZenodoMirror.files.length === 20 && teluguZenodoMirror.files.every(f => f.matches), 'Telugu276 Zenodo mirror requires all twenty exact public matches');
for (const asset of telugu276.ordered_downloads) check(teluguZenodoMirror.files.some(f => f.name === asset.name && f.bytes === asset.bytes && f.sha256 === asset.sha256), 'Telugu mirror must retain the exact reader/source download identities');
const bnTeSegments = JSON.parse(await read("evidence/BN_TE_CHANGED_SEGMENTS_20260926.json"));
for (const [lane, units, segments] of [['bn',106,1123],['te',50,677]]) {
  const replay=bnTeSegments.lanes.find(row=>row.lane===lane);
  check(replay.changed_units===units && replay.segments_checked===segments && replay.failures.length===0, `${lane}: all changed units need a segment and canon-ID replay`);
}
const taBeforeComplete = JSON.parse(await read("evidence/TAMIL_BEFORE_COMPLETE_20260928.json"));
for (const [id, lane] of [["openlogic-bn-beng-in","bn"],["openlogic-ta-taml-in","ta"],["openlogic-te-telu-in","te"],["openlogic-ps-arab-pk","ps"]]) {
  const edition = lane === "ta" ? taBeforeComplete : lane === "bn" ? bnBeforeComplete : lane === "te" ? teBeforeComplete : psEdition;
  const source = lane === 'ps' ? psCurrentSourceEvidence : lane === 'te' ? telugu410 : lane === 'bn' ? bn722 : currentSources.checkpoints.find(item => item.lane === lane);
  check(source.failures.length === 0 && source.frozen_sources_verified === 722 && source.targets_verified === edition.source_units_translated, `${id}: source progress requires verified frozen sources and mapped targets`);
  check(source.commit === edition.public_source_checkpoint.commit && (lane === "bn" ? source.reader_units === 299 && edition.html_reader_units === 722 : source.reader_units === edition.standalone_reader_units) && source.full_semantic_reaudit === false, `${id}: preserve historical source checkpoint scope and separately verify newer readers`);
}
const teComplete = catalogue.editions.find(item=>item.id === "openlogic-te-telu-in");
const teCompleteEvidence = JSON.parse(await read("evidence/TE722_COMPLETE_SOURCE_MANAGER_20260928.json"));
check((teComplete.release_tag === "v2.0.1-olp-a699128f" || teComplete.layout === "openlogic-locale-0c87d6b9") && teComplete.previous_public_release.endsWith("/v1.0.1-full-olp0722"), "Telugu complete release and preserved v1.0.1 identity");
check(["source_units_translated","standalone_reader_units","pdf_reader_units","html_reader_units","epub_reader_units"].every(k=>teComplete[k]===722), "Telugu full722 source and reader scopes");
check(teComplete.online_html_reader_units === 23 && teComplete.html_delivery_kind === "offline-ZIP" && teComplete.public_reader === teComplete.readers[0].url && teComplete.readers[0].format === "PDF", "Keep old23-unit online Telugu sample distinct");
const tePrevDownloads = (teComplete.supplementary_downloads || []).find(g => g.title.includes("v1.0.1-full-olp0722"))?.downloads || [];
check((teComplete.layout === "openlogic-locale-0c87d6b9" ? teComplete.ordered_downloads.every(x=>x.format==="PDF") && teComplete.ordered_downloads.length >= 3 : teComplete.ordered_downloads.map(x=>x.format).join(",")==="PDF,ZIP") && tePrevDownloads.slice(0,3).map(x=>x.format).join(",")==="PDF,TEX,ZIP", "Telugu current downloads and preserved historical v1.0.1 PDF/TEX/ZIP order");
check(teCompleteEvidence.files.length===4 && teCompleteEvidence.files.every(x=>x.matches) && teCompleteEvidence.retained_reader_readbacks.length===16 && teCompleteEvidence.retained_reader_readbacks.every(x=>x.matches) && teCompleteEvidence.inherited_zenodo_files_unchanged===28 && teCompleteEvidence.zenodo_files===30, "Telugu public source bytes and inherited preservation");
for(const asset of tePrevDownloads) check([...teCompleteEvidence.files,...teCompleteEvidence.retained_reader_readbacks].some(x=>x.host==="github" && x.url===asset.url && x.bytes===asset.bytes && x.sha256===asset.sha256 && x.matches), "Telugu historical v1.0.1 exact proven download");
check(["source_files","target_files","body_spans"].every(k=>teCompleteEvidence.source_replay[k]===722) && teCompleteEvidence.source_replay.members===3328 && teCompleteEvidence.source_replay.figure_files===105 && teCompleteEvidence.source_replay.bad_crc_member===null && Object.values(teCompleteEvidence.source_replay.required_dependencies).every(Boolean) && teCompleteEvidence.failures.length===0, "Telugu complete editable source/dependencies");
check(teCompleteEvidence.source_replay.direct_tex_is_pdf_build_driver===false && teCompleteEvidence.full_linguistic_certification===false && teComplete.evidence.review_localization_status==="identified-localization-defects-closed", "Preserve Telugu build-route and bounded review-closure limits");
const teReviewCheck = JSON.parse(await read(teComplete.evidence.review_localization_check));
check(teReviewCheck.public_file_readbacks.length===12 && teReviewCheck.public_file_readbacks.every(x=>x.matches&&x.anonymous) && teReviewCheck.structure.decisions===1117 && teReviewCheck.structure.occurrences===2446 && teReviewCheck.independent_checks.conservative_confidence_repairs_retained===6, "Telugu review closure needs exact public files and preserved decisions/confidence");
check(teReviewCheck.localization_status==="identified-localization-defects-closed" && teReviewCheck.structure.new_rationales===78 && teReviewCheck.structure.early_alternatives===135 && teReviewCheck.structure.early_authority_uses===578 && teReviewCheck.independent_checks.failed===0 && teReviewCheck.bounds.full_linguistic_certification===false && teComplete.evidence.confidence_reconciliation_verified===true, "Accept the verified Telugu localization repair without claiming full linguistic certification");
const teWebCheck = JSON.parse(await read(teComplete.evidence.review_web_check));
check(teReviewCheck.open_findings.some(f=>f.id==='TE-REVIEW-WEB-01') && teWebCheck.closed_findings.includes('TE-REVIEW-WEB-01') && teComplete.evidence.review_web_access_status==='paginated-native-review-public-verified', "Retain the historical preview finding and its verified web repair");
check(teWebCheck.structure.decisions===1117 && teWebCheck.structure.occurrences===2446 && teWebCheck.structure.priority===70 && teWebCheck.structure.full_pages===23 && teWebCheck.structure.priority_pages===2 && teWebCheck.structure.failures===0, "Telugu web review retains complete decision and locator scope");
check(teWebCheck.public_file_readbacks.length===28 && teWebCheck.public_file_readbacks.every(f=>f.matches&&f.anonymous) && teWebCheck.article_preservation.every(f=>f.articles_unchanged) && teWebCheck.bounds.full_linguistic_certification===false && teWebCheck.rendered_checks.exact_ai_disclosure, "Telugu web review requires public byte identity, unchanged content and honest provenance");
check(teComplete.related_editions.some(x=>x.url===teWebCheck.review_url) && teComplete.limitations.some(t=>t.includes('23 చదవదగిన వెబ్')), "Link the readable Telugu review from the language card");
check(!/[\u0980-\u09ff]/u.test(teComplete.limitations.join(" ")), "No accidental Bengali script in Telugu limitations");
const tamilChapter = catalogue.editions.find(item => item.id === "openlogic-ta-taml-in").supplementary_downloads[0];
const tamilChapterEvidence = JSON.parse(await read("evidence/TAMIL_ORDINALS_SOURCE_COMPANION_20260921.json"));
check(tamilChapter.source_units === 11 && tamilChapter.scope_kind === "chapter", "Tamil Ordinals is a separate eleven-unit chapter");
check(tamilChapter.downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP", "Separate chapter must keep PDF/direct-LaTeX/source-ZIP order");
check(tamilChapterEvidence.failures.length === 0 && tamilChapterEvidence.reader_units.length === 11 && tamilChapterEvidence.support.length === 14 && tamilChapterEvidence.reachable_units === 11 && tamilChapterEvidence.master_inverse_reconstruction_exact, "Tamil chapter requires actual payload, dependency and master checks");
check(tamilChapterEvidence.reader_units.every(item => item.exact_blob_match) && tamilChapterEvidence.support.every(item => item.source_and_declared_rewrite_match), "All Tamil embedded source payloads must match their declared originals");
for (const [index, evidenceKey] of [[0,"pdf"],[1,"direct_tex"],[2,"archive"]]) {
  const actual = tamilChapter.downloads[index], expected = tamilChapterEvidence[evidenceKey];
  check(actual.url === expected.url && actual.bytes === expected.bytes && actual.sha256 === expected.sha256, "Tamil chapter download must match anonymous readback");
}
check(script.includes("edition.supplementary_downloads") && script.includes('chapter.className = "download-supplement"'), "Additional chapter downloads must use a collapsed native disclosure");
check(script.includes("Configured reader (local)") && script.includes("Canon-admitted units"), "Reader and canon-admission distinctions must be visible");
check(catalogue.editions.every(item => !item.repository || /^https:\/\//.test(item.repository)), "repository links must use HTTPS");
check(catalogue.editions.every(item => !item.release || /^https:\/\//.test(item.release)), "release links must use HTTPS");
check(catalogue.editions.every(item => item.source_units_translated == null || (item.source_units_translated >= 0 && item.source_units_translated <= 722)), "source counts must stay within 0..722");
check(catalogue.editions.every(item => item.source_units_preserved == null || (item.source_units_preserved >= 0 && item.source_units_preserved <= 722)), "preserved-source counts must stay within 0..722");
check(catalogue.editions.every(item => item.standalone_reader_units == null || (item.standalone_reader_units >= 0 && item.standalone_reader_units <= 722)), "reader counts must stay within 0..722");

for (const needle of [
  '<select id="language-select"',
  'id="edition-grid"',
  'id="search"',
  'data-filter="complete"',
  'href="https://kokunoyumeto.github.io/program-matematika-indonesia/"',
  'href="https://openlogicproject.org/"',
  '<noscript>'
]) check(html.includes(needle), `missing HTML requirement: ${needle}`);

check(script.includes('new URL("catalogue/editions.json"'), "site must read the canonical catalogue");
check(script.includes('cache: "no-store"'), "catalogue reads must bypass stale browser caches");
check(script.includes('window.addEventListener("focus"'), "a returning tab must refresh the catalogue");
check(script.includes("textContent"), "rendering must use textContent for catalogue values");
check(!script.includes("innerHTML"), "catalogue renderer must not inject innerHTML");
check(css.includes(":focus-visible"), "focus-visible styling is required");
check(css.includes(".edition-card[hidden] { display: none; }"), "card display must respect search/filter hidden state");
check(css.includes("prefers-reduced-motion"), "reduced-motion support is required");
check(hostingConfig.static?.directory === "dist", "Sites static directory must be dist");
check(/^appgprj_/.test(hostingConfig.project_id || ""), "Sites project_id is missing");

const combined = `${html}\n${css}\n${script}\n${rawCatalogue}`;
check(!/[A-Za-z]:[\\/]Users[\\/]/i.test(combined), "public source contains a user-home path");
check(!/\b(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}/.test(combined), "public source contains a credential-shaped token");
check(!/TODO|PLACEHOLDER_CONTENT|lorem ipsum/i.test(`${html}\n${script}`), "site contains unfinished placeholder text");

for (const path of ["index.html", "site.css", "site.js", "catalogue/editions.json"]) {
  const info = await stat(resolve(root, path));
  check(info.size > 0, `${path} is empty`);
}

check(gu199Delivery.files.length === 16 && gu199Delivery.files.every(x => x.matches), "Gujarati199 needs all sixteen mirror matches");
check(gu199Checks.frozen_sources_verified === 722 && gu199Checks.native_targets === 199 && gu199Checks.failures.length === 0, "Gujarati199 source inventory must match its scope");
check(gu199Checks.direct_fulltext_matches_download && gu199Checks.fulltext_unresolved_body_imports.length === 0 && gu199Delivery.files.some(x => x.sha256 === gu199Checks.direct_fulltext_sha256 && x.matches), "Historical Gujarati199 needs exact direct full-text source identity");

const dutchSourcePublication = JSON.parse(await read('evidence/DUTCH_PAIRED160_SOURCE_PUBLIC_20260926.json'));
const dutchPublication = JSON.parse(await read('evidence/DUTCH_READERS160_PUBLIC_20260927.json'));
// Checks of the 30 Sep card stay bound to the files they checked; the card is on the release of 30 Nov 2026 since that day.
const arabic = JSON.parse(await read('evidence/ARABIC_20260930_CATALOGUE_SNAPSHOT_20261130.json'));
const arabicLive = catalogue.editions.find(item => item.id === 'openlogic-ar');
if (['ar-openlogic-english-sync-20261130', 'ar-openlogic-english-errata-20261130'].includes(arabicLive.release_tag)) {
  // 30 Nov 2026: the day's second release (three older English errata, two displays re-set) has the same files and pages.
  // 30 Nov 2026: International and Machrek with the English changes of 30 Nov (PDF, cumulative LaTeX, sources);
  // the EPUBs and the Classical text were not rebuilt and stay offered, their groups saying so.
  const arSync = JSON.parse(await read(arabicLive.evidence.current_format_readback));
  check(arSync.files.length === 6 && arSync.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), 'Arabic sync release needs six anonymous release-file matches');
  check(arabicLive.ordered_downloads.map(item => item.format).join(',') === 'PDF,TEX,ZIP' && arabicLive.ordered_downloads.every(item => arSync.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), 'Arabic sync downloads must match the readback');
  check(arabicLive.readers[0].pages === 1177 && arabicLive.readers[0].source_units === 722, 'Arabic sync: 722 units in the International PDF');
  check(arabicLive.supplementary_downloads[1].downloads.filter(item => /^0[345]_/.test(item.name)).every(item => arSync.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), 'Arabic Machrek files must match the readback');
  check(arabicLive.supplementary_downloads.flatMap(group => group.downloads).filter(item => item.format === 'EPUB' && item.source_units === 722).length >= 3, 'Arabic sync keeps the three 722-unit EPUBs offered');
  check(arabicLive.public_source_checkpoint.commit === arSync.tag_commit && arabicLive.metadata_language === 'ar' && arabicLive.ui_labels.downloads === 'التنزيلات', 'Arabic sync: source checkpoint at the tag commit, localized labels');
}
if (arabicLive.release_tag === 'ar-openlogic-epubs-classical-20261201') {
  // 1 Dec 2026: all files of the three editions on the text of 30 Nov; the EPUBs and the Classical PDF are new, 00-05 unchanged.
  const ar1201 = JSON.parse(await read(arabicLive.evidence.current_format_readback));
  const inAr = item => ar1201.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes);
  check(ar1201.files.length === 15 && ar1201.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), 'Arabic release of 1 Dec needs fifteen anonymous release-file matches');
  check(arabicLive.ordered_downloads.map(item => item.format).join(',') === 'PDF,TEX,ZIP' && arabicLive.ordered_downloads.every(inAr), 'Arabic 1 Dec downloads must match the readback');
  check(arabicLive.readers[0].pages === 1177 && arabicLive.readers[0].source_units === 722, 'Arabic 1 Dec: 722 units in the International PDF');
  check(arabicLive.supplementary_downloads.slice(0, 3).flatMap(group => group.downloads).every(inAr), 'Arabic EPUB, Machrek and Classical files must match the readback');
  check(arabicLive.supplementary_downloads.slice(0, 3).flatMap(group => group.downloads).filter(item => item.format === 'EPUB' && item.source_units === 722).length === 3, 'Arabic 1 Dec: three 722-unit EPUBs');
  check(arabicLive.supplementary_downloads[2].downloads[0].pages === 1162, 'Arabic 1 Dec: the Classical PDF has 1162 pages');
  check(arabicLive.public_source_checkpoint.commit === ar1201.tag_commit && arabicLive.metadata_language === 'ar' && arabicLive.ui_labels.downloads === 'التنزيلات', 'Arabic 1 Dec: source checkpoint at the tag commit, localized labels');
}
const arPublic = JSON.parse(await read('evidence/ARABIC_COMPLETE_EPUB_PUBLIC_20260926.json'));
const arEpubSuccessor = JSON.parse(await read(arabic.evidence.epub_provenance_correction));
const arCorrectedEpub = JSON.parse(await read(arabic.evidence.corrected_epubs));
check(createHash('sha256').update(await read(arabic.evidence.manager_public_readback)).digest('hex') === arabic.evidence.manager_public_readback_sha256, 'Arabic public evidence hash must identify the exact published JSON bytes');
const arPackages = JSON.parse(await read(arabic.evidence.package_checks));
check(arabic.metadata_language === 'ar' && arabic.metadata_direction === 'rtl' && arabic.search_aliases.includes('Arabic'), 'Arabic native metadata must remain discoverable');
check(arabic.ui_labels.downloads === 'التنزيلات' && script.includes('edition.ui_labels?.downloads'), 'Arabic download-group accessibility names must be localized');
check(arabic.epub_version_doi === arCorrectedEpub.doi && arabic.epub_release_tag === arCorrectedEpub.release_tag, 'Arabic corrected EPUB lineage mismatch');
check(arCorrectedEpub.files.length === 14 && arCorrectedEpub.files.every(f => f.anonymous && f.matches) && arCorrectedEpub.checks.failures.length === 0 && arCorrectedEpub.visual.pass, 'Arabic corrected EPUB/source assets need fourteen mirror matches and resolved independent checks');
check(arCorrectedEpub.inventory.files === 100 && arCorrectedEpub.inventory.unchanged === 93 && arCorrectedEpub.source_package.manifest_members === 2493 && arCorrectedEpub.source_package.source_units_per_msa === 722, 'Arabic new EPUB source package and preserved100-file archive');
check(arPublic.anonymous && arPublic.files.length === 20 && arPublic.files.every(f => f.matches), 'Arabic full EPUB release needs ten exact assets on both mirrors');
const arFull = arabic.readers.filter(r => r.format === 'EPUB' && r.scope_kind === 'complete');
check(arFull.length === 3 && arFull.every(r => r.source_units === 722), 'Arabic requires three explicitly complete EPUB profiles');
check(arPackages.status === 'PASS' && arPackages.failures.length === 0 && Object.keys(arPackages.profiles).length === 3, 'Arabic independent package checks failed');
for (const r of arFull) {
  const q = arPackages.profiles[r.profile];
  check(q.source_units === 722 && q.cumulative_bodies_replayed === 722 && q.cold_replay_matches && q.cold_replay_sha256 === arPublic.files.find(f => f.name === r.name)?.sha256 && q.broken_internal_links.length === 0, `Arabic ${r.profile}: incomplete package proof`);
  if (r.profile !== 'classical') {
    const f = arCorrectedEpub.files.find(x => x.host === 'github' && x.name === r.name);
    const p = arCorrectedEpub.profiles.find(x => x.profile === r.profile);
    check(f?.sha256 === r.sha256 && f.bytes === r.bytes && f.url === r.url && r.mirror_doi === arCorrectedEpub.doi, 'Arabic corrected EPUB identity: '+r.profile);
    check(p?.source_units === 722 && p.spine_items === 812 && p.documents === 812 && p.unchanged_members === 816 && p.changed_members.join(',') === 'OEBPS/modern-reader-3-7-3.xhtml,OEBPS/package.opf,OEBPS/provenance.xhtml' && p.proof_trees_preserved === 6 && p.original_formula_objects_preserved === 73 && p.formula_objects_added === 1 && p.byte_identical_independent_rebuild, 'Arabic bounded correction and exact rebuild: '+r.profile);
    continue;
  }
  const successor = arEpubSuccessor.files.find(f => f.name === r.name);
  const profile = arEpubSuccessor.profiles.find(p => p.profile === r.profile);
  check(successor?.sha256 === r.sha256 && successor.bytes === r.bytes && successor.github.matches && successor.zenodo.matches && successor.github.url === r.url && r.mirror_doi === arEpubSuccessor.doi, 'Arabic successor mirror identity mismatch: '+r.profile);
  check(profile.archive_members === 819 && profile.unchanged_members === 817 && profile.changed_members.join(',') === 'OEBPS/package.opf,OEBPS/provenance.xhtml' && profile.body_and_mathml_changed === false, 'Arabic inherited body preservation not established: '+r.profile);
  check(arEpubSuccessor.source_replay.epub_replays.some(p => p.profile === r.profile && p.sha256 === r.sha256 && p.independent_in_memory_rebuild_matches && p.exact_expanded_source_match), 'Arabic exact source replay missing: '+r.profile);
}
const arCurrent = JSON.parse(await read('evidence/ARABIC_READERS_REVIEW_PUBLIC_20260927.json'));
const arRepair = JSON.parse(await read('evidence/AR_CLASSICAL_REPAIR_20260928.json'));
const arMsa = JSON.parse(await read(arabic.evidence.current_msa_pdf));
check(arMsa.files.length === 26 && arMsa.files.every(f => f.anonymous && f.matches) && arMsa.package_failures.length === 0 && arMsa.scope_failures.length === 0, 'Current MSA readers need exact bytes on both mirrors and passing source replay');
check(arMsa.packages.length === 2 && arMsa.packages.every(p => p.members_verified === 791 && p.effective_source_units_verified === 722) && arMsa.graphs.every(g => g.unique_unit_routes === 722 && g.exact_tex_bodies === 722 && g.partitions.join(',') === '642,80'), 'Each corrected MSA reader needs all722 exact bodies in its complete cumulative source and source ZIP');
check(arMsa.preview.default_preview === '00_OPENLOGIC_ar_R3_MSA_INTERNATIONAL.pdf' && arMsa.inventory.files === 100 && arMsa.inventory.unchanged_since_prior_readback, 'Current MSA archive needs the pertinent PDF preview and preserved inventory');
check(arMsa.visual.physical_pages_each.join(',') === '293,294' && !arMsa.full_linguistic_certification && !arMsa.epub_contains_these_corrections && arMsa.classical_reader_unchanged, 'Bounded visual check must not imply whole-corpus or EPUB revalidation');
check(arRepair.failures.length === 0 && arRepair.files.length === 5 && arRepair.files.every(a => a.anonymous && a.github.matches && a.zenodo.matches), 'Classical repair needs five exact anonymous mirror identities');
check(arRepair.source_package.members_rehashed === 1525 && arRepair.source_package.cumulative_byte_ranges_verified === 722 && arRepair.source_package.direct_tex_identical, 'Classical repair needs complete matching editable sources');
check(arRepair.public_file_count === 98 && arRepair.inherited_files_unchanged === 93 && arRepair.full_linguistic_certification === false, 'Preserve inherited access and bounded audit scope');
check(arCurrent.byte_and_source_package_status === 'PASS' && arCurrent.assets.length === 13 && arCurrent.assets.every(a => a.github.matches && a.zenodo.matches), 'Arabic current assets require exact anonymous mirror identities');
check(arCurrent.packages.length === 3 && arCurrent.packages.every(p => p.direct_tex_identical && p.exact_0001_0722_ids && !p.manifest_mismatches.length), 'Three complete matching PDF source packages required');
check(arabic.ordered_downloads.map(r => r.format).join(',') === 'PDF,TEX,ZIP', 'Arabic primary PDF must have its matching direct TEX and source ZIP immediately after it');
check(arabic.supplementary_downloads.length === 5 && arabic.supplementary_downloads[4].downloads.some(d => d.url.endsWith('ar-olp-0722-complete-dual-notation-r2-20260903')), 'Historical Arabic reader access must be retained');
for (const group of [arabic.ordered_downloads, arabic.supplementary_downloads[1].downloads.slice(0, 3), arabic.supplementary_downloads[2].downloads.slice(0, 3)]) {
  check(group.map(a => a.format).join(',') === 'PDF,TEX,ZIP', 'Each Arabic PDF needs its own source pair in order');
  for (const asset of group) check([...arMsa.files.filter(f => f.host === 'github'), ...arRepair.files].some(a => a.name === asset.name && a.sha256 === asset.sha256 && a.bytes === asset.bytes && (a.url || a.github.url) === asset.url), 'Arabic PDF/source identity mismatch');
}
check(arabic.readers.filter(r => r.format === 'PDF' && r.scope_kind === 'complete').length === 3, 'Three current complete Arabic PDF readers required');
check(arabic.reviewable_decisions === 1095 && arCurrent.review_index.rows === 1095 && arCurrent.review_index.unique_ids === 1095 && arabic.human_review_complete === false, 'Complete Arabic review directory must not imply human approval');
const arReviewRepair = JSON.parse(await read('evidence/ARABIC_REVIEW_CORRECTIONS_20260930.json'));
const arReadable = JSON.parse(await read('evidence/ARABIC_READABLE_REVIEW_20260930.json'));
check(arReadable.files.length === 14 && arReadable.files.every(f=>f.anonymous && f.matches) && arReadable.pages.length === 150 && arReadable.pages.every(f=>f.anonymous && f.matches), 'Arabic readable review needs both asset mirrors and all150 page identities');
check(arReadable.all_1095_rows_preserved && arReadable.all_split_card_payloads_preserved && arReadable.review_decisions === 1095 && arReadable.large_cards_preserved === 37 && arReadable.inherited_inventory_unchanged === 93 && arReadable.public_file_count === 100 && !arReadable.full_linguistic_certification, 'Arabic complete review preservation and bounded semantic claim');
const arFunctions = JSON.parse(await read('evidence/ARABIC_FUNCTION_REVIEW_20260930.json'));
check(arFunctions.files.length === 14 && arFunctions.files.every(f => f.anonymous && f.matches) && arFunctions.failures.length === 0, 'Arabic function review requires exact anonymous mirror readbacks');
check(arFunctions.all_1095_ids_preserved && arFunctions.review_decisions === 1095 && arFunctions.changed_decisions.length === 3 && arFunctions.unchanged_decisions === 1092 && arFunctions.inherited_inventory_unchanged === 93 && arFunctions.public_file_count === 100, 'Arabic function review must preserve prior decisions and inherited inventory');
check(arFunctions.source_files.length === 3 && arFunctions.source_files.every(f => f.matches && f.normalized_snapshot_equal) && arFunctions.canon_sample.physical_pages_viewed.join(',') === '69,361,703' && !arFunctions.full_linguistic_certification && arFunctions.translation_body_edits === 0, 'Arabic bounded source/canon evidence and unchanged reader scope');
const arContext = JSON.parse(await read('evidence/ARABIC_CONTEXT_PROOF_REVIEW_20260930.json'));
check(arabic.version_doi === arCorrectedEpub.doi && arabic.pdf_version_doi === arMsa.doi && arabic.release_tag === arMsa.release_tag && arabic.review_release_tag === arMsa.release_tag && arabic.previous_context_review_release_tag === arContext.release_tag && arabic.previous_function_review_release_tag === arFunctions.release_tag && arabic.previous_readable_review_release_tag === arReadable.release_tag, 'Arabic current and historical review identities');
check(arContext.files.length === 14 && arContext.files.every(f=>f.anonymous && f.matches) && arContext.failures.length === 0, 'Arabic context/proof review requires both anonymous asset mirrors');
check(arContext.all_1095_ids_preserved && arContext.all_original_occurrences_preserved && arContext.changed_decisions.length === 8 && arContext.unchanged_decisions === 1087 && arContext.recorded_locations_checked === 90, 'Arabic bounded review scope and occurrence preservation');
check(arContext.package_files_checked === 828 && arContext.package_crc_passed && arContext.inherited_inventory_unchanged === 93 && arContext.public_file_count === 100, 'Arabic source package and inherited access');
check(arContext.source_prose_corrections === 2 && arContext.source_inverse_reconstruction_passed && arContext.new_pdf_epub_builds === 0 && !arContext.full_linguistic_certification, 'Arabic public source repair is not a new reader build');
check(arabic.supplementary_downloads[3].note.includes('تضم نسختا PDF وEPUB المعياريتان الآن') && arabic.evidence.context_proof_review === 'evidence/ARABIC_CONTEXT_PROOF_REVIEW_20260930.json', 'Current corrected PDF and EPUB status must be reader-facing');
check(arReviewRepair.failures.length === 0 && arReviewRepair.files.length === 7 && arReviewRepair.pinned_source_inputs.length === 44 && arReviewRepair.pinned_source_inputs.every(p => p.anonymous && p.matches), 'Arabic review correction needs exact public assets and pinned source inputs');
check(arabic.previous_review_release_tag === arReviewRepair.release_tag && arReviewRepair.review_decisions === 1095 && arReviewRepair.corrected_explanations === 5 && arReviewRepair.full_linguistic_certification === false, 'Arabic review correction scope must remain explicit');
for (const item of arabic.supplementary_downloads[3].downloads.filter(x => x.name)) check(arMsa.files.some(f => f.host === 'github' && f.name === item.name && f.url === item.url && f.bytes === item.bytes && f.sha256 === item.sha256), 'Arabic corrected review download identity mismatch');
check(arabic.supplementary_downloads[3].downloads.some(d => d.url.endsWith('/SOL6_CORRECTIONS_AR.md')) && arabic.supplementary_downloads[4].downloads.some(d => d.url === arReviewRepair.historical_release), 'Arabic corrected explanations and historical review access both required');

check(arabic.status.includes('classical-fixed-name-repair-verified') && !arabic.status.includes('classical-pdf-rendering-correction-required') && arRepair.inspection.pdf_pages.join(',') === '33,404,1044', 'Repaired classical listing requires inspected pages');
check(arabic.pdf_version_doi === arMsa.doi && arabic.classical_pdf_version_doi === arRepair.doi && arabic.supplementary_downloads[2].downloads.slice(0, 3).every(asset => arRepair.files.some(f => f.name === asset.name && f.sha256 === asset.sha256 && f.github.url === asset.url)), 'Current MSA and classical PDF source pairs must retain their distinct verified lineages');
check(arabic.evidence.manager_public_readback === arabic.evidence.current_msa_pdf && arabic.evidence.epub_provenance_correction, 'Arabic card evidence must expose current PDFs and preserve EPUB evidence');
check(arEpubSuccessor.files.length === 4 && arEpubSuccessor.source_replay.manifest_members_verified === 2485 && arEpubSuccessor.source_replay.matching_direct_source_assets.length === 6, 'Arabic EPUB successor needs four exact changed assets and complete editable sources');
check(arabic.epub_source_text_date === '2026-09-30' && arabic.classical_epub_source_text_date === '2026-09-25' && arCorrectedEpub.full_linguistic_certification === false && arabic.epub_coverage_note.includes('إعادة فحص'), 'Arabic EPUB status must distinguish source dates and unfinished semantic review');
check(!JSON.stringify(arabic.supplementary_downloads).includes('٢٩٧ ميغابايت'), 'Arabic source ZIP must not retain the obsolete 297 MB label');
check(arabic.limitations.slice(0, 5).some(text => text.includes('GPT-6 Sol') && text.includes('GPT-6.1 Sol') && text.includes('Ultra')), 'Rendered Arabic limitations must attribute EPUB conversion and provenance correction separately');
check(arabic.supplementary_downloads[4].downloads.some(d => d.url.endsWith(arPublic.release_tag)), 'Previous Arabic EPUB lineage must remain available');
check(arabic.readers.filter(r => r.scope_kind === 'chapter').length === 2 && arabic.readers.filter(r => r.scope_kind === 'historical' && r.format === 'PDF').length === 3, 'Preserve previous PDF identities and chapter samples');
check(arabic.readers.some(r => r.scope_kind === 'historical' && r.profile === 'classical' && r.known_rendering_issue === 'OLI-AR-CLASSICAL-LEN-RTL-20260927') && arabic.supplementary_downloads[4].downloads.some(d => d.url.endsWith('ar-olp-0722-classical-eastern-rtl-complete-20260926')), 'Historical defective classical release must remain accessible and identified');
const dutchCurrent = JSON.parse(await read('evidence/DUTCH_READERS192_PUBLIC_20260927.json'));
const ownership = JSON.parse(await read('catalogue/ownership.json'));
checkPublicRecord(ownership);
check(JSON.stringify(ownership) === JSON.stringify(editionRouting(catalogue)), 'Public edition routing must derive from the current catalogue without private chat identities or stale coverage');
check(dutchCurrent.package_checks.failures.length === 0 && dutchCurrent.package_checks.assets.length === 10, 'Dutch192 requires all ten exact package assets');
check(dutchCurrent.github.files.length === 10 && dutchCurrent.zenodo.files.length === 10 && [...dutchCurrent.github.files, ...dutchCurrent.zenodo.files].every(x => x.matches), 'Dutch192 needs ten anonymous matches on both mirrors');
check(dutchCurrent.html.length === 2 && dutchCurrent.html.every(x => x.matches && x.ordered_anchors === 192), 'Dutch192 needs two ordered 192-unit online readers');
check(dutchCurrent.package_checks.assets.filter(x => x.aligned_target_units_verified === 192 && x.direct_tex_identical).length === 2, 'Dutch192 direct LaTeX and paired source archives must match');
check(dutchCurrent.full_linguistic_certification === false && dutchCurrent.review_log.entries === 643, 'Dutch192 review ledger is not linguistic certification');
// Since v2026-12-22.1 (22 Dec 2026): everyday Dutch 366 units with three textbooks, academic Dutch 318 units, PDF, EPUB and HTML made from the locale layout at 7e5e3e66.
for (const [id, units, files] of [['openlogic-nl-standard', 318, ['open-logic-complete-nl.pdf', 'open-logic-complete-nl.epub', 'open-logic-complete-html-nl.zip']],
    ['openlogic-nl-gewone-mensentaal', 366, ['open-logic-complete-nl-gewoon.pdf', 'slc-screen-nl-gewoon.pdf', 'ic-screen-nl-gewoon.pdf', 'il-screen-nl-gewoon.pdf',
      'open-logic-complete-nl-gewoon.epub', 'open-logic-complete-html-nl-gewoon.zip', 'slc-nl-gewoon.epub', 'slc-html-nl-gewoon.zip', 'ic-nl-gewoon.epub', 'ic-html-nl-gewoon.zip', 'il-nl-gewoon.epub', 'il-html-nl-gewoon.zip']]]) {
  const edition = catalogue.editions.find(item => item.id === id);
  check(edition.source_units_translated === units && edition.standalone_reader_units === units, `${id}: published reader scope must remain ${units}/722`);
  const route = ownership.editions.find(item=>item.id===id);
  check(route?.repository === edition.repository && route.release === edition.release, `${id}: public routing lineage must match the edition catalogue`);
  check(route?.source_units_translated === units && route.standalone_reader_units === units, `${id}: public routing must retain the actual partial reader coverage`);
  const receipt = JSON.parse(await read(edition.evidence.current_format_readback));
  check(edition.release === receipt.release && edition.source_revision === receipt.source_revision, `${id}: public lineage mismatch`);
  for (const name of files) {
    const asset = edition.ordered_downloads.find(item => item.name === name);
    check(asset && receipt.assets.some(item => item.name === name && item.sha256 === asset.sha256 && item.bytes === asset.bytes), `${id}: ${name} must match its readback`);
  }
  check(edition.ordered_downloads[0].source_units === units && edition.ordered_downloads[0].scope_kind === 'partial' && edition.status.includes('partial'), `${id}: no complete-reader claim permitted`);
  check(edition.limitations[0].startsWith(`${units} van 722`), `${id}: partial scope must remain explicit`);
  check(edition.search_aliases?.includes('Dutch') && edition.search_aliases?.includes('Nederlands'), `${id}: native and English names required`);
  check(edition.metadata_language === 'nl-NL', `${id}: Dutch metadata language required`);
}
check(dutchSourcePublication.github.anonymous_repository_files_verified === 933 && dutchSourcePublication.zenodo.files.length === 6 && dutchSourcePublication.zenodo.inherited_files_metadata_verified === 12, 'Historical Dutch source-publication receipt must remain intact');
check(dutchPublication.github.repository_files_verified === 44 && dutchPublication.github.assets.length === 8 && dutchPublication.zenodo.inherited_files_verified === 18, 'Dutch reader source and preservation evidence missing');
check(dutchPublication.html_compatibility.public_readback.length === 45 && dutchPublication.html_compatibility.qa.files.length === 4 && dutchPublication.html_compatibility.qa.files.every(item => item.text_identical && item.anchors_identical), 'Dutch HTML compatibility must preserve text, anchors and deployed bytes');
check(dutchPublication.github.public_readback.length === 8 && dutchPublication.zenodo.public_readback.length === 8 && dutchPublication.pages.public_readback.length === 42, 'Dutch reader release needs both mirrors and all deployed web files');
check([...dutchPublication.github.public_readback, ...dutchPublication.zenodo.public_readback, ...dutchPublication.pages.public_readback].every(item => item.anonymous && item.matches), 'Dutch public-byte check failed');

check(psV070.files.length === 12 && psV070.files.every(f => f.matches), "Pashto six assets must match on both mirrors");
check(psV070.package_checks.snapshots.source393.target_units_verified === 393 && psV070.package_checks.snapshots.release.target_units_verified === 362, "Pashto source scopes distinct");
check(psV070.package_checks.direct_tex.unit_ids === 321 && psV070.package_checks.epub.unit_ids === 321 && psV070.package_checks.epub.broken_internal_links.length === 0, "Pashto TEX and EPUB321 evidence");
check(psEdition.previous_v070_release_snapshot.limitations[0].includes("!A") && psEdition.metadata_direction === "rtl", "Historical Pashto warning must remain preserved");
check(psEdition.release_tag === psV071.release_tag && psEdition.status.includes("formula-repair-verified") && !psEdition.status.includes("formula-correction-required"), "Current Pashto card must link the verified corrected release");
check(psV071.files.length === 12 && psV071.files.every(f=>f.matches) && psV071.failures.length === 0, "Corrected Pashto assets need twelve anonymous byte matches");
check(psV071.source_package.frozen_matches_current === 722 && psV071.source_package.target_matches_current === 405 && psV071.source_package.direct_tex_matches && psV071.source_package.unit_ids === 321, "Pashto release source and cumulative reader scope must agree");
check(psV071.epub.unit_anchors === 321 && psV071.epub.exact_0001_0321 && psV071.epub.literal_metavariables_in_presentation.length === 0 && psV071.epub.broken_internal_links.length === 0, "Corrected Pashto EPUB needs complete scope and no literal metavariables");
check(psV071.source_checkpoint.public_files.length === 13 && psV071.source_checkpoint.public_files.every(f=>f.matches) && psV071.source_checkpoint.paired_files.length === 7 && psV071.source_checkpoint.paired_files.every(f=>f.matches), "Pashto481 new-source checkpoint needs bounded public/source identity evidence");
check(psV071.visual_sample.physical_pdf_pages.join(',') === '413,414' && psV071.visual_sample.literal_metavariables_absent && psV071.full_linguistic_certification === false, "Pashto repair closure must retain limited visual/linguistic scope");
check(/\.coverage-row strong\s*\{[^}]*direction:\s*ltr;[^}]*unicode-bidi:\s*isolate;/.test(css), "Coverage fractions must not reverse numerator and denominator in RTL cards");
check(psV070.formula_defect.visually_inspected_pdf_pages.join(",") === "413,414" && psV070.formula_defect.epub_presentation_candidates.length > 0, "Pashto warning needs rendered evidence");
for (const [id, tag, label] of [["openlogic-es", "es", "Lector completo"], ["openlogic-pt-br", "pt-BR", "Leitor completo"]]) {
  const edition = catalogue.editions.find(item => item.id === id);
  check(edition.metadata_language === tag && edition.status_label === `${label} · 722/722`, `${id}: localized complete-reader badge required`);
  check(edition.ui_labels?.evidence && edition.source_coverage_label && edition.epub_coverage_note?.includes("722/722"), `${id}: publication, coverage and format labels must remain explicit`);
  check(edition.status.includes("audit-needed") && edition.limitations.some(text => /canon|cânone/.test(text)), `${id}: reader inclusion must not erase review limitations`);
}
check(script.includes("evidence.public_reader_delivery || evidence.local_reader_closure"), "Current public-reader delivery must precede historical local-only evidence");
// Keep the secondary README entry points consistent with the live catalogue.
const currentReadme = await read("README.md");
const pnbReadmeRow = currentReadme.split("\n").find(line => line.startsWith("| Punjabi (Pakistan, Shahmukhi) |"));
check(pnbReadmeRow?.includes(`| ${punjabi.source_units_translated} | ${punjabi.standalone_reader_units} |`), "Punjabi README must distinguish the current rechecked source from the released reader");
check(pnbReadmeRow?.includes(punjabi.release) && pnbReadmeRow.includes(punjabi.public_source_checkpoint_commit), "Punjabi README must link current release and public source checkpoint");
check(!currentReadme.includes("The current [Punjabi 70-unit replay]") && pnbReadmeRow?.includes(`| ${punjabi.source_units_translated} |`), "Superseded Punjabi structural evidence must not replace current accepted source coverage");
const guReadmeRow = currentReadme.split("\n").find(line => line.startsWith("| ગુજરાતી |"));
const currentGu = catalogue.editions.find(item => item.id === "openlogic-gu-gujr-in");
check(guReadmeRow?.includes(`| ${currentGu.source_units_translated} | ${currentGu.standalone_reader_units} |`), "Gujarati README must use the current reader scope");
check(currentGu.ordered_downloads.filter(item => ["PDF", "EPUB"].includes(item.format) || item.role === "complete-cumulative-full-text").every(item => guReadmeRow?.includes(item.url)), "Gujarati README must use the published current reader/direct-source links");
for (const edition of catalogue.editions) {
  const row=currentReadme.split('\n').find(line=>line.startsWith(`| ${edition.name} |`));
  const n=value=>Number.isSafeInteger(value)&&value>=0?String(value):'—';
  check(row?.includes(`| ${n(edition.source_units_translated)} | ${n(edition.standalone_reader_units)} | ${n(edition.epub_reader_units)} |`), edition.id+": README source, reader and EPUB scope must equal the catalogue, with missing counts explicitly unknown");
}
check(currentReadme.includes("https://kokunoyumeto.github.io/OpenLogic-te-Telu-IN/review/") && !currentReadme.includes("పూర్తి నిర్ణయాల తెలుగు సమీక్షా వివరణలు ఇంకా సిద్ధమవుతున్నాయి") && !currentReadme.includes("రెండు నమ్మకస్థాయి అసంగతతల సవరణ ఇంకా అవసరం"), "Telugu README must link the completed native review and retire resolved findings");
check(ps500.status.includes(`partial-source-${ps500.source_units_translated}/722`), "Pashto source status tag must agree with its verified count");
const currentFormats = JSON.parse(await read("evidence/CURRENT_JV_GU_FORMATS_20261113.json"));
function assetRecords(value) {
  if(Array.isArray(value))return value.flatMap(assetRecords);
  if(value && typeof value==='object')return [...(value.url && value.sha256 && value.bytes ? [value] : []),...Object.values(value).flatMap(assetRecords)];
  return [];
}
const retainedFormatAssets=assetRecords(catalogue.editions.filter(e=>['openlogic-jv-latn-id','openlogic-gu-gujr-in'].includes(e.id)));
for(const file of currentFormats.files)check(file.matches && file.anonymous && retainedFormatAssets.some(asset=>asset.url===file.url && asset.bytes===file.bytes && asset.sha256===file.sha256), 'Earlier Javanese/Gujarati anonymous reader-byte evidence must retain a matching download');
for (const id of ["openlogic-jv-latn-id", "openlogic-gu-gujr-in"]) {
  const edition = catalogue.editions.find(item => item.id === id);
  // The EPUB is a current download when the selected release's verified manifest has one; otherwise the full EPUB of an
  // earlier release must remain offered among the supplementary downloads (Javanese v0.4.1, 30 Nov 2026).
  const selected = edition.products?.find(item => item.tag === edition.release_tag);
  const currentEpub = !selected || selected.assets.some(item => item.format === "EPUB");
  const earlierFullEpub = (edition.supplementary_downloads || []).flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722);
  // Gujarati v1.5.0 (6 Dec 2026) is the Open Logic 26.12 locale release: PDF and repository ZIP; the direct complete LaTeX and the
  // full EPUB of v1.4.1 stay offered as a supplementary group.
  const locale2612 = (id === "openlogic-gu-gujr-in" && edition.release_tag === "full-edition-v1.5.0") || (id === "openlogic-jv-latn-id" && edition.release_tag === "v0.5.0");
  const locale0c87 = edition.release_tag === "v2026-12-21";
  const locale0c87Tb7 = edition.layout === "openlogic-locale-0c87d6b9" && edition.release_tag !== "v2026-12-21";
  const earlierFormats = (edition.supplementary_downloads || []).flatMap(group => group.downloads);
  check(edition.ordered_downloads.map(x=>x.format).join(",") === (locale0c87Tb7 ? "PDF,PDF,PDF,PDF,PDF,PDF,PDF,PDF" : locale0c87 ? "PDF,PDF,ZIP" : locale2612 ? "PDF,ZIP" : currentEpub ? "PDF,TEX,ZIP,EPUB" : "PDF,TEX,ZIP") && (!(locale2612 || locale0c87 || locale0c87Tb7) || earlierFormats.some(item => item.format === "TEX")), id + ": complete format order");
  check(edition.epub_reader_units === 722 && !edition.status.includes("full-epub-pending") && (currentEpub || earlierFullEpub), id + ": full EPUB availability");
}
const textbooks = JSON.parse(await read("catalogue/textbooks.json"));
// Historical v1.0.0 checks stay bound to the files they checked; the card is on v1.1.0 since 30 Nov 2026.
const pashtoComplete = JSON.parse(await read("evidence/PASHTO_V100_CATALOGUE_SNAPSHOT_20261130.json"));
const pashtoLive = catalogue.editions.find(item => item.id === "openlogic-ps-arab-pk");
if (["v1.1.0", "v1.1.1"].includes(pashtoLive.release_tag)) {
  // 30 Nov 2026: the day's second release (the six older English errata) has the same files, pages and links.
  // 30 Nov 2026: v1.1.0 carries the English changes of 30 Nov in the PDF, its LaTeX and the source ZIP; the EPUB was
  // not rebuilt, so v1.0.0's stays offered as the earlier text.
  const ps110 = JSON.parse(await read(pashtoLive.evidence.current_format_readback));
  check(ps110.files.length === 4 && ps110.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Pashto v1.1.0 needs four anonymous release-file matches");
  check(pashtoLive.ordered_downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP" && pashtoLive.ordered_downloads.every(item => ps110.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Pashto v1.1.0 downloads must match the readback");
  check(pashtoLive.readers[0].pages === 910 && pashtoLive.standalone_reader_units === 722 && pashtoLive.source_units_translated === 722, "Pashto v1.1.0: 722 units in the PDF");
  check(pashtoLive.supplementary_downloads.flatMap(group => group.downloads).some(item => item.format === "EPUB" && item.source_units === 722 && item.url.includes("/v1.0.0/")), "Pashto v1.1.0 keeps v1.0.0's 722-unit EPUB offered");
  check(pashtoLive.public_source_checkpoint.commit === ps110.tag_commit && pashtoLive.metadata_language === "ps-Arab-PK", "Pashto v1.1.0: source checkpoint at the tag commit");
}
if (pashtoLive.release_tag === "v1.1.2") {
  // 30 Nov 2026: v1.1.2 adds the EPUB with the text of v1.1.1; the PDF and its LaTeX are v1.1.1's.
  const ps112 = JSON.parse(await read(pashtoLive.evidence.current_format_readback));
  check(ps112.files.length === 5 && ps112.files.every(file => file.anonymous && file.matches && file.zip_crc_ok !== false), "Pashto v1.1.2 needs five anonymous release-file matches");
  check(pashtoLive.ordered_downloads.map(item => item.format).join(",") === "PDF,TEX,ZIP,EPUB" && pashtoLive.ordered_downloads.every(item => ps112.files.some(file => file.url === item.url && file.sha256 === item.sha256 && file.bytes === item.bytes)), "Pashto v1.1.2 downloads must match the readback");
  check(pashtoLive.readers[0].pages === 910 && pashtoLive.standalone_reader_units === 722 && pashtoLive.source_units_translated === 722 && pashtoLive.epub_reader_units === 722, "Pashto v1.1.2: 722 units in the PDF and the EPUB");
  check(pashtoLive.public_source_checkpoint.commit === ps112.tag_commit && pashtoLive.metadata_language === "ps-Arab-PK", "Pashto v1.1.2: source checkpoint at the tag commit");
}
check(pashtoComplete.release_tag === "v1.0.0" && pashtoComplete.standalone_reader_units === 722 && pashtoComplete.source_units_translated === 722, "Current Pashto catalogue retains complete reader scope");
for (const item of pashtoComplete.ordered_downloads) check(currentLinkBytes.files.some(f=>f.url===item.url && f.sha256===item.sha256 && f.bytes===item.bytes && f.matches && f.anonymous), "Current Pashto download must match its anonymous receipt");
check(textbooks.textbooks.length === 4 && textbooks.textbooks.every(t=>t.pdf.pages>0 && t.pdf.bytes>0 && /^[a-f0-9]{64}$/.test(t.pdf.sha256)), "Four pinned textbook PDF records required");
const marathiTextbook = textbooks.textbooks.find(item => item.language_tag === "mr-Deva-IN");
const marathiTextbookSelection = JSON.parse(await read("catalogue/textbook-selection.json")).mr;
const marathiSLCRelease = "slc-2026-11-14";
const marathiSLCR2 = "slc-2026-11-14-sync-r2";
const marathiPublication = marathiTextbook.release_manifest;
check([marathiSLCRelease, marathiSLCR2].includes(marathiTextbookSelection?.release_tag)
  || (marathiPublication?.commit === marathiTextbook.ref && marathiPublication.reader_units > 0
    && marathiPublication.source_units >= marathiPublication.reader_units
    && /^[0-9a-f]{64}$/.test(marathiPublication.sha256)
    && marathiPublication.url === marathiTextbook.repository + "/releases/download/" + marathiTextbookSelection?.release_tag + "/release.json"),
  "Selected Marathi textbook must have a verified public release and a matching source commit");
check(marathiTextbook.release_tag === marathiTextbookSelection?.release_tag
  && marathiTextbook.ref === marathiTextbookSelection?.ref
  && marathiTextbook.path === marathiTextbookSelection?.path,
  "Marathi textbook catalogue must match its selected tag, source commit and course path");
if (marathiTextbookSelection?.release_tag === marathiSLCR2 || marathiTextbook.release_tag === marathiSLCR2) {
  const receiptPath = "evidence/MARATHI_T15_SLC_R2_PUBLIC_READBACK_20261114.json";
  const marathiTextbookBytes = await read(receiptPath).then(JSON.parse, error => {
    if (error.code === "ENOENT") return null;
    throw error;
  });
  check(marathiTextbookBytes !== null, "Marathi SLC r2 requires its exact anonymous public receipt");
  if (marathiTextbookBytes) {
    check(marathiTextbookBytes.mode === "public" && marathiTextbookBytes.tag === marathiSLCR2
      && marathiTextbookBytes.release === `${marathiTextbook.repository}/releases/tag/${marathiSLCR2}`
      && marathiTextbook.release === marathiTextbookBytes.release && marathiTextbook.state === "published"
      && /^[0-9a-f]{40}$/.test(marathiTextbookBytes.commit) && marathiTextbook.ref === marathiTextbookBytes.commit
      && marathiTextbookBytes.upstream_revision === marathiUpstream && marathiTextbook.olp_commit === marathiUpstream
      && marathiTextbook.slc_commit === marathiTextbookBytes.scope.english_slc_commit,
      "Marathi SLC r2 requires its separate release tag, source commit and pins");
    check(marathiTextbook.pdf.pages === 451 && marathiTextbookBytes.scope.pdf_pages === 451
      && marathiTextbookBytes.scope.source_units === 176
      && marathiTextbook.engine === "XeLaTeX" && marathiTextbookBytes.scope.engine === marathiTextbook.engine,
      "Marathi SLC r2 preserves the 176-unit, 451-page XeLaTeX reader");
    check(namesMatch(marathiTextbookBytes.assets, ["slc-screen-mr.pdf", "slc-screen-mr.tex", "slc-source-mr.zip", "SHA256SUMS.txt"])
      && [marathiTextbook.pdf, marathiTextbook.single_file_latex, marathiTextbook.source_zip]
        .every(file => matchesMarathiAsset(marathiTextbookBytes.assets, file)),
      "Marathi SLC r2 textbook downloads must match the anonymous release receipt");
    check([marathiTextbook.manifest, marathiTextbook.edition_metadata].every(file =>
      marathiTextbookBytes.tagged_source_metadata.some(asset => asset.url === file.url && asset.sha256 === file.sha256)),
      "Marathi SLC r2 manifest and edition metadata must match the verified tag commit");
    check(marathiTextbookBytes.citation_check?.split_citation_links === 0
      && marathiTextbookBytes.citation_check?.pdf_sha256 === marathiTextbook.pdf.sha256,
      "Marathi SLC r2 requires zero split citation links on the exact public PDF");
  }
}
check(html.includes('id="textbooks"') && currentReadme.includes('<!-- textbooks:begin -->'), "Textbooks need visible separate entry points");
const dec21LocaleReadback = JSON.parse(await read("evidence/OLP_0C87D6B9_LOCALE_20261221_READBACK.json"));
check(dec21LocaleReadback.mode === "public" && dec21LocaleReadback.files.length === 68 && dec21LocaleReadback.files.every(f => f.anonymous && f.matches), "Dec 21 0c87d6b9 locale releases require 68 anonymous public matches");
const tb7Readback = JSON.parse(await read("evidence/OLP_0C87D6B9_TB7_20261221_READBACK.json"));
check(tb7Readback.mode === "public" && tb7Readback.files.length >= 261 && tb7Readback.files.every(f => f.anonymous && f.matches), "Dec 21 0c87d6b9 seven-book locale releases require verified anonymous public matches");
for (const id of [
  "openlogic-fr", "openlogic-ar", "openlogic-es",
  "openlogic-fa-ir", "openlogic-hi", "openlogic-id",
  "openlogic-pnb-arab-pk", "openlogic-ps-arab-pk", "openlogic-ta-taml-in",
  "openlogic-te-telu-in", "openlogic-tr", "openlogic-zh-hans-cn"
]) {
  const rb = tb7Readback.editions?.[id] ? tb7Readback : dec21LocaleReadback;
  const tag = rb.editions?.[id]?.tag;
  const ed = catalogue.editions.find(item => item.id === id);
  check(tag && ed?.release_tag === tag && ed.layout === "openlogic-locale-0c87d6b9", `${id}: must point to ${tag} (0c87d6b9)`);
  for (const asset of ed.ordered_downloads || []) {
    check(rb.files.some(f => f.url === asset.url && f.bytes === asset.bytes && f.sha256 === asset.sha256 && f.anonymous && f.matches), `${id}: ${asset.name} needs verified anonymous Dec 21 readback`);
  }
}
const enTextbooksReadback = JSON.parse(await read("evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261221_READBACK.json"));
check(enTextbooksReadback.mode === "public" && enTextbooksReadback.files.length === 30 && enTextbooksReadback.files.every(f => f.anonymous && f.matches), "English HTML/EPUB textbooks release requires 30 anonymous public matches");
const codex4Readback = JSON.parse(await read("evidence/OLP_0C87D6B9_CODEX4_20261221_READBACK.json"));
check(codex4Readback.mode === "public" && codex4Readback.files.length === 31 && codex4Readback.files.every(f => f.anonymous && f.matches), "Dec 21 bn/gu/jv/mr 0c87d6b9 releases require 31 anonymous public matches");
for (const [id, lang] of [["openlogic-bn-beng-in","bn"],["openlogic-gu-gujr-in","gu"],["openlogic-jv-latn-id","jv"],["openlogic-mr-deva-in","mr"]]) {
  const ed = catalogue.editions.find(item => item.id === id);
  if (tb7Readback.editions?.[id]) {
    const tag = tb7Readback.editions[id].tag;
    check(ed?.release_tag === tag && ed.layout === "openlogic-locale-0c87d6b9", `${id}: must point to ${tag} (0c87d6b9)`);
    for (const asset of ed.ordered_downloads || []) {
      check(tb7Readback.files.some(f => f.edition === id && f.url === asset.url && f.bytes === asset.bytes && f.sha256 === asset.sha256 && f.anonymous && f.matches), `${id}: ${asset.name} needs verified anonymous readback`);
    }
  } else {
    check(ed?.release_tag === "v2026-12-21" && ed.layout === "openlogic-locale-0c87d6b9", `${id}: must point to v2026-12-21 (0c87d6b9)`);
    for (const asset of ed.ordered_downloads || []) {
      check(codex4Readback.files.some(f => f.edition === lang && f.url === asset.url && f.bytes === asset.bytes && f.sha256 === asset.sha256 && f.anonymous && f.matches), `${id}: ${asset.name} needs verified anonymous Dec 21 readback`);
    }
  }
}
const enTextbooks22Readback = JSON.parse(await read("evidence/ENGLISH_TEXTBOOKS_HTML_EPUB_20261222_READBACK.json"));
check(enTextbooks22Readback.mode === "public" && enTextbooks22Readback.release_tag === "english-textbooks-html-epub-2026-12-22.5" && enTextbooks22Readback.files.length === 16 && enTextbooks22Readback.files.every(f => f.anonymous && f.matches), "Dec 22.5 English HTML/EPUB textbooks release requires 16 anonymous public matches");
check(currentReadme.includes("english-textbooks-html-epub-2026-12-22.5") && currentReadme.includes("STATUS.md"), "README must link centralized STATUS.md and current public English HTML/EPUB textbooks release");
const zenodoLinkOrDoi = /(?:zenodo\.org|10\.5281\/zenodo\.)/i;
const forbiddenCatalogueKey = /^(?:version_doi|concept_doi|previous_version_doi|current_resolved_version_doi|review_version_doi|pdf_version_doi|epub_version_doi|classical_pdf_version_doi|mirror_doi|doi_history|historical_doi_label|zenodo_status|zenodo_reader_units|zenodo_current_scope|latest_zenodo_record|zenodo_record|previous_zenodo_record)$/i;
function findForbiddenKeys(value, path = "") {
  const hits = [];
  if (Array.isArray(value)) value.forEach((item, i) => hits.push(...findForbiddenKeys(item, `${path}[${i}]`)));
  else if (value && typeof value === "object") {
    for (const [key, item] of Object.entries(value)) {
      const next = path ? `${path}.${key}` : key;
      if (forbiddenCatalogueKey.test(key)) hits.push(next);
      hits.push(...findForbiddenKeys(item, next));
    }
  }
  return hits;
}
for (const pubPath of [
  "index.html",
  "index.ps.html",
  "README.md",
  "MAINTAINING.md",
  "catalogue/editions.json",
  "catalogue/ownership.json",
  "catalogue/release-selection.json",
  "catalogue/catalogue-metadata.json",
  "catalogue/candidate-editions.json"
]) {
  const txt = await read(pubPath);
  check(!zenodoLinkOrDoi.test(txt), `${pubPath}: dead Zenodo link or DOI must be absent`);
}
for (const catPath of ["catalogue/editions.json", "catalogue/ownership.json", "catalogue/release-selection.json"]) {
  const obj = JSON.parse(await read(catPath));
  const badKeys = findForbiddenKeys(obj);
  check(badKeys.length === 0, `${catPath}: forbidden Zenodo/DOI keys present (${badKeys.slice(0, 5).join(", ")})`);
}
const evidenceEntries = await readdir(resolve(root, "evidence"));
for (const name of evidenceEntries) {
  if (name.endsWith(".html")) {
    const txt = await read(`evidence/${name}`);
    check(!zenodoLinkOrDoi.test(txt), `evidence/${name}: dead Zenodo link or DOI must be absent`);
  } else if (name.endsWith(".json")) {
    const txt = await read(`evidence/${name}`);
    check(!/https?:\/\/(?:(?:www\.)?zenodo\.org|doi\.org\/10\.5281\/zenodo\.)/i.test(txt), `evidence/${name}: dead Zenodo URL link must be absent`);
  }
}
const result = {
  status: failures.length ? "FAIL" : "PASS",
  failures,
  editions: catalogue.editions.length,
  standalone_722_readers: catalogue.editions.filter(item => item.standalone_reader_units === 722).length,
  source_722_editions: catalogue.editions.filter(item => item.source_units_translated === 722).length
};
console.log(JSON.stringify(result));
if (failures.length) process.exit(1);
