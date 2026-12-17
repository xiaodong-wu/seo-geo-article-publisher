# SEO/GEO Article Publisher

A Codex skill for producing and publishing English B2B SEO/GEO articles from a structured Google Sheet.

It combines keyword-led search-intent research, title and outline diversity, site-theme-matched article styling, same-site image selection, product-identity-preserving image regeneration, validation, WUZHICMS publishing, live-page verification, and spreadsheet status updates.

## Highlights

- Processes at most one pending row per configured site tab in a run.
- Selects one primary intent from a seven-type taxonomy, allows at most one subordinate intent,
  and aligns the ending with the buyer's stage.
- Uses an auditable seeded 70/30 question-versus-statement title mode while requiring the exact
  keyword to be integrated naturally instead of used as a colon prefix.
- Targets 12,000–13,500 visible characters and validates a 10,000–15,000-character range.
- Uses neutral third-person buyer guidance, including evidence-led treatment of manufacturer lists.
- Adds length-adjusted, substantive H3 analysis across multiple non-FAQ H2 sections instead of
  limiting H3s to FAQ questions.
- Requires a 1.00%–3.00% combined exact core-and-related-keyword density, calculated from weighted
  phrase words and distributed naturally across the visible article content.
- Prevents target-country and target-customer fields from becoming repetitive title templates.
- Matches brand accents, headings, body text and links by their observed site roles. Preserves exact brand fills, uses readable text on those fills, and verifies desktop/mobile computed colors before and after publication.
- Searches all same-site product lists, categories, pagination, and sitemaps for relevant products,
  including synonyms and related product families, and records catalogue coverage.
- Screens product-specific list metadata before opening details, removes verified repeated sales
  copy from matching, and preserves ambiguous or sparse entries for further review. Reuses
  successful responses within the current run while retaining fresh gallery checks.
- Builds a fresh image inventory from every relevant product gallery before shortlisting sources.
- Calculates image diversity from 20 recent same-site publication records, tracking original URLs,
  hashes, and product pages, then validates the complete candidate-to-slot assignment.
- Keeps comparison-only products out of primary-topic thumbnails; requires different sources unless
  a complete gallery audit proves only one eligible primary-topic product image exists.
- Preserves original product identity during whole-image regeneration; thumbnails and body images
  may have documented minor cosmetic or incidental-text differences while branding, critical
  label facts, specifications, and structure remain accurate. Illustrative barcode/receipt or
  decorative microtext differences may pass when they do not identify the product or support an
  article claim. Body-image reviews also verify the section's explanation remains accurate.
- Validates content structure, length, FAQ count, links, theme contrast, image diversity, and product-identity evidence.
- Checks for an unwanted table of contents within the article body before and after publication.
  Template navigation outside the body is counted separately and does not block publication.
- Publishes through a multipart WUZHICMS endpoint, checks body images on the article detail page,
  and verifies the thumbnail asset plus its appearance on the article listing page.
- Keeps publishing keys out of files, command arguments, logs, and reports.

## Repository Layout

```text
.
├── SKILL.md
├── agents/openai.yaml
├── assets/article-content-style.html
├── references/
│   ├── api-contract.md
│   ├── content-spec.md
│   ├── image-selection.md
│   ├── product-discovery.md
│   └── publishing.md
├── scripts/
    ├── analyze_image_pool.py
    ├── image_selection.py
    ├── optimize_image.py
    ├── prepare_locked_product.py
    ├── publish_article.py
    ├── screen_catalogue.py
    ├── select_title_mode.py
    ├── validate_article.py
    └── verify_article.py
└── tests/
    ├── test_validate_article_h3_depth.py
    ├── test_validate_article_intent.py
    ├── test_validate_article_keywords.py
    ├── test_validate_article_title_mode.py
    └── test_verify_article.py
```

## Installation

Clone the repository into your Codex skills directory:

```bash
git clone https://github.com/xiaodong-wu/seo-geo-article-publisher.git \
  ~/.codex/skills/seo-geo-article-publisher
```

The scripts require Python 3 with `Pillow` and `requests`. The live workflow also requires access to the configured Google Sheet, image generation, and the target site's publishing endpoint.

Before using the skill in another environment, replace the configured spreadsheet ID and confirm that the sheet headers and publishing API follow the contracts in `references/`.

## Usage

Invoke the skill explicitly:

```text
$seo-geo-article-publisher run once
```

Use a dry run when you want research, generation, and validation without claiming rows, publishing, or updating the sheet:

```text
$seo-geo-article-publisher dry-run
```

## Security

Never commit publishing keys or generated run directories. The publishing helper reads a key from a hidden prompt or a pre-existing environment variable and sends it only in the HTTPS authorization header.

## Validation

The repository's Python helpers can be syntax-checked with:

```bash
python3 -m py_compile scripts/*.py
python3 -m unittest discover -s tests
```

`validate_article.py` is the final local gate and should pass before any publishing API call.
