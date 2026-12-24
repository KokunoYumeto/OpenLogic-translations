import { applyInterfaceLocale, initialInterfaceLocale, interfaceText } from "./interface-locales.js?v=20260930-ps";

const TOTAL_UNITS = 722;

const nativeNames = {
  "en": "English",
  "fr": "Français",
  "nl": "Nederlands",
  "nl-x-gewoon": "Nederlands — alledaags",
  "ar": "العربية",
  "fa-IR": "فارسی",
  "hi-Deva-IN": "हिन्दी",
  "uk": "Українська",
  "pa-Guru-IN": "ਪੰਜਾਬੀ",
  "ur": "اردو",
  "hi-x-bolchal": "बोलचाल की हिंदी",
  "id-Latn-ID": "Bahasa Indonesia",
  "zh-Hans-CN": "简体中文",
  "tr": "Türkçe",
  "es": "Español",
  "pt-BR": "Português do Brasil",
  "art-x-interturkic": "Inter-Turkic",
  "isv": "Medžuslovjansky",
  "art-x-interfarsi": "Inter-Farsi",
  "art-x-romance": "Interlingua Romance",
  "pnb-Arab-PK": "پنجابی",
  "jv-Latn-ID": "Basa Jawa",
  "gu-Gujr-IN": "ગુજરાતી",
  "mr-Deva-IN": "मराठी",
  "bn-Beng-IN": "বাংলা",
  "ps-Arab-PK": "پښتو",
  "ta-Taml-IN": "தமிழ்",
  "te-Telu-IN": "తెలుగు"
};

const rtlTags = new Set(["ar", "ur", "fa-IR", "art-x-interfarsi", "pnb-Arab-PK", "ps-Arab-PK"]);
const grid = document.querySelector("#edition-grid");
const summary = document.querySelector("#catalogue-summary");
const select = document.querySelector("#language-select");
const search = document.querySelector("#search");
const emptyState = document.querySelector("#empty-state");
const clearFilters = document.querySelector("#clear-filters");
const filterButtons = [...document.querySelectorAll(".filter")];

let editions = [];
let catalogueLoaded = false;
let activeFilter = "all";
let catalogueSignature = "";
let catalogueRefreshPromise = null;
let lastCatalogueRequest = 0;
const CATALOGUE_REFRESH_COOLDOWN_MS = 30_000;

function safeLink(value) {
  if (!value) return null;
  try {
    const url = new URL(value, window.location.href);
    if (/(^|\.)zenodo\.org$/.test(url.hostname) || /^\/10\.5281\/zenodo\./i.test(url.pathname)) return null;
    return ["https:", "http:"].includes(url.protocol) ? url.href : null;
  } catch {
    return null;
  }
}

function editionClass(edition) {
  if (edition.status?.includes("complete-canonical-projection-80/80")) return "complete";
  const statuses = (edition.status || []).join(" ");
  if (edition.standalone_reader_units === TOTAL_UNITS || statuses.includes("published-constructed-722")) {
    return "complete";
  }
  const sourceUnits = Number.isFinite(edition.source_units_translated)
    ? edition.source_units_translated
    : edition.source_units_preserved;
  if (sourceUnits === TOTAL_UNITS) return "source-complete";
  if (Number.isFinite(sourceUnits) && sourceUnits > 0) return "partial";
  return "research";
}

const CLASS_ORDER = { "complete": 0, "source-complete": 1, "partial": 2, "research": 3 };

// The cards run from complete to not yet complete: complete readers first, and among them the editions whose current release is in
// the common Open Logic locale layout (every check of the layout run passed); then complete sources, then work in progress and
// research. Within a group the larger reader and source coverage comes first; otherwise the catalogue's own order is kept.
function completenessOrder(list) {
  const rank = edition => {
    const state = editionClass(edition);
    if (state === "complete") return typeof edition.layout === "string" && edition.layout.startsWith("openlogic-locale-") ? 0 : 1;
    return 1 + CLASS_ORDER[state];
  };
  const count = value => (Number.isFinite(value) ? value : -1);
  const source = edition => count(Number.isFinite(edition.source_units_translated) ? edition.source_units_translated : edition.source_units_preserved);
  return list
    .map((edition, index) => ({ edition, index }))
    .sort((a, b) => rank(a.edition) - rank(b.edition)
      || count(b.edition.standalone_reader_units) - count(a.edition.standalone_reader_units)
      || source(b.edition) - source(a.edition)
      || a.index - b.index)
    .map(item => item.edition);
}

function classLabel(edition, state) {
  if (edition.status_label) return edition.status_label;
  if (edition.kind === "accessibility-infrastructure") return "Complete main book";
  if ((edition.status || []).join(" ").includes("published-constructed-722")) return "Complete interlanguage";
  return {
    "complete": "Complete reader",
    "source-complete": "Source complete",
    "partial": "In progress",
    "research": "Research scaffold"
  }[state];
}

function units(value) {
  return Number.isFinite(value) ? value : null;
}

function coverageRow(label, value) {
  const row = document.createElement("div");
  row.className = "coverage-row";
  const name = document.createElement("span");
  name.textContent = label;
  const amount = document.createElement("strong");
  amount.textContent = value === null ? "Not yet claimed" : `${value} / ${TOTAL_UNITS}`;
  const track = document.createElement("span");
  track.className = "track";
  track.setAttribute("role", "progressbar");
  track.setAttribute("aria-label", `${label}: ${amount.textContent}`);
  track.setAttribute("aria-valuemin", "0");
  track.setAttribute("aria-valuemax", String(TOTAL_UNITS));
  track.setAttribute("aria-valuenow", String(value || 0));
  const fill = document.createElement("i");
  fill.style.setProperty("--coverage", `${Math.max(0, Math.min(100, ((value || 0) / TOTAL_UNITS) * 100))}%`);
  track.append(fill);
  row.append(name, amount, track);
  return row;
}

function link(label, href, primary = false) {
  const safe = safeLink(href);
  if (!safe) return null;
  const anchor = document.createElement("a");
  anchor.href = safe;
  anchor.textContent = label;
  anchor.target = "_blank";
  anchor.rel = "noreferrer";
  if (primary) anchor.className = "primary";
  return anchor;
}

function localEvidenceLink(edition) {
  const evidence = edition.evidence || {};
  const relative = edition.reader_guide || evidence.mirror_public_readback || evidence.public_reader_delivery || evidence.local_reader_closure || edition.normalization_evidence || evidence.manager_public_readback || evidence.public_readback || evidence.source_checkpoint_readback || evidence.commission_scope;
  if (!relative || /^(?:[a-z]+:|\/)/i.test(relative) || relative.includes("..")) return null;
  const anchor = document.createElement("a");
  anchor.href = relative;
  anchor.textContent = edition.ui_labels?.evidence || "Evidence";
  return anchor;
}

function cardFor(edition) {
  const state = editionClass(edition);
  const card = document.createElement("article");
  card.className = "edition-card";
  card.id = edition.id;
  if (edition.metadata_language) card.lang = edition.metadata_language;
  if (edition.metadata_direction) card.dir = edition.metadata_direction;
  card.tabIndex = -1;
  card.dataset.state = state;
  card.dataset.accessible = String(edition.kind === "accessibility-infrastructure");
  card.dataset.script = (edition.scripts || []).join(" · ") || "—";
  card.dataset.search = [
    edition.name,
    edition.language_tag,
    nativeNames[edition.language_tag],
    ...(edition.search_aliases || []),
    ...(edition.scripts || []),
    ...(edition.profiles || []),
    edition.semantic_layer
  ].filter(Boolean).join(" ").toLocaleLowerCase();

  const topline = document.createElement("div");
  topline.className = "card-topline";
  const tag = document.createElement("span");
  tag.className = "language-tag";
  tag.textContent = edition.language_tag || "und";
  const badge = document.createElement("span");
  badge.className = `status-badge status-${state}`;
  badge.textContent = classLabel(edition, state);
  topline.append(tag, badge);

  const native = document.createElement("p");
  native.className = "native-name";
  native.lang = edition.language_tag || "und";
  native.dir = rtlTags.has(edition.language_tag) ? "rtl" : "auto";
  native.textContent = nativeNames[edition.language_tag] || "\u00a0";

  const title = document.createElement("h3");
  title.textContent = edition.name;
  const layer = document.createElement("p");
  layer.className = "layer";
  layer.textContent = edition.semantic_layer || (edition.constructed ? "Constructed research register" : "Scholarly translation edition");

  const coverage = document.createElement("div");
  coverage.className = "coverage";
  const sourceUnits = Number.isFinite(edition.source_units_translated)
    ? edition.source_units_translated
    : edition.source_units_preserved;
  const verifiedPublicCompleteReader = edition.standalone_reader_units === TOTAL_UNITS
    && edition.current_local_configured_reader?.public_release_sync_verified === true
    && (edition.readers || []).some(reader => reader.scope_kind === "standalone"
      && reader.source_units === TOTAL_UNITS && safeLink(reader.url));
  if (edition.kind === "accessibility-infrastructure") {
    const scope = document.createElement("p");
    scope.className = "coverage-note";
    scope.textContent = "78 mathematical chapters, with introductory and reference material. Main-book scope; the separate 722-file preservation reader also includes optional and alternative units.";
    coverage.append(scope);
  } else coverage.append(
    coverageRow(edition.source_coverage_label || (Number.isFinite(edition.provisional_files) ? "Provisional baseline files" : "Translated source files"), units(sourceUnits ?? edition.provisional_files)),
    edition.current_local_configured_reader && !verifiedPublicCompleteReader
      ? coverageRow(edition.local_reader_label || "Configured reader (local)", units(edition.current_local_configured_reader.source_units_rendered))
      : coverageRow(edition.ui_labels?.standalone_reader || "Standalone reader", units(edition.standalone_reader_units))
  );
  if (Number.isFinite(edition.canon_admitted_units)) {
    coverage.append(coverageRow("Canon-admitted units", edition.canon_admitted_units));
  }

  const actions = document.createElement("div");
  actions.className = "actions";
  const orderedDownloads = edition.ordered_downloads || [];
  const compactDownloads = edition.download_layout === "compact-grouped";
  let samples;
  if (compactDownloads) {
    actions.classList.add("actions-grouped");
    const heading = document.createElement("p");
    heading.className = "download-heading";
    heading.textContent = edition.ui_labels?.complete_edition || `Complete edition · ${edition.standalone_reader_units} units`;
    actions.append(heading);
  }
  const readerUrl = (edition.readers || []).find(item => item.url && !["chapter", "sample"].includes(item.scope_kind))?.url;
  const primary = link(readerUrl ? "Read / download" : "Open release", readerUrl || edition.release, true);
  const repository = link(edition.ui_labels?.repository || "Repository", edition.repository, !primary);
  const evidence = localEvidenceLink(edition);
  const official = (edition.related_editions || []).filter(item => item.first);
  for (const item of official) {
    const officialLink = link(item.label, item.url, true);
    if (officialLink) actions.append(officialLink);
  }
  if (orderedDownloads.length) {
    orderedDownloads.forEach((item, index) => {
      const fullLabel = item.download_label || item.profile || item.format;
      const sample = item.scope_kind === "sample";
      const multipleSameFormat = orderedDownloads.filter(x => x.format === item.format && x.scope_kind !== "sample").length > 1;
      const shortLabel = multipleSameFormat ? fullLabel : ({ TEX: "LaTeX", ZIP: edition.ui_labels?.source_zip || "Source ZIP" }[item.format] || item.format);
      const download = link(compactDownloads && !sample ? shortLabel : fullLabel, item.url, index === 0 && !official.length);
      if (!download) return;
      if (compactDownloads) {
        download.setAttribute("aria-label", fullLabel);
        download.title = fullLabel;
      }
      if (compactDownloads && sample) {
        if (!samples) {
          samples = document.createElement("details");
          samples.className = "download-samples";
          const summary = document.createElement("summary");
          summary.textContent = edition.ui_labels?.script_samples || "Script samples · 1 unit each";
          samples.append(summary);
        }
        samples.append(download);
      } else actions.append(download);
    });
  } else if (primary) actions.append(primary);
  if (samples) actions.append(samples);
  for (const group of edition.supplementary_downloads || []) {
    const chapter = document.createElement("details");
    chapter.className = "download-supplement";
    const summary = document.createElement("summary");
    summary.textContent = group.title;
    chapter.append(summary);
    if (group.note) {
      const note = document.createElement("p");
      note.className = "format-note";
      note.textContent = group.note;
      chapter.append(note);
    }
    const downloads = document.createElement("nav");
    downloads.setAttribute("aria-label", group.title + " — " + (edition.ui_labels?.downloads || "downloads"));
    for (const item of group.downloads || []) {
      const download = link(item.download_label || item.format, item.url);
      if (download) downloads.append(download);
    }
    chapter.append(downloads);
    actions.append(chapter);
  }
  const metadata = compactDownloads ? document.createElement("nav") : actions;
  if (compactDownloads) {
    metadata.className = "edition-metadata";
    metadata.setAttribute("aria-label", edition.ui_labels?.publication_and_evidence || `${edition.name} publication and evidence`);
    actions.append(metadata);
  }
  [repository, evidence].filter(Boolean).forEach(item => metadata.append(item));
  for (const related of (edition.related_editions || []).filter(item => !item.first)) {
    const relatedLink = link(related.label, related.url);
    if (relatedLink) actions.append(relatedLink);
  }
  const epubs = (edition.readers || []).filter(item => /epub/i.test(item.format || "") || /\.epub(?:\?|$)/i.test(item.url || ""));
  for (const epub of orderedDownloads.length ? [] : epubs) {
    const download = link(epub.download_label || (epubs.length === 1 ? "Download EPUB" : `EPUB — ${epub.profile}`), epub.url);
    if (download) actions.append(download);
  }
  if (!epubs.length || edition.epub_coverage_note) {
    const pending = document.createElement("p");
    pending.className = "format-note";
    pending.textContent = (compactDownloads && edition.download_summary) || edition.epub_coverage_note || "EPUB link not yet available in this catalogue.";
    actions.append(pending);
  }

  const details = document.createElement("details");
  const detailsSummary = document.createElement("summary");
  detailsSummary.textContent = edition.ui_labels?.details || "Profiles and known limits";
  details.append(detailsSummary);
  if (compactDownloads && edition.epub_coverage_note) {
    const scope = document.createElement("p");
    scope.textContent = edition.epub_coverage_note;
    details.append(scope);
  }
  const items = [...(edition.profiles || []), ...(edition.limitations || [])];
  if (items.length) {
    const list = document.createElement("ul");
    items.slice(0, 8).forEach(item => {
      const li = document.createElement("li");
      li.textContent = item;
      list.append(li);
    });
    details.append(list);
  } else {
    const note = document.createElement("p");
    note.textContent = "No additional profile note is recorded in the current catalogue.";
    details.append(note);
  }

  card.append(topline, native, title, layer, coverage, actions, details);
  return card;
}

function render() {
  if (!catalogueLoaded) return;
  const query = search.value.trim().toLocaleLowerCase();
  let visible = 0;
  [...grid.children].forEach(card => {
    const matchesFilter = activeFilter === "all" || card.dataset.state === activeFilter;
    const matchesSearch = !query || card.dataset.search.includes(query);
    card.hidden = !(matchesFilter && matchesSearch);
    if (!card.hidden) visible += 1;
  });
  summary.textContent = interfaceText("summary", { visible, total: editions.length });
  emptyState.hidden = visible !== 0;
}

function replaceCatalogue(nextEditions) {
  const selectedId = select.value;
  const hashId = location.hash ? decodeURIComponent(location.hash.slice(1)) : "";
  const retainedId = selectedId || hashId;
  const placeholder = select.querySelector('option[value=""]');

  editions = nextEditions;
  catalogueLoaded = true;
  delete summary.dataset.ui;
  grid.replaceChildren();
  select.replaceChildren(placeholder);

  editions.forEach(edition => {
    grid.append(cardFor(edition));
    const option = document.createElement("option");
    option.value = edition.id;
    const native = nativeNames[edition.language_tag];
    option.textContent = native && native !== edition.name ? `${edition.name} — ${native}` : edition.name;
    select.append(option);
  });

  if (retainedId && editions.some(edition => edition.id === retainedId)) {
    select.value = retainedId;
    document.getElementById(retainedId)?.classList.add("focused");
  }
  grid.setAttribute("aria-busy", "false");
  render();
}

async function refreshCatalogue({ initial = false } = {}) {
  const now = Date.now();
  if (!initial && now - lastCatalogueRequest < CATALOGUE_REFRESH_COOLDOWN_MS) return;
  if (catalogueRefreshPromise) return catalogueRefreshPromise;

  lastCatalogueRequest = now;
  catalogueRefreshPromise = (async () => {
    const catalogueUrl = new URL("catalogue/editions.json", window.location.href);
    catalogueUrl.searchParams.set("refresh", String(now));
    const response = await fetch(catalogueUrl, { cache: "no-store" });
    if (!response.ok) throw new Error(`Catalogue request failed: ${response.status}`);
    const data = await response.json();
    if (!Array.isArray(data.editions)) throw new Error("Catalogue has no editions array");

    const accessible = (data.infrastructure || []).filter(item => item.kind === "accessibility-infrastructure" && item.readers?.length);
    data.editions = completenessOrder(data.editions);
    const displayedEditions = [...accessible, ...data.editions];
    const nextSignature = JSON.stringify(displayedEditions);
    if (nextSignature === catalogueSignature) return;
    catalogueSignature = nextSignature;
    replaceCatalogue(displayedEditions);
  })();

  try {
    await catalogueRefreshPromise;
  } finally {
    catalogueRefreshPromise = null;
  }
}

function selectEdition(id) {
  if (!id) return;
  activeFilter = "all";
  search.value = "";
  filterButtons.forEach(button => {
    const active = button.dataset.filter === "all";
    button.classList.toggle("active", active);
    button.setAttribute("aria-pressed", String(active));
  });
  render();
  const card = document.getElementById(id);
  if (!card) return;
  document.querySelectorAll(".edition-card.focused").forEach(item => item.classList.remove("focused"));
  card.classList.add("focused");
  card.scrollIntoView({ behavior: "smooth", block: "center" });
  window.setTimeout(() => card.focus({ preventScroll: true }), 350);
  history.replaceState(null, "", `#${id}`);
}

async function start() {
  try {
    await refreshCatalogue({ initial: true });
    if (location.hash) {
      const id = decodeURIComponent(location.hash.slice(1));
      if (editions.some(edition => edition.id === id)) {
        select.value = id;
        window.setTimeout(() => selectEdition(id), 0);
      }
    }
  } catch (error) {
    grid.setAttribute("aria-busy", "false");
    summary.dataset.ui = "errorSummary";
    summary.textContent = interfaceText("errorSummary");
    const message = document.createElement("div");
    message.className = "noscript-card";
    const heading = document.createElement("h3");
    heading.dataset.ui = "errorTitle";
    heading.textContent = interfaceText("errorTitle");
    const paragraph = document.createElement("p");
    const before = document.createElement("span");
    before.dataset.ui = "errorBefore";
    before.textContent = interfaceText("errorBefore");
    paragraph.append(before);
    const plain = document.createElement("a");
    plain.href = "README.md#read-or-inspect-an-edition";
    plain.id = "catalogue-fallback-link";
    plain.dataset.ui = "errorLink";
    plain.textContent = interfaceText("errorLink");
    const after = document.createElement("span");
    after.dataset.ui = "errorAfter";
    after.textContent = interfaceText("errorAfter");
    paragraph.append(plain, after);
    message.append(heading, paragraph);
    grid.append(message);
    applyInterfaceLocale(document.documentElement.lang);
    console.error(error);
  }
}

select.addEventListener("change", event => selectEdition(event.target.value));
search.addEventListener("input", render);
filterButtons.forEach(button => {
  button.addEventListener("click", () => {
    activeFilter = button.dataset.filter;
    filterButtons.forEach(item => {
      const active = item === button;
      item.classList.toggle("active", active);
      item.setAttribute("aria-pressed", String(active));
    });
    render();
  });
});
clearFilters.addEventListener("click", () => {
  search.value = "";
  activeFilter = "all";
  filterButtons[0].click();
  search.focus();
});

window.addEventListener("pageshow", event => {
  if (event.persisted) refreshCatalogue().catch(error => console.error(error));
});
window.addEventListener("focus", () => {
  refreshCatalogue().catch(error => console.error(error));
});
document.addEventListener("visibilitychange", () => {
  if (!document.hidden) refreshCatalogue().catch(error => console.error(error));
});

applyInterfaceLocale(initialInterfaceLocale());
document.querySelector("#interface-language").addEventListener("change", event => {
  const locale = applyInterfaceLocale(event.target.value);
  const url = new URL(location.href);
  url.searchParams.set("lang", locale);
  history.replaceState(null, "", url);
  render();
});
start();
