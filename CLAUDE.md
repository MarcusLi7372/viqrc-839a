# 839A team website

Public site for VEX IQ team 839A. Static HTML, CSS and JS: no framework, no build step. Vercel deploys `main`.

## Files
- `index.html` is the whole live site, with its CSS and JS inside. It is large, so search for the part you need.
- `about.html`, `season.html`, `community.html` and `sponsors.html` only redirect to it.
- `style.css` and `admin.js` are leftovers that no page loads.
- `assets/i18n.js` holds translations, `assets/data/team.js` holds team content.
- `assets/data/rank*.json` and `donations.json` are written by GitHub Actions (`scripts/*.py`). Don't edit them by hand.
- `mockups/` and `docs/prd.md` are old planning files, not the live site. The PRD's Astro/Next.js stack was never used.

## Content rules (this site is public)
- High-level only: say that a mechanism exists or was rebuilt, never how it works. No practice routes, test data or engineering notebook content.
- No photos or CAD of the current robot in detail. Robots shown get a light blur.
- First names only. No ages or grades. Every photo needs a parent's OK, and no other kids' faces.
- Check awards and rankings against events.vex.com before publishing them.
- Robot names appear without their letter.

## Working here
- Bots push to `main` every few hours: run `git pull --rebase` before pushing.
- Changing visible text? Update its entries in `assets/i18n.js` too.
- Keep the public view counter working.
- Check phone (390px) and desktop (1300px) in a real browser: no console errors, no sideways scroll. Then commit and push to `main`.
