# Cloudberry Experiences — Webflow custom code backup

Backup of the custom code behind **cloudberry-experiences.webflow.io**.
The site itself is built and hosted in Webflow; this repository keeps a
versioned copy of the code that lives in Webflow's *Custom code* settings,
so it can be reviewed, compared and restored.

## What is where

| File | Where it goes in Webflow |
| --- | --- |
| `site/head.html` | Site settings → Custom code → **Head code** |
| `site/footer.html` | Site settings → Custom code → **Footer code** |
| `pages/home/head.html` | Home page → Page settings → Custom code → **Inside `<head>` tag** |
| `pages/home/footer.html` | Home page → Page settings → Custom code → **Before `</body>` tag** |
| `pages/experiences/head.html` | Experiences page → Page settings → **Inside `<head>` tag** |
| `pages/experiences/footer.html` | Experiences page → Page settings → **Before `</body>` tag** |
| `published-snapshot/` | Full HTML of the published pages (reference only, not editable source) |
| `design/home-redesign-mockup.html` | Original standalone mockup of the home page redesign |
| `tools/update_from_live.py` | Refreshes this backup from the published site |

## What the custom code does

**Site-wide** (`site/`)
- Swiper slider library and its settings, custom scrollbar styling.

**Home page** (`pages/home/`)
- Hero load reveal: dark curtain with the logo, photo "dawn", title lines rising
  (full intro once per visit, short version on repeat visits, skipped for
  visitors who prefer reduced motion).
- Mobile menu helpers (the open/close toggle itself is a Webflow Interaction,
  *CB mobile menu toggle*; the code closes it on link tap, outside tap or Escape).
- Experiences carousel (`cb-exp` component): season filter, arrows, progress
  line, counter, mouse drag. Same logic as on the Experiences page.
- Scroll reveals, sticky "Why Cloudberry" photo swap, word-by-word lit text,
  parallax photos, solid header on scroll.

**Experiences page** (`pages/experiences/`)
- Booking links (`CB_BOOKING` at the top of the footer code — paste each
  experience's booking URL there).
- Experiences carousel and season filter, experience strip under the header,
  mobile booking bar, photo gallery (reads each section's `data-gallery`
  attribute), scroll reveals and parallax.

## Important class names

The code finds elements by class name. Renaming these in Webflow breaks the
related effect: `cb-hero-img`, `cb-hero-h1`, `cb-card`, `cb-chip`,
`cb-menu`, `cb-menu-btn`, `cb-frame-img`, `cb-step`, `xp-car`, `xp-xp`,
`xp-scene-img`, and the element IDs `xp-car`, `xp-prev`, `xp-next`,
`xp-prog`, `xp-count`, `cb-header`, `cb-lit`.

## Updating the backup

After changing custom code in Webflow and publishing:

```bash
python tools/update_from_live.py
git diff
git commit -am "Update custom code from live site"
git push
```

## Restoring

Open the file you need, copy its whole content and paste it into the matching
Webflow field from the table above, then publish.
