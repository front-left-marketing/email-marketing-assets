# Front Left - Email Asset Store

Public asset repo for marketing email images, served via jsDelivr CDN.

## Quick use

URL pattern (pin to a tag, never @main):
```
https://cdn.jsdelivr.net/gh/<org>/<repo>@<tag>/assets/<brand>/<folder>/<file>
```

See CONVENTIONS.md for the full naming and hierarchy spec. Read it before adding files.

## Setup (one time)

1. Create a new PUBLIC repo on GitHub.
2. From this folder:
   ```
   git init
   git add .
   git commit -m "Initial asset repo scaffold"
   git branch -M main
   git remote add origin https://github.com/<org>/<repo>.git
   git push -u origin main
   git tag assets-init && git push --tags
   ```
3. Test a URL in a browser before using it in an email.

## Structure

assets/<brand>/{backgrounds,heroes,logos,dividers,shared}

`hg` is a placeholder brand slug. Add real brand slugs as folders when brand packs land.
