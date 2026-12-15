# Blurts website

Marketing website and editorial library for [Blurts](https://blurts.app), built with static HTML, CSS, JavaScript, and Python standard-library content tools. GitHub Pages serves committed files from the root of `main`.

## Local preview

```sh
python3 -m http.server 8934 --bind 127.0.0.1
```

Open `http://127.0.0.1:8934/`. Use the language menu to read the equivalent page in English, Spanish, German, Korean, Japanese, Russian, French, or Brazilian Portuguese.

## Content and localization

- `content/seo/` holds the English comparison, feature, alternatives, brain, focus, [grocery](docs/grocery-guides.md) and [voice capture](docs/voice-capture-guides.md) sources.
- `content/i18n/`: source catalog, seven translation catalogs, page manifest, and pending release review.
- `scripts/build-content.py`: English article/index builder and shared navigation updates.
- `scripts/localize.py`: translation extraction and static locale-page generation.
- `scripts/check-content.py` and `scripts/check-localization.py`: content, link, metadata, and localization validation.
- `assets/screenshots/`: genuine product screenshots; provenance in `docs/screenshot-provenance.json`.
- `docs/`: editing workflow, product evidence, research sources, and verification limits.

Follow [the localization workflow](docs/localization.md) when editing content. Changed English units must be translated before rebuilding the complete website.

```sh
python3 scripts/build-content.py
python3 scripts/localize.py extract
# Complete any new/changed translation units before the next step.
python3 scripts/localize.py build
python3 scripts/check-content.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check-localization.py
```

## Before publishing

Review changes through a pull request. Merging to `main` publishes the committed pages. The privacy and account-deletion guarantees currently await owner confirmation; see `content/i18n/release-review.json`. Keep this rollout in draft until the claims are resolved and the release check passes:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check-localization.py --release
```

See [content expansion evidence](docs/seo-content-expansion.md), [alternatives research](docs/alternatives-research.md), and [brain article research](docs/brain-research.md) for claim boundaries and source details.

Proprietary — all rights reserved.
