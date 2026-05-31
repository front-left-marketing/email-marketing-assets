# Email Asset Repo - Conventions

Public GitHub repo serving email images via jsDelivr CDN. This file is the single source of truth for structure and naming. Read it before adding assets.

## Delivery

URL pattern:
```
https://cdn.jsdelivr.net/gh/<org>/<repo>@<ref>/<path>
```
- `<ref>` = a git tag or commit hash, NOT `@main`. Pinning to a tag/hash is the cache-busting mechanism - jsDelivr caches `@main` aggressively, so overwriting a file there can serve a stale version for hours. Always reference a tag or the versioned filename.
- Belt and braces: filenames are also versioned (see below), so even on `@main` a new version = a new URL.

## Hierarchy

```
/assets
  /<brand>            # brand or sub-brand slug, lowercase, no spaces
    /backgrounds      # gradients, body/section backgrounds
    /heroes           # hero panels / title cards
    /logos            # logo variants (full, mono, mark)
    /dividers         # rules, motifs, separators
    /shared           # cross-campaign brand assets reused often
/README.md
/CONVENTIONS.md       # this file
```

Brand slug examples (placeholders until real brands confirmed): `hg`, `hg-dnb`, `hg-house`. Keep slugs short and stable - they live in URLs forever.

## Filenames

Pattern:
```
<brand>-<type>-<descriptor>-<variant>-v<version>.<ext>
```

- `<brand>`   - same slug as the folder (redundant but makes a loose file self-identifying)
- `<type>`    - one of: `bg` | `hero` | `logo` | `divider` | `icon`
- `<descriptor>` - what it is, kebab-case: `gradient-dark`, `title-card`, `mono`, `tour-announce`
- `<variant>` - dimension or context tag: `600w` (email body width), `1200w`, `square`, `mobile`. Optional if only one variant exists.
- `v<version>` - integer, bumped on every visual change. Never overwrite a version; always increment.
- `<ext>`     - `png` (transparency/logos), `jpg` (photographic/gradients where no transparency needed - smaller files)

Examples:
```
hg-bg-gradient-dark-600w-v1.jpg
hg-hero-title-card-600w-v2.png
hg-logo-mono-v1.png
hg-divider-rule-v1.png
```

Rules:
- Lowercase only, kebab-case, ASCII only, no spaces, no underscores.
- Never reuse a filename for different content - bump the version instead. This keeps every URL immutable, which is what makes CDN caching safe.
- Keep each file under 1MB (email reliability rule). Export at the variant width, don't ship oversized.

## Workflow for adding an asset

1. Export from Canva at the target width (e.g. 600px wide for body assets).
2. Compress if needed (TinyPNG / squoosh) to stay under 1MB.
3. Name per the pattern, place in the correct `/<brand>/<type-folder>/`.
4. Commit, then tag the commit (e.g. `git tag assets-2026-06-01` or a semver tag).
5. Build the jsDelivr URL using that tag as `<ref>`.
6. Paste the URL into the email's `<img src>`.

## What does NOT go here

- Anything private: subscriber data, internal docs, contracts, API keys. This repo is public.
- Live email HTML with real tracking links (keep those in the ESP or a private repo).


## Note: source images
Raw input photos (un-composited) go in assets/<brand>/source/. Finished heroes
built by build_hero.py go in assets/<brand>/heroes/.
