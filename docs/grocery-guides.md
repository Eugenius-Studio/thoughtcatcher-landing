# Grocery list guides

The December 15, 2026 collection keeps [the shared voice grocery list guide](https://blurts.app/blog/shared-grocery-list.html) as the product page. Its search title identifies both phone platforms, and readers can go directly to either app store. The existing URL returned HTTP 200 with a matching canonical. Google indexing remains unconfirmed.

## What each group helps readers do

| Section | Five distinct reader needs |
| --- | --- |
| Getting started | Dictate one list, choose an app as a couple, share across iPhone and Android, move requests out of family chat, diagnose a missing update |
| In the kitchen | Plan several dinners, combine recipe quantities, check pantry stock, set a spending limit, build a reusable checklist |
| At the store | Map a route through one branch, split a trip between stores, agree on substitutions, avoid duplicate purchases, reconcile a pickup order |
| Shopping for others | Divide a shared receipt, shop for staggered vacation arrivals, shop for a neighbor, coordinate a potluck, stock a first apartment |

The Explore menu and blog jump links lead to `/blog/#groceries`. Each guide links to the product page, the collection and two related articles in the same language. The collection uses the existing language menu and stable English filenames.

## Evidence and examples

The mobile app at `f3c1317` and backend at `67ad2ce` informed the instructions for selecting a list, recording, accepting an invitation and moving to the next trip. See the shared grocery entry in [feature evidence](feature-evidence.json). The first checked item starts a 24-hour window. Unchecked products carry over and previous collaborators need a new invitation. A live two-person test and timed rollover were outside this website review.

The couples and cross-platform guides cite [AnyList](https://www.anylist.com/), [OurGroceries](https://www.ourgroceries.com/overview) and [Google Keep](https://support.google.com/keep/answer/6101196) where relevant. The couples guide discloses Blurts authorship. The household exercises use illustrative prices, messages and quantities. The illustrations depict shopping examples, and all product screenshots in the existing library remain unchanged.

## Editing and checks

Edit the four groups in `content/seo/groceries.json`, then follow the [localization workflow](localization.md). Each article supplies three illustration keys under `art`. The first entry of each `basket` and `slip` array is its visible caption, followed by three labels. For charts, `shares` contains the amounts in label order. The widths are calculated against their sum. The other layouts support numbered steps, messages and shopping notes. The 24 decorative drawings live in `scripts/grocery_visuals.py`, and `css/groceries.css` controls their layout. Captions and labels are translated HTML.

The December 15 checks covered all 160 article pages and eight indexes at widths of 320, 390, 768 and 1280 pixels. They found two named figures with three entries each, no horizontal page overflow and links to the expected localized guide and collection. The 3,200 rendered article fields matched the drafts with whitespace normalized. All seven catalogs covered 3,663 active units. The full validator checked 624 pages, 49,409 internal links and assets, and 600 sitemap entries. The existing privacy and account review warning remains. Rebuilding all 628 generated pages, manifests, source catalog and sitemap files produced identical content.
