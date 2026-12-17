---
name: jsolee-kit
description: Joan's frontend and fullstack working kit. Which skill to reach for at each step of UI work, where to pull visual references (section galleries, motion and 3D sites), and the house rules that keep interfaces from looking AI-generated. Use when starting or redesigning a landing page, app screen or component; when asked for inspiration, references, "wow factor" or "make it not look AI-made"; when designing an email, a logo or a brand identity; or when choosing between design, animation and stack skills.
---

# jsolee-kit

How we build interfaces: direction first, real references, one signature moment, then polish and audit. Stack: TypeScript, Next.js App Router, React, Prisma + Postgres/Supabase, Expo or SwiftUI for mobile.

## Workflow

1. **Direction before code.** Read `PRODUCT.md` / `DESIGN.md` if the repo has them. For an app, name its genre first with [references/apps.md](references/apps.md). Write three directions that differ in type, color and layout, each from something true about this product. Throw away the first one you thought of: it's the default. `antialgorithm` makes that a method: it names the default in one line, rolls a seed when the brief is thin, and logs each escape so the next one doesn't repeat it; the house rules below win over its seeds. Keep the one a competitor couldn't wear and name it in one line. Then fix the register (brand page vs product UI), one committed color, a type pair. Pick one all-round design skill: `impeccable` when the site already exists (it iterates live in the browser), `design-taste-frontend` for a bolder page built on big images, `hallmark` to start from one of fifty materials.
2. **Pull 2-3 references per section** from [references/inspiration.md](references/inspiration.md). Say what you take from each one (layout, rhythm, type, motion). Never copy a page. To see how one is built, `explain-interface` or a measured teardown with `/clone-site <url> --analyze-only`; never ship the clone.
3. **Build** with the stack skills (see map below). For a component, background or texture, check the libraries in [references/inspiration.md](references/inspiration.md) before drawing it from scratch.
4. **One signature motion moment**, not everything moving. GSAP for scroll and timelines, Motion for component state. Honor `prefers-reduced-motion`; anything looping more than 5 s gets a pause control (WCAG 2.2.2).
5. **Polish** with `emil-design-eng` and `make-interfaces-feel-better`, then the `web-design-guidelines` checklist. For a client-facing page, then take it to gallery level with [references/gallery.md](references/gallery.md) and score it with `jury`.
6. **Audit**: `impeccable` audit or `/hallmark audit`, `frontend-a11y`, `checklist-design audit` against the checklist for that page type, a copy pass with `humanizer`, then the 20 signals in [references/slop.md](references/slop.md) and the finish checklist in [references/finish.md](references/finish.md) (share tags, frame rate, eased gradients, focus ring, `svh`).

## Skill map

| Need | Reach for |
|---|---|
| Art direction, critique, audit, polish | `impeccable`, `design-taste-frontend`, `hallmark`; `antialgorithm` for any choice left open (a name, an idea, a layout) |
| Palettes, type pairings, UI styles by product type | `ui-ux-pro-max`; `better-colors` to name tokens and measure contrast |
| Micro-interactions, feel, details; Vercel's checklist | `emil-design-eng`, `make-interfaces-feel-better`, a menu of 18 with web and SwiftUI recipes in [references/micro.md](references/micro.md); `web-design-guidelines` |
| Scroll, timelines, text/SVG animation | `gsap-scrolltrigger`, `gsap-timeline`, `gsap-react`; `oil-motion` when the subject itself must change (a product opening into an exploded view) |
| Component and page transitions in React | `motion-foundations`, `motion-patterns` |
| Accessibility | `frontend-a11y` |
| One ranked review of a screen, a flow or a PR; a score the way an Awwwards jury gives it | `better-interface`, `interface-review` (Interfaces); `jury` |
| An award-style site from one line (portfolio, launch) | `awwwards`: it skips step 1, so judge it with `jury` after |
| Copy that sounds like a person | `humanizer`, `better-writing` |
| How a site, effect or animation was built | `explain-interface`; `clone-site <url> --analyze-only` for a measured teardown; `remix-site` only to make your own clone yours |
| Every state of a component, a stress test, variants | `state-machine`, `break`, `variant` |
| Native iOS (SwiftUI): screens, Liquid Glass, accessibility | [references/apps.md](references/apps.md) for the genre, [references/native.md](references/native.md) for feel, rewards and simulator proof, then `swiftui-patterns`, `liquid-glass-design`, `accessibility`; audit from simulator screenshots in light and dark |
| React / Next.js, Prisma, Expo code | `react-patterns`, `vercel-react-best-practices`, `prisma-patterns`, `react-native-patterns` |
| Launch video or motion piece from HTML | `hyperframes`; `onetake` for one continuous take (noncommercial licence: say so before using it for a business) |
| 3D device mockups and product films of a live app | Fresnel, through its `fresnel` MCP server (Joan's own Mac app; the first choice when it's installed), otherwise Ultramock |
| Explainer or short film: narrated in 3Blue1Brown style (6 to 20 min), or drawn | `manim-explainer-video` (ships with this kit; needs Manim, MacTeX and an ElevenLabs key); `animate` (cut paper, riso, math, pixel), `lemo-opuscar` (plugin) |
| A real 3D object, built in Blender | `blender-by-parts` builds the model, `blender-to-web` puts it on the page; when it is the brand and moves, breaks or is touched, draw it live: [references/realtime-3d.md](references/realtime-3d.md) |
| Slide deck in the browser | `frontend-slides` |
| Emails: transactional, lifecycle, launches | [references/email.md](references/email.md), then `react-email`, `email-best-practices`, `resend` |
| Logo and brand identity | [references/brand.md](references/brand.md), then `logo-design`, `brand`, `design`, `banner-design`, `ios-icon-gen` |
| App Store listing and screenshots | `aso`, with before.click from [references/inspiration.md](references/inspiration.md) |
| Plan, debug, verify | `brainstorming`, `systematic-debugging`, `verification-before-completion` |

Full catalog with source repos: [references/skills.md](references/skills.md).

## The default look

Left alone, today's models converge on one look. If your work could wear it, start over, unless the brand truly calls for it:

- A warm off-white background (`#f5f3ee` and friends), ruled lines or paper grain, a terracotta accent (`#d97757`, Claude's own color).
- A serif headline with one phrase in italics or underlined by hand.
- Tiny mono captions, numbered eyebrows, hairline rules, one vermilion dot or underline.
- Nav, headline left, blurb right, an app mockup in a card below.
- Geist, Geist Mono, Inter, Newsreader, Fraunces, Instrument Serif, DM Mono, Schibsted Grotesk, Space Grotesk.
- The usual escapes are defaults too: a flat yellow field with a black grotesk; near-black (`#0b0b0b`, `#111`) with one acid-green or vermilion accent; a broadsheet of hairline rules, zero radius and dense columns. So is the escape you used last time.
- Its newer ornaments: dithered or halftone images, ASCII art, a rounded tile behind every icon, mesh-gradient backgrounds, meta joined with middle dots (A · B · C), a `→` after every link.

## Commit, at the right volume

Make it obvious from across the room, as loud as the business needs. Loud is for launches: a bakery sells appetite, a clinic trust, a bar a night out.

- One move you can say in five words, big enough to carry the page: a full-bleed photo or color field, display type above 120 px, a layout that breaks nav-hero-cards, the product filling the first screen.
- Real material first: photos of the product, the place or the people, and the real interface. Never decoration standing in for them.
- One working thing, not a picture of it: a calculator, a live demo, a control that changes the page.
- Type from a specific place: a foundry, an era, a sign, a manual. Not the first font that comes to mind.

## House rules (the anti AI look)

- No gradient text, no gradient buttons mixing two brand colors.
- No glassmorphism or `backdrop-filter` as decoration; only for legibility over busy backgrounds.
- No pills or tags around words that aren't controls. No eyebrow above every heading; SaaS pill eyebrows (`bg-color/8` + `border-color/18`) least of all.
- No colored shadows. Cards `0 1px 3px rgba(0,0,0,0.03)`, elevated `0 8px 40px rgba(0,0,0,0.08)`.
- No nested cards, no colored side-stripe borders, no `rounded-full` cards or `rounded-[2.5rem]` bubbles.
- No bouncy or elastic easing. Ease-out exponential only.
- No indigo-only palette, no decorative radial-gradient blobs on every hero.
- No `font-black` / `font-extrabold` on UI text, no bold descriptions. One family, two weights. Tracking 0 below 48 px; display type `-0.01em` to `-0.02em`.
- One accent for interactive elements, and a small named palette in solid colors, not opacity ladders. Group with space before borders and dividers; when a border is needed, one solid neutral.
- Hover lifts (`-translate-y-0.5`) instead of color swaps. No uppercase button labels.
- No em dashes in UI copy. No period at the end of headings, buttons or labels. No all-caps subtitles.
- Mono only for code and figures. Section numbers only for real steps.

## Before shipping a landing

- The hero headline fits in two lines at 1440 px and the hero shows the actual product.
- Sections do not all open with the same eyebrow + giant title + subtitle block.
- No invented testimonials, logos, ratings or metrics. Prices, trials and structured data match billing.
- Skip link, focus states, `translate="no"` on brand and person names, non-breaking spaces in units, `scroll-margin-top` on anchors, `touch-action` and `overscroll-behavior` where scroll is custom.

## Motion tokens

| Name | Value | Use |
|---|---|---|
| Smooth out | `cubic-bezier(0.25, 0.4, 0.25, 1)` | General reveals |
| Expo out | `cubic-bezier(0.22, 1, 0.36, 1)` | Hero entrances, emphasis |
| GSAP | `power3.out` / `power4.out` | Card entrances / text reveals |

Reveal: `opacity 0 → 1`, `y 32 → 0`, 0.7 s, once, viewport margin `-80px`.
