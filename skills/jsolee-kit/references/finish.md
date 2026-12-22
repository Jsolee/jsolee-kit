# The finish checklist

What a model skips, and what makes a coded page or screen look coded. A list that went around in December 2026 as a prompt ("I don't want my site to look vibe-coded"), checked and put into rules. Run it before launch, after the 20 signals in [slop.md](slop.md). Each line is one thing you can see or measure.

| # | Check | Web | SwiftUI |
|---|---|---|---|
| 1 | Alignment | Lay a grid overlay on the page while you build and look for edges that almost line up | `.border` on the stack, or the view debugger; one spacing scale |
| 2 | Share tags | `description`, `og:title`, `og:description`, `og:image` (1200 × 630, with width, height and alt), `twitter:card` and its image, `canonical`, `theme-color`, `og:locale` | n/a |
| 3 | Frame rate | Nothing under 24 fps, aim for 60. Animate transform and opacity only. Measure frame time and lower the pixel ratio when it is slow, not the motion | Instruments; cap the pixel count of Metal views |
| 4 | One hue | Every neutral, shadow and border leans toward the brand hue | The same: no pure `.gray` next to a tinted palette |
| 5 | Buttons never wrap | `white-space: nowrap` with a sensible min width; check at 320 px | `.lineLimit(1).minimumScaleFactor(0.75)` once, in the button style |
| 6 | Eased gradients | Fades with 6 or 7 stops that follow an ease, not two stops (the straight ramp shows a band). Masks too | `Gradient` with computed stops |
| 7 | Numbers | `font-variant-numeric: tabular-nums`, and `slashed-zero` in code | `.monospacedDigit()`; `.contentTransition(.numericText())` when they change |
| 8 | Fade as one | Fade the container, not each child, or the overlaps show through | `.compositingGroup()` before `.opacity` |
| 9 | Highlights | A marker highlight sticks out past the text: padding and `box-decoration-break: clone`, with a negative margin so the text stays aligned | n/a |
| 10 | Your design system | Tokens only: colors, spacing, radii. No one-off values | `Theme.swift` and nothing else |
| 11 | Focus ring | Never `outline: none` without a replacement. `:focus-visible`, offset 2 or 3 px | Keyboard and Switch Control focus stays visible |
| 12 | Nothing scrolls sideways | `overflow-x: clip` on the body, and fix the cause, checked at 320 px | No view wider than the screen |
| 13 | Thin type | Under 16 px, weight 450 or more. Light weights only on display sizes | No `.light` or `.thin` on small text |
| 14 | Urgency in words | Color and an icon and a word ("Last seconds"). Red alone says nothing to some | The same |
| 15 | Viewport units | `svh` / `dvh`, not `vh`, so the browser bars don't make the page jump | n/a |
| 16 | Shadows | On a colored background, tint the shadow with that background. On near-black, black is right. Never a gray shadow on a color | Glow in the stone's color on its own card |
| 17 | Quotes | Hang the opening quote mark outside the text (`hanging-punctuation: first`, or a negative `text-indent`) so the edge stays straight | n/a |
| 18 | Balance | `text-wrap: balance` on headings, `pretty` on paragraphs | `.multilineTextAlignment(.center)` plus a line limit |
| 19 | Motion respects the user | `prefers-reduced-motion`, and a pause for anything that loops over 5 s | `accessibilityReduceMotion` in every animation you add |

## House values

Joan's defaults when the project has no design system of its own. A brand, or an idea that needs something else, wins.

- **Shadows on white:** cards `0 1px 3px rgba(0,0,0,0.03)`, elevated `0 8px 40px rgba(0,0,0,0.08)`. A colored shadow is for a colored field.
- **Type:** tracking 0 below 48 px, `-0.01em` to `-0.02em` on display. No `font-black` on UI text. No period at the end of a heading, button or label.
- **Surfaces:** no cards inside cards, no colored side stripes, no `rounded-[2.5rem]` bubbles. Solid colors, not opacity ladders. Space before borders.
- **Hover:** lift (`-translate-y-0.5`) instead of swapping color.
- **Easing:** `cubic-bezier(0.25, 0.4, 0.25, 1)` for reveals, `cubic-bezier(0.22, 1, 0.36, 1)` for hero entrances, `power3.out` or `power4.out` in GSAP. Reveal: `opacity 0 → 1`, `y 32 → 0`, 0.7 s, once.
- **Before a landing ships:** the headline fits in two lines at 1440 px; prices, trials and structured data match billing; skip link; `translate="no"` on brand and person names; non-breaking spaces in units; `scroll-margin-top` on anchors.

## Publishing

On Cloudflare, `wrangler pages project create` now creates a Worker (a `workers.dev` address carrying the account name). For a clean `name.pages.dev`, create it once with `--force`, then `wrangler pages deploy <dir> --project-name <name>`.
