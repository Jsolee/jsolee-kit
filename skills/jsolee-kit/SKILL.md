---
name: jsolee-kit
description: Joan's kit for interfaces that look art-directed and finished, not AI-generated. Gives the working method (idea, material, build, look and fix), the finish bar, the default look to avoid, and where to find references and specialist skills. Use when building, redesigning or polishing any landing page, website, app screen, dashboard, component or email; when asked for inspiration, "wow factor" or "make it not look AI-made"; for a logo or brand identity; or when choosing between design, animation and stack skills.
---

# jsolee-kit

Make the visuals look better than the brief asks for. Clean, correct and plain is what you do without this kit; here that is the floor. Aim for a page a good studio would put in its portfolio: rich, specific to this subject, finished up close. Spend the extra effort on the picture and on the finish, not on more sections.

The user's brief, brand and existing design system win over everything below.

## 1. Decide before code

Write four lines, then build:

- **Idea.** The one picture, object or moment from this subject's own world that explains the product before anyone reads. Look for the moment the product is needed, not a success message. If a competitor could use it, find another. Best of all is a picture people use: touching it answers their question or starts the action.
- **Material.** How that picture gets made: real photographs (check that they load and show the right thing), a detailed illustration in SVG, canvas or 3D, or the real interface working. Large type on flat color is not a picture. Choose the technique you can finish flawlessly: a simple drawing done well beats an ambitious render that looks fake.
- **Color.** One color that owns the page, one or two that support it, neutrals that belong with them. Strong color goes where someone has to look or act, never on what is already done.
- **Type.** One display face with character for this subject, one quiet text face. Not the first that comes to mind.

## 2. Build it rich

- Draw the main picture as an illustrator would: volume, light, shadow, texture, small true details, correct proportions and a changed state where it tells the story. If it can carry information, let it: the quantity, the fault, the status.
- Make that picture first and look at it alone, at full size. If it isn't convincing after a second pass, change the technique, not the details. Things that give it away: rough cut-outs, drawings pasted over photos, cloned people or objects, muddy renders, hundreds of tiny pieces that buzz. From a distance it should read as one clear shape; on a phone, redraw it simpler.
- One visual language for the whole page: the same kind of image, line, light and palette everywhere. Drop the weakest image instead of shipping it.
- Carry the idea through. It comes back in at least two more places: a diagram, the form, the price, an icon, the logo, an empty state.
- The first screen holds the message, the picture and the main action, on desktop and on phone.
- Give each section its own layout and something to look at. No bare text bands, no dead half-screens.
- In product UI the work comes first: the picture is the data itself or a small piece beside it, and the table, list or form still fills the first screen, more so on a phone. Identity comes from the type, the details and a color system that means something. What needs attention says so in words and has its fix right there. Figures sit next to what they measure.
- Finish every state: hover, focus, pressed, selected, empty, error, done. One signature motion moment, smooth, no bounce, off under `prefers-reduced-motion`.

## 3. Look and fix, twice

Screenshot every viewport of the page, desktop and phone, and open the images. As an art director who didn't make it, name the three weakest things you see, fix them, and look again. Do two full rounds. What usually needs it:

- The picture: crude shapes, wrong proportions, lines, brackets or labels that don't clearly touch what they point at, busy detail behind a form, pieces jammed against an edge.
- Balance: an empty half, one element that swallows the screen, a title so big the proof falls below the fold, too many things stacked in one area. When it's crowded, take one away instead of shrinking them all.
- Emphasis: the loudest thing isn't what matters most; the same fact said twice; controls that don't look like controls.
- The lower half of the page: plainer than the top, or the same block repeated.
- The phone: the main thing below the fold, clipped type, bars eating the screen.

## The default look

Left alone, models converge on these. If one shows up and the brand didn't ask for it, change it:

- Warm off-white background, terracotta accent, serif headline with an italic phrase, paper grain.
- Tiny mono or all-caps labels, an eyebrow over every heading, 01/02/03 numbering, hairline rules everywhere, pills around words that aren't controls.
- Near-black with one acid accent; indigo or purple gradients, gradient text, glass panels, glowing blobs.
- Headline left, blurb right, three equal cards, an icon in a rounded tile.
- Inter, Geist, Space Grotesk, Fraunces, Instrument Serif, Newsreader.
- Em dashes, "A · B · C" lines and a `→` after each link.

## Floor

Contrast AA, visible focus, labels on inputs, targets of 44 px, no sideways scroll from 320 px, real content in the user's language, no invented customers, ratings or metrics. For share tags, performance and the rest before launch: [references/finish.md](references/finish.md).

## When you need more

The method above is enough for most pages. Open one of these only when the task calls for it, and use one skill per need:

| Need | Go to |
|---|---|
| References for a section, component libraries, motion sites | [references/inspiration.md](references/inspiration.md) |
| An app: its genre and patterns; native iOS | [references/apps.md](references/apps.md); [references/native.md](references/native.md), then `swiftui-patterns` |
| Micro-interactions | [references/micro.md](references/micro.md), `emil-design-eng` |
| Scroll or timeline animation; transitions in React | `gsap-scrolltrigger`; `motion-patterns` |
| 3D on the page | [references/realtime-3d.md](references/realtime-3d.md); `blender-by-parts` then `blender-to-web` for a modeled object |
| Improve a site that already exists | `impeccable` |
| Names, slogans, ideas that feel generic | `antialgorithm`, `humanizer` for copy |
| Review or score finished work | `better-interface`; `jury` with [references/gallery.md](references/gallery.md); [references/slop.md](references/slop.md) |
| Email | [references/email.md](references/email.md), `react-email` |
| Logo and brand | [references/brand.md](references/brand.md), `logo-design` |
| Next.js, Prisma, Expo code | `vercel-react-best-practices`, `prisma-patterns`, `react-native-patterns` |
| Video, decks, App Store, anything else | [references/skills.md](references/skills.md), the full catalog |
