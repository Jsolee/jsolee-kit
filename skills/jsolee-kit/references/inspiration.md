# Inspiration sources

Pick by the section you are designing. Take 2-3 references, name what you borrow from each.

## By section

| Section | Site |
|---|---|
| Whole landing pages | [land-book.com](https://land-book.com), [onepagelove.com](https://onepagelove.com), [awwwards.com](https://www.awwwards.com) (Sites of the Day), [landdding.com](https://landdding.com) (new ones daily, by category) |
| Dark sites | [dark.design](https://www.dark.design) |
| Across websites, brands and motion | [coolest.design](https://coolest.design), [recent.design](https://recent.design) (also launch videos, OG images, app screenshots and icons) |
| Hero sections | [supahero.io](https://supahero.io), [header.design](https://header.design) (prompts for animated heroes: change the direction before you paste one) |
| Navbars | [navbar.gallery](https://www.navbar.gallery) |
| Calls to action | [cta.gallery](https://www.cta.gallery) |
| Footers | [footer.design](https://www.footer.design) |
| Testimonials, social proof | [socialproofexamples.com](https://socialproofexamples.com) |
| Pricing pages | [pricingpages.design](https://pricingpages.design) |
| Product flows: onboarding, checkout, settings | [pageflows.com](https://pageflows.com) (recordings of real apps, paid) |
| Interface components | [collectui.com](https://collectui.com) (use for one component, not a whole style) |
| OG / share images | [ogimage.gallery](https://www.ogimage.gallery) |
| Transactional and marketing email | [reallygoodemails.com](https://reallygoodemails.com) |
| Logos and marks | [logosystem.co](https://www.logosystem.co), [logobook.com](https://logobook.com) |
| The typeface behind a logo | [fontinlogo.com](https://www.fontinlogo.com) (check its Verified or Closest label) |
| Rebrands and brand systems | [underconsideration.com/brandnew](https://www.underconsideration.com/brandnew), [brandingstyleguides.com](https://brandingstyleguides.com) |
| Pitch decks | [deck.gallery](https://www.deck.gallery) |
| Social media posts | [posts.design](https://posts.design) |
| Ads | [adfolio.design](https://adfolio.design) |

## Motion, 3D, components

- [igloo.inc](https://www.igloo.inc): one 3D object that transforms with scroll, HUD labels anchored with lines.
- [motionsites.ai](https://motionsites.ai): motion-heavy sites (for example "Particle Self", a particle bust). Their free [Claude skill](https://github.com/Motionsites-AI/claude-skill) is worth reading for `references/techniques/` (video loops, scroll stories, text motion, Three.js, with code) and the screenshot-and-fix loop in `references/review.md`. Don't install it as is: it ends every reply with an ad for their paid plan, and its examples lean on liquid glass and serif italics.
- [docs.pmnd.rs](https://docs.pmnd.rs): React Three Fiber and drei docs.
- [transitions.dev](https://transitions.dev): essential UI transitions for web apps, to copy or to use through its [skill](https://github.com/Jakubantalik/transitions.dev). Free and paid.
- [storytold/effectcraft](https://github.com/storytold/effectcraft): open source motion graphics and compositing.
- [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos): code-rendered videos and the prompts behind them. The impressive ones are Three.js + shaders, canvas effects and long, iterated prompts.

## Component and asset libraries

Take one component, background or texture into a page you've already designed. Don't let a library pick the style: run what you take through the default look and the house rules.

- [21st.dev](https://21st.dev): React components and backgrounds to drop in.
- [Arc UI](https://uiarc.dev): animated React components and blocks for shadcn and Next.js. Add them with the shadcn CLI or through its MCP server. Free components and a paid Pro tier.
- [Bencho](https://bencho.dev): interactive React components and micro-interactions, live, to explore and tweak before you take them.
- [HorizonX](https://horizonx.so): animated shader backgrounds, textures, mockups, Figma UI kits and React components, with an MCP server. Free and paid.
- [Grainient](https://grainient.supply): gradients, animated gradients, grainy textures and a shader tool. Free and paid. One gradient as the signature moment, never one behind every section.
- [Aceternity UI](https://ui.aceternity.com): 200+ copy-paste React components, blocks and templates with Tailwind and Motion. Free and paid. Many of its effects (aurora, spotlight, background beams, glowing borders) are the gradient-and-glow look the house rules ban: take the mechanics, not the look.
- [ObsidianUI](https://obsidianui.dev): open source React and Tailwind components, blocks and landing templates.
- [Jiro](https://jiro.build): 1,500+ real designs, each with a prompt and its source code. Free and paid.
- [Backgrounds Supply](https://backgrounds.supply): backgrounds, wallpapers and gradients, plus a Gradient Lab that exports PNG or MP4. Free and paid. Same rule as Grainient: one as the signature moment.
- [uberdesigner](https://uberdesigner.ai): website templates and UI components, each with a prompt for Claude, Codex or Cursor, the project and a Figma file. Free prompts with an account, paid for more. A template is everyone's starting point: change the direction before you ship it.

## Tools for visuals

- [Fresnel](https://fresnel.jsolee.workers.dev): **the first choice for mockup videos.** Joan's own Mac app: real screenshots and 60 fps recordings of a live app in 3D devices, lit like a product and cut into a film, directed from Claude through its `fresnel` MCP server. Templates, camera moves, a `check` before every render, and exports from H.264 to ProRes, GIF and WebP.
- [animos](https://animos.app): animation templates for showing a design. Drop in images or video, tweak, and export MP4 or WebM in the browser.
- [Ditther](https://ditther.com): photo and video effects (dithering, halftone, pixel art, ASCII and 160+ more), up to 4K. Free and paid. Its MCP server for Claude comes with Pro.
- [Ultramock](https://www.ultramock.io): app and site screens turned into 3D mockups and launch videos, with a Chrome extension that captures a tab. Free and paid. Its MCP server, in beta, comes with Pro.

## Guidelines

- [Vercel Web Interface Guidelines](https://vercel.com/design/guidelines) ([repo](https://github.com/vercel-labs/web-interface-guidelines)).
- [Interfaces](https://interfaces.dev): a design engineering magazine by Jakub Krehel on animation, typography, layout and color. Some issues are free. Its skills are in [skills.md](skills.md).
