# Devine Self Storage — devineselfstorage.net (Corvane Systems)

Static multi-page site. No build step required by Netlify — deployable as-is.

## Structure
- All pages are pre-built HTML in folders (`/pages/rent/index.html`, etc.)
- `build.py` regenerates every page from config (locations, portals, units, photos)
- `_redirects` handles /pages/colonial-parkway -> /pages/rent (301)

## Workflow
- `draft` branch = staging (branch deploy, 0 credits): draft--SITENAME.netlify.app
- `main` branch = production (15 credits per deploy)
- Iterate on draft, merge to main only for approved batches

## Netlify settings
- Build command: (none) · Publish directory: /
- Branch deploys: enable for `draft`
- Forms: enable detection; notifications -> 1genebuckner@gmail.com + Admin@corvanesystems.com

## Pre-launch TODO
- Swap portal-root rent links for Storable Unit Table links (in build.py PORTALS/config)
- Verify unit sizes per facility (#2/#3) once inside portals
- Facility #2 front photo from Gene (replaces facility-2-placeholder.jpg)
- Carry over blog article text; discover remaining ~6 blog post slugs
- DNS flip via Storable only after Gene approval
