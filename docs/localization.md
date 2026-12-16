# Website localization and editorial expansion

Initially prepared December 6, 2026. The December 15 grocery collection builds on the merged December 12 library at `8560b08`. The existing static HTML architecture and GitHub Pages hosting are retained.

## Scope

English plus Spanish (`es`), German (`de`), Korean (`ko`), Japanese (`ja`), Russian (`ru`), French (`fr`), and Brazilian Portuguese (`pt-BR`). The 105 pages in each language produce 840 HTML files. The sitemap covers 816 URLs and excludes 24 OAuth and payment utility pages.

The blog contains 94 articles in each language.

- Seven Blurts competitor comparisons.
- Fifteen feature/account guides, including the new shared grocery list guide.
- Seven existing practical productivity guides.
- Five independent alternatives guides: Apple Notes, Google Keep, Todoist, Microsoft To Do, and Things 3.
- Ten articles on everyday attention, memory, task selection, creativity, and sleep timing.
- Three articles on staying focused around AI and notifications.
- Twenty [illustrated grocery guides](grocery-guides.md) linked to the shared grocery list feature.
- Twenty-seven [voice capture guides](voice-capture-guides.md) with spoken examples and interactive checklists.

The alternatives guides compare three or four close substitutes, explain tradeoffs, disclose Blurts authorship, and do not insert an unrelated Blurts recommendation. No similarity percentages or comparative performance measurements are invented. The research articles distinguish laboratory findings from everyday applications and retain sample sizes and study limitations. See `alternatives-research.md` and `brain-research.md` for sources and review notes.

Insights and task breakdown remain unpublished, as requested. Shared grocery behavior is documented from current app/backend source; it is not a newly implemented mobile feature in this website repository. See `feature-evidence.json` for the verified flow and limits.

## Editing and rebuilding

Use Python 3.9 or newer; all build and validation scripts use the standard library.

1. Edit English content. Generated articles live in `content/seo/{comparisons,features,alternatives,brain,focus,groceries,voice}.json`. Edit legacy prose in its HTML source and the seven legacy guides’ diagrams in `content/seo/legacy-visuals.json`.
2. Run `python3 scripts/build-content.py` to regenerate English article and index pages.
3. Run `python3 scripts/localize.py extract` to update the translation source catalog.
4. Translate every new or changed unit in each of the seven `content/i18n/<language>.json` catalogs. Preserve all inline tags, attributes, links, and runtime placeholders. A unit ID is derived from its normalized English text. Unused old IDs may remain safely until a deliberate cleanup.
5. Run `python3 scripts/localize.py build`. The builder refuses stale source catalogs, missing translations, or empty translations. It generates the locale folders, reciprocal alternate links, language menus, and the multilingual sitemap.
6. Run the checks below. Check the rendered pages on desktop and mobile after copy or layout changes.

```sh
python3 scripts/check-content.py
node scripts/check-analytics.mjs
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check-localization.py
```

Before merging to the publishing branch, also run:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check-localization.py --release
```

Do not mark the release review as ready until the outstanding owner guarantees have been supplied, reconciled with the English policy pages, and translated consistently. Running the builder alone is not release approval. GitHub Pages serves committed files from `main`; merging publishes them.

## Routing, SEO, and accessibility

English routes remain unchanged. Other languages use language prefixes and the same stable article filenames. Content is translated in static HTML, including titles, descriptions, headings, image descriptions, accessible labels, structured-data text, and callback/payment messages. Reading the site does not require JavaScript translation.

Every page has a self-referencing canonical, eight reciprocal `hreflang` links, an English `x-default`, the correct document language, and localized structured-data URLs. Payment and OAuth callback pages are `noindex` and excluded from the sitemap. Internal article/index links stay within the selected language. Store links, external research citations, assets, and app deep-link protocols remain intact.

The native disclosure language menu uses language endonyms and supports keyboard focus and Escape. It links to the equivalent page rather than returning to the homepage. JavaScript preserves section anchors, and preserves query state only for equivalent same-origin utility pages. There is no automatic language redirect. German wrapping and Japanese/Korean font and line-height fallbacks accommodate longer and non-Latin text.

Genuine screenshots are shared unchanged across languages. Their surrounding alt text and captions are translated and disclose that the app image remains in its original language. The source image hashes and provenance are in `screenshot-provenance.json`.

## Release hold and verification limits

`content/i18n/release-review.json` records an active release hold. The owner said they would provide confirmed guarantees but has not yet confirmed automatic subscription cancellation on deletion, AI-provider audio retention, end-to-end encryption, or the existing deletion/retention/export commitments. Existing policy wording is translated for review; this work does not certify those claims. The normal validator reports the hold and `--release` fails while it remains unresolved. Keep the PR as a draft until the policy copy is resolved.

The old deletion form had a placeholder endpoint and reported success without a confirmed response. It now offers an explicit support-email route and explains that opening an email does not submit a request or delete an account. Unsupported Todoist integration references were corrected. The OAuth error callback escapes the supplied error text before displaying it.

No new grocery screenshot was fabricated. The connected simulator timed out during this continuation, so invitation acceptance, two-person collaboration, voice capture, and daily rollover were verified from source rather than exercised live. Earlier genuine Notion destination evidence remains available; Planner delivery and Apple Reminders delivery remain unverified as described in `seo-content-expansion.md`.

Technical checks do not establish search rankings, indexing, rich-result eligibility, competitor performance, or independent native-speaker review of every translation.

## Validation — December 6, 2026

- All seven catalogs cover all 2,205 current source units. No empty translations, altered inline tags/attributes, or placeholder mismatches.
- Full localization validation: 440 pages, 32,473 internal links/assets, 416 sitemap URLs, zero technical errors. The release hold is reported separately.
- Editorial validation: 49 checked editorial pages, 3,428 internal links/assets, zero errors.
- Rebuilding both English content and all localizations leaves all 442 generated HTML/manifest/sitemap files unchanged.
- All 22 unique inline JavaScript programs and the external JavaScript files pass syntax checks.
- All eight original screenshot hashes still match provenance.
- Browser checks: localized homepages at 390px, new article routes in all eight languages at 390px, German comparison at 390px, and the complete Spanish library at 1280px. No horizontal page overflow in these checks. Japanese article and Spanish library screenshots are saved in the task's review artifacts.
- The Spanish library has 7 comparison, 5 alternatives, 10 brain, 15 feature, and 7 practical-guide cards. Explore links reach the new sections. Switching language after clicking an article's table of contents preserves the selected section. Escape closes the language menu. No browser console errors were observed in the final pass.
- The OAuth error-path check renders supplied markup as literal text and localizes the message. No successful authorization, billing, or deletion request was submitted as part of website QA.
- `--release` fails with exactly the expected owner-confirmation hold; it is not a production-release pass.

## Focus article update — December 11, 2026

The new Focus & attention collection adds three researched articles in all eight languages. Current totals are 47 blog articles, 464 HTML pages, 440 sitemap URLs, and 2,423 active translation units per catalog, including the labels for nine explanatory graphics. Full technical validation passes; the existing owner-confirmation hold remains. Research, intent boundaries, and current validation details are in `focus-research.md`.


## Full-library graphics — December 12, 2026

Reviewed the complete 47-article library for visual coverage and consistency between diagrams and prose. Before this pass, 36 posts had no visuals, eight had genuine screenshots but no explanatory diagrams, and the three focus articles already had three diagrams each. Added two diagrams to each text-only post and one complementary diagram to each screenshot-based post: 80 additions, 89 diagrams overall. The per-article inventory is in `library-visual-audit.json`.

The diagrams summarize each article’s existing examples and distinctions: app-selection and migration checks, capture and integration flows, task-review notes, and practical applications of attention and memory articles. They are editorial illustrations, not product screenshots, measured results, clinical interventions, or fresh competitor tests. No new statistics, product capabilities, or medical claims were introduced. Original screenshot files remain unchanged. This pass did not reverify every external source or exercise app integrations again.

The review also clarified the Microsoft To Do comparison’s opening so it cannot imply direct Blurts delivery to To Do. Seven older guide CTAs now specify review and supported connected destinations. The older forgetting-tasks guide no longer presents automatic extraction as removing the need to check results, guarantees a single explanation for forgetting, or implies delivery to any app.

Graphics use semantic figures with visible accessible titles and real, translated HTML labels. Decorative SVG icons and connectors are hidden from assistive technology. Diagrams reflow on mobile without animation or a client-side rendering dependency. The same small stylesheet now serves every article; branch labels have more room for longer text. The legacy-page builder replaces marked diagram blocks and rejects missing heading anchors to avoid silently losing or duplicating graphics.


Validation for this update:

- All seven catalogs cover 3,128/3,128 active units. Each adds 717 units and preserves every one of its 2,452 previous entries. Markup, attributes, placeholders and numeric facts are preserved; Korean/Japanese numeric month formats and Korean digit forms of spelled-out quantities were checked separately.
- Full localization check: 464 pages, 35,681 internal links/assets, 440 sitemap URLs, zero technical errors. Editorial check: 52 pages, 3,799 links/assets, zero errors. The existing privacy/account confirmation warning remains unchanged.
- All 712 figure instances across 376 article pages have visible accessible names and decorative SVG attributes. Every article has a graphic. All eight screenshot hashes still match their recorded originals.
- Browser checks cover all 376 article routes at 320px, 390px and 1280px: 1,128 page checks and 2,136 diagram checks, with no page or diagram overflow, missing figures, missing accessible titles, hidden figures, or graphic text below 14px. Representative English layouts and Portuguese, German, Russian, Korean and Japanese layouts were visually inspected. No browser console errors were observed in the final pass.
- The English builder, source extraction and full localization rebuild leave all 467 generated HTML/manifest/sitemap files unchanged. `git diff --check` passes.
- The preview remains available at `http://127.0.0.1:8934/blog/`. Review screenshots and the complete browser-layout results are retained in this task’s local artifacts. This update remains on the draft review branch; no merge or production publication was performed.
