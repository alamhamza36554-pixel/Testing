# Oneleg — Premium Logistics & Freight Forwarding Site

A dark-themed, animation-driven single-page marketing site (plus an insights
index) for a freight forwarding group. Built with Next.js 14 (App Router),
Tailwind CSS, GSAP + ScrollTrigger and Lenis smooth scrolling.

## Getting started

```bash
npm install
npm run dev      # http://localhost:3000
npm run build    # production build
npm start        # serve the production build
```

## Stack

- **Next.js 14** (App Router, TypeScript)
- **Tailwind CSS** — design tokens in `tailwind.config.ts` (ink `#0A0A0A`,
  muted `#9A9A9A`, accent `#2B6BFF`)
- **GSAP + ScrollTrigger** via `@gsap/react` (`useGSAP` with proper cleanup)
- **Lenis** for smooth scrolling, driven by GSAP's ticker (`lib/SmoothScroll.tsx`)
- **SplitType** for masked line reveals on headings (`lib/useHeadingReveal.ts`)

## Structure

- `app/page.tsx` — section order 1→15 exactly as specified
- `app/insights/page.tsx` — insights index with category filter sidebar
- `components/` — one component per section
- `lib/gsap.ts` — plugin registration, shared `matchMedia` conditions, batch reveal helper
- `lib/data.ts` — all copy/content in one place

## Signature scroll scenes (pinned + scrubbed)

1. **Truck assembly** (`StatsTruck.tsx`) — cab drives in, reach stacker
   delivers the container onto the chassis, wheels rotate, speedometer reads
   scroll velocity.
2. **Crane stacking** (`Reliability.tsx`) — overhead trolley picks up and
   stacks three containers as you scroll.
3. **Plane through clouds** (`WhyUs.tsx`) — top-down plane climbs through
   parallax cloud layers with a blur trail.

All three run only on `min-width: 768px` with motion allowed; mobile and
`prefers-reduced-motion` get simple fade/slide variants (no pinning, no scrub).

## Placeholder assets

Everything in `public/assets/` is a generated placeholder (cutout PNGs for the
truck, containers, crane, plane, ship, clouds and the dotted world map, plus
gradient JPGs for photos). Replace them with real artwork keeping the same
filenames:

`truck-cab.png, truck-container.png, wheel.png, reach-stacker.png,
container-white.png, container-blue.png, container-orange.png, crane-rail.png,
crane-trolley.png, plane-top.png, ship-top.png, cloud-1.png, cloud-2.png,
world-map-dots.png`

The ocean section looks for `public/assets/ocean.mp4` (looping wave video).
Until you add one it falls back to an animated gradient + poster image.

Image optimization is disabled (`images.unoptimized`) while placeholder assets
are in use — re-enable it in `next.config.mjs` once real, pre-sized artwork
lands.

## Notes

- The full preloader plays once per browser session (`sessionStorage` flag).
- Grain overlay, glows and 1px hairline dividers are utilities in
  `app/globals.css`.
- Animations use transform/opacity only; `will-change` is applied to the
  scrubbed elements.
