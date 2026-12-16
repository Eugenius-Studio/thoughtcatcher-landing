# Shared voice grocery list: organic discovery rollout

Prepared December 15, 2026. This branch changes only discovery and editorial presentation; the existing mobile/backend functionality and privacy/account policies are not changed.

## Website changes

- Keep homepage title and existing hero. Add a grocery feature section directly below benefits, with honest illustrative input/output and a direct tracked guide link. The example is not a screenshot.
- Add the guide to shared editorial navigation, feature footer, second feature-directory card and featured Blog section; keep the household use case. Add contextual links in voice capture and Apple Reminders comparison.
- Keep `/blog/shared-grocery-list.html` and all existing fragment identifiers. Refresh title, description, visible heading and FAQs, and update BlogPosting, BreadcrumbList, FAQPage and feature-directory ItemList consistently.
- Add direct iPhone and Android download links above the guide and in its closing CTA.
- Add an original 1200 × 630 branded editorial illustration for Open Graph and Twitter. It does not depict app UI. Existing genuine screenshot assets and their provenance remain unchanged. Obtain real grocery screens for voice recording, categorized results and joining a list from the current mobile release before replacing or supplementing the existing illustrations.
- Update all eight language routes and keep self-canonicals, reciprocal hreflang, sitemap URLs and noindex utility routes.
- Event names on the existing GA4 configuration: `homepage_grocery_feature_click`, `grocery_guide_app_store_click`, `grocery_guide_google_play_click`. No new analytics provider or policy is added. These are outbound click events, not installs or completed grocery activation. Verify receipt in GA4 DebugView after deployment.

## Product evidence and boundaries

See `feature-evidence.json` and the existing source-reviewed grocery walkthrough. Do not claim instant sync, offline grocery processing, permanent automatic household membership, unlimited lists, or free owner/guest entitlements without verifying current release behavior. The guide states that shared updates need the internet and a new trip requires a new invitation. Test mixed-platform join and check-off on an iPhone and Android before asserting cross-platform collaboration guarantees. No new grocery screenshot or actual two-person live test is represented by this branch.

## Search Console: before and after deployment

The November 26 email reported duplicate without user-selected canonical and alternate page with proper canonical tag. The guide was published December 6, so that notice cannot establish its indexing status. Google's December 11 email reported 15 site-wide clicks in the 28 days ending December 9; no grocery attribution or rank is established.

1. Open the blurts.app property and inspect the exact English guide URL. Save status, last crawl, user-declared and Google-selected canonical, sitemap and referring page.
2. In Page indexing, inspect examples of both reported categories. Intentional duplicates with correct canonicals are not errors. Verify HTTP/HTTPS, www/non-www, directory/index.html and parameter variants only when affected examples warrant it. Check language versions for unintended cross-language canonicals. Do not rewrite robots.txt or redirect distinct translations.
3. After the PR has actually been deployed, load the guide and homepage from production. Check title, descriptions, locale links and image; run Test Live URL and Request Indexing for the guide and changed high-priority URLs. Confirm the existing sitemap is processed; resubmit only if needed. Request indexing once, not daily.
4. At 7, 14 and 28 days inspect coverage, impression/query growth and clicks. In Performance, filter the exact guide and query regex `(?i)(grocery|groceries|shopping list)`. Split branded and non-branded terms; measure 28-day periods rather than promises. For site-level discovery repeat with page filter removed while keeping query filter. Search Console does not report every low-volume query.
5. Compare CTA clicks in GA4 and, separately, app install and first grocery recording/invite data where available. Do not equate click events with conversion or attribute installs without evidence.

## App Store and Google Play copy (draft — console access/review needed)

Keep the app name and core voice-to-do positioning. Verify currently accepted field lengths, current localized listings and plan details in each console before publishing.

- Google Play short description: **Voice to-do lists and shared grocery lists. Speak your tasks and shopping items.**
- Apple App Store subtitle: **Voice Tasks & Shared Groceries**
- Grocery screenshot captions: **Say your whole grocery list.** / **Groceries, automatically organized.** / **One shopping list for your family.** / **Add groceries. Share the shopping.**
- Supporting description paragraph: **Capture tasks or groceries by talking naturally. Blurts separates your spoken groceries into individual items, organizes them by category, and lets you invite other shoppers to the active list. Check purchased items off together, and review unpurchased items on your next trip.**

Use real released-app screenshots only; each store and locale has its own assets and release workflow. Do not publish price claims, instant/offline sync, or perpetual household membership.

## Post-indexing editorial queue (do not publish duplicate landing pages)

Each article gets a distinct keyword, opens with a practical answer, links to the canonical grocery guide, and has its factual claims checked and translated into all seven other languages before adding to the sitemap. No exact search volumes or ranking claims were established.

### 1. How to stop managing your family's grocery list in text messages

Target: how to share a grocery list with family (problem-aware). Distinct from the product guide: describe the coordination pattern, not button-by-button app onboarding.

- Open with a spouse at the store and three separate messages.
- Explain a shared list's single place to add, check, and review items; agree on one trip owner and check which list is active.
- Offer a five-minute household experiment: name three products, invite one shopper, verify checkmarks, share the next trip link when needed.
- Discuss internet dependence and the next-trip re-invite limitation.
- CTA: [Explore a shared grocery list by voice](/blog/shared-grocery-list.html).

### 2. Shared grocery list apps for couples: how to choose one

Target: shared grocery list app for couples (commercial). Research current official pages before writing comparisons. Compare how a couple enters multiple products, what account and platform requirements apply, whether categories are automatic, how updates and invitations work, and what the owner/invitee pays. Choose honest use-case recommendations. Disclose Blurts authorship. Do not assert competitors lack voice or sharing; examples observed in public search include Listonic, HoneyDo, Voice Grocery, Nimmit and other specialist apps.

### 3. Shared grocery lists for iPhone and Android households

Target: shared grocery list iPhone Android (commercial compatibility). Verify tested mixed-platform behavior on current app releases and competitor platforms before publishing. Provide a real two-device test, permissions/account requirements, how to join a shopping trip, network and refresh behavior, and how new trips work. If cross-platform testing fails, keep the article unpublished.

### 4. How to create a grocery list by voice

Target: how to make a grocery list by voice (instructional). The current feature guide already answers the product-specific steps, so initially strengthen that section rather than creating a second nearly identical page. If Search Console later shows distinct generic informational intent, publish a platform-neutral tutorial comparing phone dictation, voice assistants and dedicated voice shopping apps, with the canonical guide as the Blurts-specific walkthrough.

## Release and verification

Run `python3 scripts/build-content.py`, `python3 scripts/localize.py extract`, `python3 scripts/localize.py build`, `python3 scripts/check-content.py`, `python3 scripts/check-grocery-seo.py`, and `PYTHONDONTWRITEBYTECODE=1 python3 scripts/check-localization.py`. Keep the existing release hold in `content/i18n/release-review.json` until the owner confirms or reconciles the policy claims as required by the repository. Do not claim production deployed from branch validation.
