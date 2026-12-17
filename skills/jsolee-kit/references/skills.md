# Skills catalog

What the kit points to and where it comes from. `install.sh` installs the core set (marked ★). `install.sh --all`, or `/jsolee-kit:setup` from the plugin, installs the rest too, except onetake, gbro-collage-broll, Fresnel, anymachine and the plugins section. One at a time: `npx skills add <repo> --skill <name> -g -a claude-code`. For UI skills not listed here, [ui-skills.com](https://www.ui-skills.com) ranks them by installs (`npx ui-skills`, or its MCP server).

## Design and UI

| Skill | Repo | Use |
|---|---|---|
| ★ impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design vocabulary: shape, critique, audit, polish, bolder/quieter |
| ★ design-taste-frontend | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Anti-slop art direction with variance / motion / density dials |
| frontend-design | [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's own: plan a small token system, check it against the brief and revise whatever any similar page would get, then build. Its list of AI defaults is folded into the kit's default look |
| ★ antialgorithm | [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm) | Names the default pick in one line and moves off it for a reason taken from the project: names, copy, ideas, posters, UI. Rolls a seed when the brief is thin and logs each escape so it doesn't become the next default. The kit's house rules win over its seeds. Its scripts need Python 3; `check.py` also needs numpy, Pillow and `rsvg-convert` |
| ★ hallmark | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Builds a page from its job in one of fifty materials, with real photos, then lints it in a real browser; `/hallmark audit` and `/hallmark redesign` for pages that exist. The browser checks need `npm i -g puppeteer-core` and Chrome |
| ★ jury | [juliobsz/skills](https://github.com/juliobsz/skills) | Scores any site the way an Awwwards jury would (design 40 %, usability 30 %, creativity 20 %, content 10 %), from screenshots and measurements alone. The last check of the gallery pass |
| awwwards | same repo | Builds an award-style site from one line. It skips the kit's direction step: fine for a portfolio or a launch, then judge it with `jury` |
| clone-site, remix-site (with dom-clone and shader-extract, which clone-site drives) | [cth9191/site-clone](https://github.com/cth9191/site-clone) | A measured teardown of a live page (`TEARDOWN.md`, tokens, exact motion values) and a pixel-checked rebuild. Use `--analyze-only` to learn from a reference; never ship someone else's page. Install: clone the repo, then `cp -r site-clone/skills/* ~/.claude/skills/` |
| ★ humanizer | [blader/humanizer](https://github.com/blader/humanizer) | Rewrites text that reads as AI-written, built on Wikipedia's Signs of AI writing, without changing what it says. The copy pass in step 06 |
| checklist-design | [Checklist-Design/skills](https://github.com/Checklist-Design/skills) | 100+ checklists by page, component and flow (checkout, login, onboarding, settings). `audit` walks the one that matches a screen item by item and says which gaps matter; `critique` gives an opinion. It reviews what renders: a screenshot, a URL or localhost. Step 06 |
| ★ emil-design-eng | [emilkowalski/skills](https://github.com/emilkowalski/skills) | UI polish and animation decisions (Emil Kowalski) |
| ★ ui-ux-pro-max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Styles, palettes, font pairings by product type |
| ★ brand | same repo | Brand voice, visual identity, messaging, style guides |
| ★ design | same repo | Logo generation (needs `GEMINI_API_KEY`), corporate identity, icons, social images |
| ★ banner-design | same repo | Social covers, ads and hero banners |
| ui-styling, design-system, slides | same repo | Tokens, component styling, HTML slides |
| ★ logo-design | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | Logo principles and process, 1,400+ real SVG logos to study, test sheets, and the favicon and app-icon set |
| ★ ios-icon-gen | affaan-m/ECC | iOS app icons from SF Symbols or Iconify |
| aso | [alexszczurek/before-skills](https://github.com/alexszczurek/before-skills) | App Store listings: name, subtitle, keyword field, screenshots, icon, from the team behind before.click |
| ★ web-design-guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Vercel interface checklist |
| ★ make-interfaces-feel-better | [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | Concrete design-engineering details |
| ★ frontend-a11y, accessibility | affaan-m/ECC | WCAG 2.2 for React / Next.js and native |
| liquid-glass-design | affaan-m/ECC | iOS 26 Liquid Glass in SwiftUI |
| ★ frontend-slides | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | Slide decks as web pages |

## Interfaces

By Jakub Krehel, who writes the [Interfaces](https://interfaces.dev) magazine. `install.sh` installs all sixteen.

| Skill | Repo | Use |
|---|---|---|
| ★ better-interface | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | One ranked review across accessibility, layout, writing, typography, color, UI polish and motion |
| ★ better-accessibility, better-colors, better-layout, better-motion, better-typography, better-ui, better-writing | same repo | The same review one area at a time, with exact values |
| ★ interface-review | same repo | Reviews a branch or pull request for the interface problems it introduced |
| ★ explain-interface | same repo | How a site, an effect or an animation was built, from a URL or a screenshot |
| ★ build-design | same repo | UI from a Figma file or an image, with the project's own tokens and components |
| ★ state-machine, break, variant | same repo | Every state of a component on a throwaway page, a stress test, and variants to pick from |
| ★ afk, upskill | same repo | Only when you ask: `afk` works on a local branch while you're away and never pushes; `upskill` studies your past sessions and proposes skills and hooks |

## Email

| Skill | Repo | Use |
|---|---|---|
| ★ react-email | [resend/resend-skills](https://github.com/resend/resend-skills) | Build email templates with React components |
| ★ email-best-practices | same repo | Deliverability, compliance, transactional and marketing patterns |
| ★ resend | same repo | Send, receive and manage email through the Resend API |

## Motion and video

| Skill | Repo | Use |
|---|---|---|
| ★ gsap-* (8 skills) | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | Official GSAP: core, timeline, ScrollTrigger, React, plugins |
| ★ motion-foundations, motion-patterns | affaan-m/ECC | Motion (framer-motion) tokens and patterns |
| motion-advanced | affaan-m/ECC | Drag, gestures, SVG drawing, `useAnimate` |
| ★ hyperframes, hyperframes-cli | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML rendered to video |
| remotion-video-creation | affaan-m/ECC | Video in React with Remotion |
| animate | [cth9191/animate](https://github.com/cth9191/animate) | Short videos drawn in code on one canvas, in seven styles (cut paper, crosshatch, riso, sketchbook, math, pixel, isometric) or one matched from your references, with story, look and storyboard check-ins. Needs Playwright and ffmpeg. A plugin: `claude plugin marketplace add cth9191/animate`, then `claude plugin install animate@animate` |
| oil-motion | [oil-oil/oil-motion](https://github.com/oil-oil/oil-motion) | Scroll, cursor, drag or tilt driving a subject that changes (a product opening into an exploded view, a face that follows the cursor), made from AI-generated video frames. Needs an AI video generator. Docs in Chinese, with an English README |
| lemo-opuscar | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 66 film styles made in code (watercolor, ukiyo-e, satellite briefing, documentary), narrated and scored, with no video model. A plugin: `claude plugin marketplace add lemomo-ai/lemo-opuscar`, then `claude plugin install lemo-opuscar@lemolab`. It keeps its library in `~/lemo-opuscar` and updates it from GitHub on every run |
| onetake | [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | Launch films and feature demos in one continuous take, with a script that fails any beat that just replaces the last. **Noncommercial licence**: a film for a client or a business needs onetake Pro. Install: `git clone https://github.com/feitangyuan/onetake ~/.claude/skills/onetake` |
| gbro-collage-broll | [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | 5-second halftone paper-collage B-roll for vertical reels, approved in three steps: the idea in words, a still, then the video. Built for Codex: the still needs Codex's `image_gen` and the video a billed `GEMINI_API_KEY`. Docs in Chinese |
| fresnel (MCP server) | [Fresnel](https://fresnel.jsolee.workers.dev), Joan's own Mac app | 3D device mockups and product films of a live app, directed from Claude. The first choice for mockup videos. Install it from its site, then `claude mcp add --scope user fresnel -- /Applications/Fresnel.app/Contents/MacOS/fresnel mcp` |
| ★ manim-explainer-video | this repo, [`skills/manim-explainer-video`](../../manim-explainer-video/SKILL.md) | Narrated 3Blue1Brown-style explainers on any topic, 6 to 20 minutes: a grilling session, storyboard, Manim scenes in 2D and 3D, ElevenLabs narration synced word by word, a 4K render with frame review and a YouTube package. Needs Manim, MacTeX and an ElevenLabs key |

## 3D

| Skill | Repo | Use |
|---|---|---|
| blender-by-parts, blender-to-web | [cth9191/blender-to-web](https://github.com/cth9191/blender-to-web) | Agents build a detailed model in Blender from a file of numbers, then take it to a live Three.js page where you can drag, recolor and pull it apart. Needs Blender 5, Python with Pillow, and Node |
| anymachine | [apekshik/anymachine](https://github.com/apekshik/anymachine) | Not a skill but a pipeline an agent follows: working machines (hinges, hydraulics, rigs) built in Blender Python from a reference image. Pair it with `blender-to-web` to put one on a page |

## Stack

| Skill | Repo | Use |
|---|---|---|
| ★ vercel-react-best-practices | vercel-labs/agent-skills | Vercel React / Next.js performance rules |
| ★ react-patterns, react-performance | affaan-m/ECC | Hooks, server/client boundaries, Suspense |
| ★ prisma-patterns | affaan-m/ECC | Schema, queries, transaction and serverless traps |
| ★ react-native-patterns | affaan-m/ECC | Expo Router, TanStack Query, lists |
| postgres-patterns, database-migrations | affaan-m/ECC | Postgres and migrations |
| swiftui-patterns, swift-concurrency-6-2 | affaan-m/ECC | iOS |
| ★ error-handling | affaan-m/ECC | Typed errors, retries, user-facing messages |
| ★ conventional-commit-review | affaan-m/ECC | Commit messages |

## Workflow

| Skill | Repo | Use |
|---|---|---|
| ★ brainstorming, systematic-debugging, verification-before-completion | [obra/superpowers](https://github.com/obra/superpowers) | Think before building, debug with method, prove it works |
| writing-plans, executing-plans, test-driven-development, using-git-worktrees | obra/superpowers | Plan and execute larger changes |
| fullstack-guardian, spec-miner, the-fool, debugging-wizard | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | Specialist roles |
| create-plans, debug-like-expert, create-agent-skills | [glittercowboy/taches-cc-resources](https://github.com/glittercowboy/taches-cc-resources) | Planning and skill authoring |
| gsd (Get Shit Done) | [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | Phase-based project execution |
| obsidian-markdown, json-canvas, obsidian-bases | [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | Writing to an Obsidian vault (Dev-Brain) |
| skill-creator, docx, pdf, pptx, xlsx | [anthropics/skills](https://github.com/anthropics/skills) | Authoring skills, office files |

## Plugins (install with `/plugin` inside Claude Code)

| Plugin | Marketplace | Use |
|---|---|---|
| ponytail | `DietrichGebert/ponytail` | "Lazy senior dev": shortest working diff, no speculative code |
| ECC (agents, commands, hooks) | `affaan-m/ECC` | Reviewers and build resolvers per language (`/react-review`, `/review-pr`) |
| claude-mem | `thedotmack/claude-mem` | Memory across sessions |
| figma | `claude-plugins-official` | Figma's MCP server and skills: build in Figma from code or a description, Figma to code, SwiftUI both ways, Code Connect. `claude plugin install figma@claude-plugins-official`; skip it if Figma is already connected in claude.ai |
