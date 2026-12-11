# Website localization and editorial expansion

Initially prepared December 6, 2026, on `codex/site-localization`, based on `bd8e347`. Updated December 11 on `codex/ai-attention-articles`, based on `f93806b` (the merged localization rollout). The existing static HTML architecture and GitHub Pages hosting are retained.

## Scope

English plus Spanish (`es`), German (`de`), Korean (`ko`), Japanese (`ja`), Russian (`ru`), French (`fr`), and Brazilian Portuguese (`pt-BR`). Each of the 58 English pages has an equivalent localized route: 464 HTML pages, including 24 non-indexable OAuth/payment utility pages. The sitemap contains the remaining 440 URLs.

The blog contains 47 English articles, each available in all eight languages:

- Seven Blurts competitor comparisons.
- Fifteen feature/account guides, including the new shared grocery list guide.
- Seven existing practical productivity guides.
- Five independent alternatives guides: Apple Notes, Google Keep, Todoist, Microsoft To Do, and Things 3.
- Ten articles on everyday attention, memory, task selection, creativity, and sleep timing.
- Three articles on staying focused around AI and notifications.

The alternatives guides compare three or four close substitutes, explain tradeoffs, disclose Blurts authorship, and do not insert an unrelated Blurts recommendation. No similarity percentages or comparative performance measurements are invented. The research articles distinguish laboratory findings from everyday applications and retain sample sizes and study limitations. See `alternatives-research.md` and `brain-research.md` for sources and review notes.

Insights and task breakdown remain unpublished, as requested. Shared grocery behavior is documented from current app/backend source; it is not a newly implemented mobile feature in this website repository. See `feature-evidence.json` for the verified flow and limits.

## Editing and rebuilding

Use Python 3.9 or newer; all build and validation scripts use the standard library.

1. Edit English content. Generated articles live in `content/seo/{comparisons,features,alternatives,brain,focus}.json`; legacy pages are edited in their HTML source.
2. Run `python3 scripts/build-content.py` to regenerate English article and index pages.
3. Run `python3 scripts/localize.py extract` to update the translation source catalog.
4. Translate every new or changed unit in each of the seven `content/i18n/<language>.json` catalogs. Preserve all inline tags, attributes, links, and runtime placeholders. A unit ID is derived from its normalized English text. Unused old IDs may remain safely until a deliberate cleanup.
5. Run `python3 scripts/localize.py build`. The builder refuses stale source catalogs, missing translations, or empty translations. It generates the locale folders, reciprocal alternate links, language menus, and the multilingual sitemap.
6. Run the checks below. Check the rendered pages on desktop and mobile after copy or layout changes.

```sh
python3 scripts/check-content.py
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
