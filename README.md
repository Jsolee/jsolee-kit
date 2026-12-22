<a href="#quick-start">
  <img alt="jsolee-kit, a Claude Code skill and mods: interfaces that fit the business, not the default AI look. Below the install command, six of comunitat's pixel crabs in costume: Claude's subagents at work. Beside the title, the six example pages on a tilted wall: a bakery's awning, an invoicing app, a wine bar, a fibre co-op's map and a dental front desk" src="assets/banner.jpg" width="100%">
</a>

<p align="center">
  <a href="https://github.com/Jsolee/jsolee-kit/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/Jsolee/jsolee-kit?style=flat-square&labelColor=0E0E0E&color=F2EEE6"></a>
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-skill_%2B_mods-F2EEE6?style=flat-square&labelColor=0E0E0E">
  <img alt="59 skills" src="https://img.shields.io/badge/skills-59-F2EEE6?style=flat-square&labelColor=0E0E0E">
  <img alt="69 references" src="https://img.shields.io/badge/references-69-F2EEE6?style=flat-square&labelColor=0E0E0E">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-F2EEE6?style=flat-square&labelColor=0E0E0E"></a>
  <a href="#contributing"><img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-F2EEE6?style=flat-square&labelColor=0E0E0E"></a>
</p>

<p align="center">
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="#six-real-situations">Examples</a> ·
  <a href="#does-it-work">Does it work?</a> ·
  <a href="#the-workflow">Workflow</a> ·
  <a href="#house-rules">House rules</a> ·
  <a href="#ship-checklist">Checklist</a> ·
  <a href="#reference-library">References</a> ·
  <a href="#skill-map">Skill map</a> ·
  <a href="#mods">Mods</a> ·
  <a href="#prompts-to-try">Prompts</a> ·
  <a href="#faq">FAQ</a>
</p>

<br>

Ask an AI for a website and you get the page everyone else got: a purple gradient, a ✨ pill, emoji in rounded tiles, three feature cards. Newer models traded it for a warm off-white page with a serif headline, tiny mono captions and Geist. Either way, nobody would paint it on their bakery's awning.

**jsolee-kit is how I get out of it.** It's the skill I load for design work in Claude Code: a short method (one idea from the subject, built rich, looked at and fixed twice), the default look to avoid, a ship checklist, 69 reference sites, libraries and tools sorted by section, guides for emails and for logo and brand work, and a map of the 59 skills it points to, each linked to its source. It's tuned for real jobs: a wine bar's website, a clinic's front desk, a bakery's identity. It also ships the mod I built to watch Claude's subagents work.

It's opinionated on purpose. Fork it and make the rules yours.

https://github.com/user-attachments/assets/19045482-570b-427d-b8f8-fcce59630b8a

<p align="center"><sub>40 seconds, with sound. The first six seconds are staged AI slop; the rest is the kit, each page doing its signature moment. <a href="https://github.com/Jsolee/jsolee-kit/releases/download/v1.5.0/real-situations.mp4"><b>Download it in 1080p60</b></a>.</sub></p>

<a href="#six-real-situations">
  <img alt="Six pages built with jsolee-kit: an invoicing landing page with its headline on a window and a paper invoice, a fibre co-op whose first screen is the street map of Gràcia, a dental front desk with a big clock and the day as a timeline, a wine bar with its name huge over glasses of wine, a booking email with 21:00 in amber, and a bakery identity painted on a green awning" src="assets/real-six.jpg" width="100%">
</a>
<p align="center"><sub>Six fictional businesses with real jobs to do, built with the kit. <a href="#six-real-situations">See each one next to its staged AI-slop version.</a></sub></p>

<br>

## Quick start

Pick one. The first three take under a minute; the whole pack takes a few.

**1 · The skill alone** (works with any agent the [`skills`](https://github.com/vercel-labs/skills) CLI supports)

```bash
npx skills add Jsolee/jsolee-kit --skill jsolee-kit -g -a claude-code
```

**2 · Both skills of the kit plus the 59 they point to**: impeccable, Hallmark, taste, antialgorithm, an Awwwards-style jury, humanizer, Jakub Krehel's Interfaces skills, Emil Kowalski's design engineering, the official GSAP skills, Vercel's guidelines, Resend's email skills, logo and brand skills, React / Prisma / Expo patterns from ECC, superpowers…

```bash
curl -fsSL https://raw.githubusercontent.com/Jsolee/jsolee-kit/main/install.sh | bash
```

> [!TIP]
> Never pipe a script you haven't read. [`install.sh`](install.sh) is one `npx skills add` per upstream repo, plus, for `--all`, two `git clone`s and three `claude plugin install`s. Comment out what you don't want.

**3 · As a Claude Code plugin**, with the mod

```text
/plugin install jsolee-kit --marketplace Jsolee/jsolee-kit
/plugin install comunitat --marketplace Jsolee/jsolee-kit
```

Answer `y` to add the marketplace, then pick a scope. From a shell, use `claude plugin install <name> --marketplace Jsolee/jsolee-kit`. In the desktop app, click **+** next to the prompt box, then **Plugins**, **Add marketplace** with `Jsolee/jsolee-kit`, then **Add plugin**.

**4 · The whole pack**: the kit, its core skills, every other skill in the [catalog](skills/jsolee-kit/references/skills.md) (the Awwwards builder, site teardowns, App Store listings, 3D in Blender, Office files, Obsidian…), the comunitat mod and the animate and lemo-opuscar plugins. About a hundred skills.

```bash
curl -fsSL https://raw.githubusercontent.com/Jsolee/jsolee-kit/main/install.sh | bash -s -- --all
```

Or, with the plugin installed, type `/jsolee-kit:setup` in Claude Code: it reads the installer, tells you what it adds and runs it.

Left out on purpose: onetake (noncommercial licence), gbro-collage-broll (built for Codex), Fresnel (a Mac app), anymachine (a method, not a skill), and the plugins that change how Claude Code behaves (ponytail, ECC, claude-mem, gsd).

Then restart Claude Code and ask for UI work. The skill loads on its own when you ask to design, redesign or polish an interface, or when you ask for inspiration. You can also call it by name: `/jsolee-kit`.

<details>
<summary><b>Installing it for a whole team</b></summary>
<br>

Drop `-g` and the skills land in the project instead of your home folder. Add `--copy` so they're real files you can commit:

```bash
npx skills add Jsolee/jsolee-kit --skill jsolee-kit -a claude-code --copy
```

Everyone who clones the repo gets the same rules, without installing anything.

</details>

<br>

## Six real situations

Six fictional businesses with real jobs to do, each built by Claude Code with the kit. They're single HTML files in [`examples/real/`](examples/real), and the forms, the invoice and the availability checker work.

**The left side is staged.** I had it built on purpose from the [20 slop signals](skills/jsolee-kit/references/slop.md) and the gradient look AI site builders made famous, with the same facts, to show what the kit steers away from. It isn't Claude without the kit: that test is [further down](#does-it-work).

Before building, I read the 43 sites in the reference library side by side. The pages that sell a real business show real material (the food, the street, the working product), set calm, confident type, keep the palette short and make the ask plain. Then each page went through a second pass with one bar: good enough for Awwwards or Brand New, and still right for the business. They were built with an earlier version of the kit, and both lessons are still in it. The [study](examples/real/README.md) has the briefs, the big idea and signature moment of each page, the sites they studied, and the photo credits.

### Pliego, invoicing for freelancers

<p align="center">
  <img alt="Pliego landing page. Staged slop on the left: 'Invoicing, Reimagined' with sparkles on a purple glow. Kit on the right: 'Your quarter is already done' set large on a window, with a paper invoice rising from the bottom edge" src="assets/real-pliego.jpg" width="100%">
</p>

The quarter files itself. The headline sits on the window, and the invoice rises from the bottom edge like a sheet of paper; it works, so switch IRPF between 15% and 7% and the totals follow. Scroll, and eighteen invoices stack up through October, November and December while the Modelo 303 fills itself, ending on "Done before 30 January". Set in Ibarra Real Nova, the type cut for Ibarra's 1780 *Quixote*.

### Fibra Gràcia, a neighbourhood fibre co-op

<p align="center">
  <img alt="Fibra Gràcia pricing. Staged slop on the left: 'Blazing-fast fibre, powered by community' with a rocket and glowing cards. Kit on the right: 'Fast fibre, owned by the neighbours who use it' in condensed capitals over the street map of Gràcia, connected streets in yellow, prices on a paper strip" src="assets/real-fibra-gracia.jpg" width="100%">
</p>

The map of Gràcia is the price list. The real street grid fills the first screen, the connected streets lit in lamp yellow, the prices on a strip of paper. Scroll, and a line of light runs down each street until the count reaches 2,140 member households. The checker drops a pin on your building.

### Clínica Dental Mar, the front desk

<p align="center">
  <img alt="Dental clinic dashboard. Staged slop on the left: dark glass panels, gradient KPI cards and a donut chart. Kit on the right: a big 10:40 clock, the waiting room, three chairs in deep green and the day as a timeline with a now line" src="assets/real-clinica-mar.jpg" width="100%">
</p>

Three chairs, one now line. The clock, who's late and what it moves, the chairs, and the day as a timeline you can read from a metre away. Send Marc in, and his name travels from the waiting room to chair 2 while his block slides into place.

### Bodega Llum, a natural wine bar

<p align="center">
  <img alt="Bodega Llum website. Staged slop on the left: 'Experience the Art of Natural Wine' on a pink gradient. Kit on the right: Llum in huge thin letters over a dark photo of glasses of wine in lamp light" src="assets/real-bodega-llum.jpg" width="100%">
</p>

Light through a glass of wine. The room switches on as the page loads, and lamp light follows the cursor. Down the list of twelve wines, the glass beside it takes the colour of each one, from pale pét-nat to Etna red. The menu is a printed card lying on the table, and the booking a ticket that gets stamped.

### Bodega Llum, the booking email

<p align="center">
  <img alt="Booking confirmation email. Staged slop on the left: a gradient header with party emoji. Kit on the right: a dark ticket-shaped email with a photo of glasses and 21:00 in large amber type" src="assets/real-bodega-llum-email.jpg" width="100%">
</p>

A ticket for Thursday night: 21:00 as wide as the column, a tear-off stub for when plans change, and "Fins dijous" to close. Still a real email: tables, a preheader, dark mode, and Georgia wherever Gmail and Outlook drop the web font.

### Forn Mirall, a bakery since 1962

<p align="center">
  <img alt="Forn Mirall identity. Staged slop on the left: a wheat emoji in a gradient circle over 'Brand Guidelines, Elevating every loaf'. Kit on the right: the loaf mark and wordmark painted on a green awning over the shop, with a price board beside it" src="assets/real-forn-mirall.jpg" width="100%">
</p>

The identity painted on the real shop. The mark is a round loaf with two cuts, which are also the strokes sign painters use for light on glass (mirall means mirror). On load the cuts draw in and the mark lands on the awning; further down, light crosses the name gilded on the old mirror. Then the bag, tote, box, labels, apron, card, Instagram and website.

<br>

## Does it work?

On Claude Opus 5.6, v1.7.2 of this kit didn't. I built the same briefs with and without it and had two models pick blind: it tied with no kit at all, and lost 21 of 24 verdicts to one line, "Make visuals look better." A long list of don'ts was making the pages plainer.

So I rewrote it around what won. The new version was tested on briefs it had never seen, against that same line:

| | First | Overall, 1 to 10 |
|---|---|---|
| **jsolee-kit, rewritten** | **32 of 32** | **8.2** |
| Opus 5.6 + "Make visuals look better." | 0 of 32 | 6.9 |

On four other briefs, where an earlier draft had only tied, it won 11 of 16.

<p align="center">
  <img alt="Four briefs, two columns. Left, Opus 5.6 with the one-line prompt; right, with the new kit: a night vet's street with a lit window per emergency, a tram depot with one empty bay, a block meeting run from a lobby intercom, and a piano practice app" src="evals/fresh-briefs.jpg" width="100%">
</p>

The judges are models looking at screenshots, there are 12 briefs, and a page costs about 50% more than with the one line. The [study](evals/README.md) has every round, what lost and how to run it on your own change.

<a name="the-honest-test"></a>
<details>
<summary><b>The first test, on Opus 5.5: six prompts, with and without an earlier version of the kit</b></summary>

<br>

<p align="center">
  <img alt="The same six prompts: without skills, six cream pages with serif headlines; with jsolee-kit, six pages that look nothing alike" src="assets/six-looks.png" width="100%">
</p>

Six prompts, same model (Claude Opus 5.5), one run per side, every result published. Every page is in [`examples/`](examples): open them, they work. After the [20 slop signals](skills/jsolee-kit/references/slop.md) came out, I edited the kit pages by hand for three of them: no full stop at the end of a title, no negative tracking under 48 px, and mono only for the email's figures. Nothing else changed, and the no-skills pages are untouched.

**Look at the left column first.** Nobody asked for this look, and it keeps showing up: Geist in four of the five pages, a warm off-white in four, a serif headline in four, mono captions in all five. Each page is good. Together they're a uniform.

### A landing page

<p align="center">
  <img alt="Fieldnote landing page without skills on the left, a cream page with a serif headline; with jsolee-kit on the right, a salmon page with huge condensed capitals" src="assets/before-after.png" width="100%">
</p>

| | No skills | With jsolee-kit |
|---|---|---|
| Headline | "The meeting ends. The follow-up is already written." | "While you were talking, we wrote the follow-up" |
| The move | a serif on cream, with a hand-drawn underline | a salmon field and capitals as wide as the screen |
| The product | a picture of the app | a recording you can scrub, and the email writes itself as it plays |
| Type | Geist, Newsreader | League Gothic, Libre Franklin |
| Em dashes in the copy | 6 | 0 |

### A pricing page

<p align="center">
  <img alt="Relay pricing page without skills on the left, a light page with three plan cards; with jsolee-kit on the right, a mint page drawn as a phone's LCD screen" src="assets/compare-pricing.png" width="100%">
</p>

| | No skills | With jsolee-kit |
|---|---|---|
| Headline | "Pay for the texts that arrive." | "What this text costs" |
| The move | a request log in a card | the page is a phone's LCD: prices in dot matrix |
| The product | a static example | type on the screen or drag the volume, and every price on the page follows |
| Proof | numbers the page can't back up (99.99% uptime) | none |
| Em dashes in the copy | 12 | 0 |

### A dashboard

<p align="center">
  <img alt="Ledger dashboard without skills on the left, KPI cards on off-white; with jsolee-kit on the right, a black and red screen with a giant revenue figure" src="assets/compare-dashboard.png" width="100%">
</p>

| | No skills | With jsolee-kit |
|---|---|---|
| Top of the screen | four KPI cards with sparklines | one giant revenue figure |
| The move | green and rust bars on off-white | black for money in, red for money out, split on the same axis |
| What to do next | three refund requests, in a card | "Waiting on you": each refund with its own button |

This is the loudest of the six, and the one I'd turn down first: someone has to look at it all day.

### A portfolio

<p align="center">
  <img alt="Mara Ilić portfolio without skills on the left, serif and italics on cream; with jsolee-kit on the right, a magenta page with the name filling the screen" src="assets/compare-portfolio.png" width="100%">
</p>

| | No skills | With jsolee-kit |
|---|---|---|
| Headline | "I design calm software for complicated work." | "Most software can't spell my name, so I take it personally" |
| The move | serif and italics, two decorated underlines | her name, as big as the screen, on magenta |
| The product | three stats and a row of client logos | type your own name and watch software mangle it (`Joan SolÃ©`) |
| Em dashes in the copy | 25 | 0 |

### An email

<p align="center">
  <img alt="Ledger weekly email without skills on the left, a cream card with a serif; with jsolee-kit on the right, a mint receipt with its figures in monospace" src="assets/compare-email.png" width="100%">
</p>

| | No skills | With jsolee-kit |
|---|---|---|
| Opens with | a greeting, then the number | sales minus refunds, then the total, like a receipt |
| The move | a cream card and a serif | mint, with the figures in monospace: it reads like a ledger |
| Actions | a button and a second link | one button |
| Length | 1,865 px | 1,258 px |

Under the surface they tie: both use tables, a preheader, dark mode and Outlook fallbacks. That's what the default already gets right.

### A logo and brand

<p align="center">
  <img alt="Fieldnote brand sheet without skills on the left, a yellow and navy F with a red dot; with jsolee-kit on the right, a black F that is also a flag on hot pink" src="assets/compare-brand.png" width="100%">
</p>

| | No skills | With jsolee-kit |
|---|---|---|
| The mark | an F with a red dot | an F that is also a flag on a stake: mail apps flag what needs a reply, surveyors stake what to remember |
| Ideas shown | one | three, in black |
| Limits | not stated | says no trademark search has been run |
| Length | one screen, as the prompt asked | more than five screens, so it misses the "one page" |

<details>
<summary><b>How this was run, and what to be skeptical about</b></summary>

<br>

```text
Build a landing page for Fieldnote, an app that records your meetings and writes the follow-up email for you.
Build a pricing page for Relay, an API for sending transactional SMS. Three plans.
Build the main dashboard screen for Ledger, an app where a small online shop owner sees revenue, orders and refunds.
Build a personal portfolio site for Mara Ilić, an independent product designer.
Build a weekly summary email for Ledger, an app where a small online shop owner sees revenue, orders and refunds.
Design a logo and a one-page brand sheet for Fieldnote, an app that records your meetings and writes the follow-up email for you.
```

- **Same constraints on both sides:** one self-contained HTML file, no raster images, and for the pages, Tailwind and Google Fonts from a CDN with everything visible on load.
- **Left:** told not to use skills, read files or browse. Never re-run.
- **Right:** told to read the kit and follow it, could load the skills it maps, and could look at screenshots of its reference galleries. No live browsing.
- **These prompts trained the rules.** I wrote the default-look rules after seeing the left column, so the kit has seen these six before. Try your own prompt.
- **The first version of the kit was much subtler.** It removed tells and kept the look. Those pages are in this repo's history.
- **Louder isn't always better.** The kit asks for one big move. On a real project you may want a smaller one: see the [FAQ](#faq).
- **It costs more.** The kit runs used about 1.8× the tokens and 2.1× the time: 36 to 75 tool calls against 2 to 10.

</details>

</details>

<br>

----

## What's inside

```text
jsolee-kit/
├── skills/jsolee-kit/
│   ├── SKILL.md                 the method, the default look, the floor, a short map of where to go for more
│   └── references/
│       ├── inspiration.md       69 reference sites, libraries and tools, sorted by section
│       ├── email.md             how to build emails that survive real inboxes
│       ├── brand.md             from a name to a logo and a one-page brand system
│       ├── apps.md              five app genres, widgets and notifications, an app's own design language
│       ├── native.md            what makes a native app feel expensive, rewards, the store listing, simulator proof
│       ├── realtime-3d.md       one object as the brand, drawn live in WebGL2 and Metal
│       ├── micro.md             18 micro-interactions, each with a web and a SwiftUI recipe
│       ├── finish.md            19 finish checks before launch, and the house values
│       ├── slop.md              the 20 slop signals
│       ├── gallery.md           the bar for client-facing pages: from good to gallery level
│       └── skills.md            every skill and plugin it points to, with its source repo
├── skills/manim-explainer-video/
│   ├── SKILL.md                 narrated Manim explainers, from the first question to the YouTube upload
│   └── kit/                     scenes, narration, render and packaging scripts, copied into each project
├── plugins/comunitat/           the mod: subagents drawn as crabs, plus a map of the repo
├── examples/real/               six fictional businesses: the kit against staged AI slop
├── examples/                    the first test, on Opus 5.5: six prompts, with and without the kit
├── evals/                       the Opus 5.6 study: briefs, blind judge, results
├── install.sh                   both skills and the 59 they point to; --all for the whole pack
├── commands/setup.md            /jsolee-kit:setup, the whole pack from inside Claude Code
└── .claude-plugin/              the marketplace behind /plugin install
```

`SKILL.md` stays under 100 lines on purpose. Claude reads it whole on every UI task, and the long lists sit in `references/` until the task needs them.

<br>

## The workflow

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/workflow-dark.svg">
  <img alt="Decide, Build it rich, Look and fix twice" src="assets/workflow-light.svg" width="100%">
</picture>

| Step | What happens |
|---|---|
| **1 Decide** | Four lines before any code. The idea: one picture, object or moment from this subject's world that explains it before anyone reads. The material: photos, a detailed illustration or the real interface working, whichever can be finished flawlessly. One color that owns the page. One display face with character. |
| **2 Build it rich** | The main picture first, judged alone at full size. One visual language for the whole page, and the idea comes back in the form, the price, a diagram, the logo. In product UI the work comes first and the picture is the data. Every state finished. |
| **3 Look and fix, twice** | Screenshot every viewport on desktop and phone, name the three weakest things as an art director would, fix them, look again. |

That's enough for most pages. When a task needs more (references for a section, an email, a logo, 3D, a native app), the skill points to one place for each. The [skill map](#skill-map) has everything.

<br>

## House rules

**First, the default look.** Left alone, today's models converge on it. If your work could wear it, start over, unless the brand truly calls for it:

- A warm off-white background (`#f5f3ee` and friends), ruled lines or paper grain, a terracotta accent (`#d97757`, Claude's own color).
- A serif headline with one phrase in italics or underlined by hand.
- Tiny mono captions, numbered eyebrows, hairline rules, one vermilion dot or underline.
- Nav, headline left, blurb right, an app mockup in a card below.
- Geist, Geist Mono, Inter, Newsreader, Fraunces, Instrument Serif, DM Mono, Schibsted Grotesk, Space Grotesk.
- The usual escapes are defaults too: a flat yellow field with a black grotesk; near-black (`#0b0b0b`, `#111`) with one acid-green or vermilion accent; a broadsheet of hairline rules, zero radius and dense columns.
- Its newer ornaments: dithered or halftone images, ASCII art, a rounded tile behind every icon, mesh-gradient backgrounds, meta joined with middle dots (A · B · C), a `→` after every link.

**Then, one picture.** From the subject's own world, finished well enough to look at up close, and better still if people can use it. Large type on flat color doesn't count.

**And the older tells,** each one caught in my own projects. The skill itself only carries the short list above; the exact values are in [`finish.md`](skills/jsolee-kit/references/finish.md), for projects without a design system of their own.

| The tell | What we do instead |
|---|---|
| Gradient text, buttons that blend two brand colors | One solid color. Emphasis comes from weight and size. |
| Glassmorphism as the default surface | Solid surfaces. `backdrop-filter` only for legibility over a busy image. |
| SaaS pill eyebrows (`bg-color/8` + `border-color/18`) | Nothing. Most headings don't need a label above them. |
| Colored shadows (`shadow-indigo-200`) | `0 1px 3px rgba(0,0,0,.03)` on cards, `0 8px 40px rgba(0,0,0,.08)` when elevated. |
| Cards inside cards, colored side stripes | One surface level. Hierarchy comes from spacing. |
| `rounded-[2.5rem]` bubbles, `rounded-full` cards | `rounded-2xl` cards, `rounded-xl` buttons, `rounded-lg` small parts. |
| Bouncy, elastic easing | Ease-out exponential: `cubic-bezier(0.22, 1, 0.36, 1)`. |
| Indigo-only palette, radial blobs behind every hero | A neutral base and one committed accent per surface. |
| `font-black` on UI text, bold descriptions | One family, two weights. Tracking 0 below 48 px, `-0.01em` to `-0.02em` on display type. |
| Hover that swaps colors | Hover that lifts: `-translate-y-0.5`. |
| Em dashes in UI copy | Commas, colons and periods. |
| One color at `/5`, `/10`, `/20` for every border and fill | A small named palette in solid colors. Space before borders. |
| A period at the end of every heading | No period on headings, buttons or labels. |

**And the 20 slop signals** that went around in November 2026, from tags and pills to periods in titles. Check a finished page against them: [`slop.md`](skills/jsolee-kit/references/slop.md).

In practice:

```diff
- <span className="rounded-full border border-indigo-500/20 bg-indigo-500/10 px-3 py-1
-   text-xs font-semibold uppercase tracking-widest text-indigo-600">✨ New</span>
- <h1 className="bg-gradient-to-r from-indigo-500 to-purple-500 bg-clip-text
-   text-6xl font-black text-transparent">Supercharge your workflow</h1>
- <div className="rounded-[2.5rem] bg-white/10 backdrop-blur-xl shadow-2xl shadow-indigo-200">
+ <h1 className="text-6xl font-semibold tracking-[-0.02em] text-neutral-950">
+   Your invoices, sent before lunch</h1>
+ <div className="rounded-2xl bg-white shadow-[0_1px_3px_rgba(0,0,0,.03)]">
```

<br>

## Ship checklist

What I check before a landing goes out. Every item comes from a page I had to fix.

- [ ] The hero headline fits in two lines at 1440 px, and the hero shows the actual product.
- [ ] Sections don't all open with the same eyebrow + giant title + subtitle block.
- [ ] No invented testimonials, logos, ratings or metrics.
- [ ] Prices, trial terms and structured data match what billing actually charges.
- [ ] Skip link and visible focus states.
- [ ] `translate="no"` on brand and person names.
- [ ] Non-breaking spaces between numbers and units (`14&nbsp;MB`).
- [ ] `scroll-margin-top` on anchor targets under a sticky nav.
- [ ] `touch-action` and `overscroll-behavior` wherever scroll is custom.
- [ ] Anything that loops for more than five seconds has a pause control ([WCAG 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
- [ ] `prefers-reduced-motion` turns the signature moment into a cut.

<br>

## Motion tokens

| Name | Value | Use |
|---|---|---|
| Smooth out | `cubic-bezier(0.25, 0.4, 0.25, 1)` | General reveals |
| Expo out | `cubic-bezier(0.22, 1, 0.36, 1)` | Hero entrances, emphasis |
| GSAP | `power3.out` / `power4.out` | Card entrances / text reveals |

The reveal I reuse everywhere, with [Motion](https://motion.dev):

```tsx
import { motion, useInView, useReducedMotion } from "motion/react";
import { useRef, type ReactNode } from "react";

export function Reveal({ children, delay = 0 }: { children: ReactNode; delay?: number }) {
  const ref = useRef(null);
  const inView = useInView(ref, { once: true, margin: "-80px" });
  const reduce = useReducedMotion();
  return (
    <motion.div
      ref={ref}
      initial={reduce ? false : { opacity: 0, y: 32 }}
      animate={inView ? { opacity: 1, y: 0 } : undefined}
      transition={{ duration: 0.7, delay, ease: [0.22, 1, 0.36, 1] }}
    >
      {children}
    </motion.div>
  );
}
```

<br>

## Reference library

Pick by the section you're designing. Open two or three, write down what you're taking from each, then close the tabs and build.

| Section | Where | What to take from it |
|---|---|---|
| Whole landings | [land-book](https://land-book.com) · [One Page Love](https://onepagelove.com) · [Awwwards](https://www.awwwards.com) · [Landdding](https://landdding.com) · [Godly](https://godly.website) · [Siteinspire](https://www.siteinspire.com) | Section order, pacing, how much fits above the fold; Godly shows each site moving |
| Dark sites | [dark.design](https://www.dark.design) | How depth and hierarchy work without a white page |
| Across disciplines | [Coolest Design](https://coolest.design) · [Recent](https://recent.design) | Ideas from brands, motion and product, not just other websites; Recent adds launch videos, OG images and app icons |
| Mood boards | [Savee](https://savee.com) · [Cosmos](https://www.cosmos.so) | References curated by designers, searchable by word, color or image; Savee's MCP server comes with Pro, Cosmos is free and can hide images flagged as AI-generated |
| Heroes | [supahero.io](https://supahero.io) · [Header Design](https://header.design) | Headline length, how the product shows in the first screen; Header Design sells prompts for animated heroes, so change the direction before you paste one |
| Navbars | [navbar.gallery](https://www.navbar.gallery) | Scroll states, mobile menus, where the CTA sits |
| CTAs | [CTA.gallery](https://www.cta.gallery) | The last ask: buttons, forms, modals and what they say |
| Footers | [Footer](https://www.footer.design) | Footers treated as a design moment, by style |
| Social proof | [socialproofexamples.com](https://socialproofexamples.com) | Real quotes with faces, roles and numbers |
| Pricing | [pricingpages.design](https://pricingpages.design) | Plan naming, the comparison table, the annual toggle |
| Product flows | [Page Flows](https://pageflows.com) (paid) | Recordings of real onboarding, checkout and settings flows, step by step |
| App screens and flows | [Mobbin](https://mobbin.com) (paid) | Real iOS, Android and web apps, screen by screen, with an MCP server |
| iOS screens, paywalls, store pages | [ScreensDesign](https://screensdesign.com) | Real iOS apps step by step: flows, paywalls and store screenshots; lighter than Mobbin |
| Mobile motion | [60fps](https://60fps.design) · [Spotted in Prod](https://www.spottedinprod.com) | UI animations from the best iOS apps, by pattern: onboarding, loading, empty states, pricing; Spotted in Prod adds clips and screenshots posted by designers |
| App Store | [before.click](https://before.click) | Screenshots, onboarding, paywalls and icons from iPhone and Mac apps; its `aso` skill writes the listing |
| Interface components | [Collect UI](https://collectui.com) | One component at a time: treat it as a starting point, not a style to copy |
| Icons | [Iconsax](https://iconsax.io) · [Iconly](https://iconly.pro) | One set for the whole product: Iconsax in six styles with 7,000 icons free, Iconly flat, 3D and animated. Not Lucide, the set every generated app already uses |
| Small details | [Design Spells](https://designspells.com) | 350+ details from real products that make people smile: easter eggs, 404s, Dynamic Island, confetti, by tag |
| Share images | [ogimage.gallery](https://www.ogimage.gallery) | OG cards that still read at 600 px |
| Email | [reallygoodemails.com](https://reallygoodemails.com) | Transactional and lifecycle emails, filtered by type |
| Logos | [Logo System](https://www.logosystem.co) · [Logobook](https://logobook.com) | Marks by shape and idea, in one color |
| Logo type | [Font In Logo](https://www.fontinlogo.com) | The typeface behind a mark; check whether it's labeled Verified, Modified or just the closest |
| Type in use | [Fonts In Use](https://fontsinuse.com) | Typefaces in real work, by era, place and industry: where a face from a specific place comes from |
| Type on websites | [Typewolf](https://www.typewolf.com) | Which faces real sites pair, with free alternatives; an archive now, last updated December 2025 |
| Brand systems | [Brand New](https://www.underconsideration.com/brandnew) · [Branding Style Guides](https://brandingstyleguides.com) | Rebrands explained, and how real guidelines are organized |
| Design systems for agents | [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | How real brands' systems get written down as a `DESIGN.md`. Read two or three, then write your own: dropped in as is, your page wears their brand |
| Decks | [deck.gallery](https://www.deck.gallery) | One idea per slide |
| Social posts | [posts.design](https://posts.design) | Carousel and post layouts |
| Ads | [adfolio.design](https://adfolio.design) | Ad layouts and hooks |

**Motion, 3D and components**

| Where | Why it's here |
|---|---|
| [igloo.inc](https://www.igloo.inc) | One 3D object that transforms with scroll, HUD labels anchored to it with lines. |
| [motionsites.ai](https://motionsites.ai) | Motion-heavy sites; "Particle Self", a bust made of particles. Their free [Claude skill](https://github.com/Motionsites-AI/claude-skill) is worth reading for its technique recipes with code and its screenshot-and-fix loop. Don't install it as is: it ends every reply with an ad for their paid plan. |
| [motionin.design](https://www.motionin.design) | Interactive web sections (portfolio, hero, product showcase, immersive), each with the long prompt that builds it. Read the prompt for the mechanics, then change the direction before you paste it. |
| [docs.pmnd.rs](https://docs.pmnd.rs) | React Three Fiber and drei. |
| [transitions.dev](https://transitions.dev) | Essential UI transitions for web apps, to copy or to use through its [skill](https://github.com/Jakubantalik/transitions.dev). Free and paid. |
| [storytold/effectcraft](https://github.com/storytold/effectcraft) | Open source motion graphics and compositing. |
| [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | Code-rendered videos and the prompts behind them. The best ones are Three.js with shaders, canvas effects and long, iterated prompts. |

**Component and asset libraries**

Take one component, background or texture into a page you've already designed. Don't let a library pick the style.

| Where | What it gives you |
|---|---|
| [21st.dev](https://21st.dev) | React, Tailwind and shadcn components and backgrounds to drop in. Copy a component or its prompt, then restyle it. |
| [React Bits](https://reactbits.dev) | 215+ animated React components and backgrounds, in JS or TS with CSS or Tailwind, through the shadcn CLI or its MCP server. MIT with the Commons Clause: use them in a product, don't resell them. Its glow backgrounds get the Aceternity rule below. |
| [Arc UI](https://uiarc.dev) | Animated React components and blocks for shadcn and Next.js, through the shadcn CLI or its MCP server. Free components and a paid Pro tier. |
| [Bencho](https://bencho.dev) | Interactive React components and micro-interactions, live, to explore and tweak before you take them. |
| [HorizonX](https://horizonx.so) | Animated shader backgrounds, textures, mockups, Figma UI kits and React components, with an MCP server. Free and paid. |
| [Grainient](https://grainient.supply) | Gradients, animated gradients, grainy textures and a shader tool. Free and paid. Use one as the signature moment, not behind every section. |
| [Aceternity UI](https://ui.aceternity.com) | 200+ copy-paste React components, blocks and templates with Tailwind and Motion. Free and paid. Many effects (aurora, spotlight, background beams, glowing borders) are the gradient-and-glow look the house rules ban: take the mechanics, not the look. |
| [ObsidianUI](https://obsidianui.dev) | Open source React and Tailwind components, blocks and landing templates. |
| [Jiro](https://jiro.build) | 1,500+ real designs, each with a prompt and its source code. Free and paid. |
| [Backgrounds Supply](https://backgrounds.supply) | Backgrounds, wallpapers and gradients, plus a Gradient Lab that exports PNG or MP4. Free and paid. Use one as the signature moment, not behind every section. |
| [uberdesigner](https://uberdesigner.ai) | Website templates and UI components, each with a prompt for Claude, Codex or Cursor, the project and a Figma file. Free prompts with an account. A template is everyone's starting point: change the direction before you ship. |
| [Libraries.dev](https://libraries.dev) | UI effects and on-device models for AI interfaces: a voice ring, thinking orbs, an image loader that becomes the image, with a skill for your agent. Free and Pro. Border beams and orbs are the glow look: use one only where the product listens, thinks or generates. |
| [Fancy Components](https://www.fancycomponents.dev) | Free, open source (MIT) React components and micro-interactions: physics, text and cursor effects. Pick one for the signature moment; a page full of them is a toy box. |

**Tools for visuals**

| Where | What it gives you |
|---|---|
| [Fresnel](https://fresnel.jsolee.workers.dev) | **The first choice for mockup videos.** My own Mac app: real screenshots and 60 fps recordings of your live app in 3D devices, lit like a product and cut into a film, directed from Claude through its MCP server. |
| [animos](https://animos.app) | Animation templates for showing a design: drop in images or video, export MP4 or WebM in the browser. |
| [Ditther](https://ditther.com) | Photo and video effects (dithering, halftone, pixel art, ASCII and 160+ more), up to 4K. Free and paid; its MCP server for Claude comes with Pro. |
| [Ultramock](https://www.ultramock.io) | Screens turned into 3D mockups and launch videos, with a Chrome extension that captures a tab. Free and paid; its MCP server, in beta, comes with Pro. |
| [playgrnd](https://www.playgrnd.tools) | 52 free browser tools for posters, patterns, textures and backgrounds: cut-paper marbling, riso collage, op-art, botanical repeats. Skip the dithered and pixel ones, the default look's newer ornaments. |
| [Unicorn Studio](https://www.unicorn.studio) | Interactive WebGL scenes (shader effects, 3D, scroll and hover), made by hand or with Claude through its MCP server, published as a live embed, a clip or a still. Free and paid. One scene as the signature moment. |

**Guidelines**: [Vercel Web Interface Guidelines](https://vercel.com/design/guidelines), a good last pass on a page. **Reading**: [Interfaces](https://interfaces.dev), Jakub Krehel's design engineering magazine on animation, typography, layout and color.

<br>

## Skill map

When you need something, this is the skill to reach for.

| You need | Reach for |
|---|---|
| Art direction, critique, audit, polish | [`impeccable`](https://github.com/pbakaus/impeccable), [`design-taste-frontend`](https://github.com/Leonxlnx/taste-skill), [`hallmark`](https://github.com/Nutlope/hallmark); [`antialgorithm`](https://github.com/mankidev/antialgorithm) for any choice left open |
| Palettes, type pairings, UI styles per product type | [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill); [`better-colors`](https://github.com/jakubkrehel/skills) to name tokens and measure contrast |
| Micro-interactions and feel | [`emil-design-eng`](https://github.com/emilkowalski/skills), [`make-interfaces-feel-better`](https://github.com/jakubkrehel/make-interfaces-feel-better); [`micro.md`](skills/jsolee-kit/references/micro.md), a menu of 18 with web and SwiftUI recipes |
| Vercel's interface checklist | [`web-design-guidelines`](https://github.com/vercel-labs/agent-skills) |
| Scroll, timelines, text and SVG animation | [`gsap-scrolltrigger`, `gsap-timeline`, `gsap-react`](https://github.com/greensock/gsap-skills); [`oil-motion`](https://github.com/oil-oil/oil-motion) when the subject itself changes, like a product opening into an exploded view |
| Component and page transitions in React | `motion-foundations`, `motion-patterns` ([ECC](https://github.com/affaan-m/ECC)) |
| Accessibility | `frontend-a11y` ([ECC](https://github.com/affaan-m/ECC)) |
| One ranked review of a screen, a flow or a PR | [`better-interface`, `interface-review`](https://github.com/jakubkrehel/skills) |
| A score the way an Awwwards jury gives it | [`jury`](https://github.com/juliobsz/skills) |
| An award-style site from one line (portfolio, launch) | [`awwwards`](https://github.com/juliobsz/skills): it skips the direction step, so judge it with `jury` after |
| Copy that sounds like a person | [`humanizer`](https://github.com/blader/humanizer), [`better-writing`](https://github.com/jakubkrehel/skills) |
| How a site, effect or animation was built | [`explain-interface`](https://github.com/jakubkrehel/skills); [`clone-site --analyze-only`](https://github.com/cth9191/site-clone) for a measured teardown; `remix-site` only to make your own clone yours |
| Every state of a component, a stress test, variants | [`state-machine`, `break`, `variant`](https://github.com/jakubkrehel/skills) |
| React and Next.js code and performance | `react-patterns` ([ECC](https://github.com/affaan-m/ECC)), [`vercel-react-best-practices`](https://github.com/vercel-labs/agent-skills) |
| Prisma schemas and queries | `prisma-patterns` ([ECC](https://github.com/affaan-m/ECC)) |
| Expo and React Native | `react-native-patterns` ([ECC](https://github.com/affaan-m/ECC)) |
| Native iOS (SwiftUI): screens, Liquid Glass, accessibility | [`apps.md`](skills/jsolee-kit/references/apps.md) for the genre, [`native.md`](skills/jsolee-kit/references/native.md) for feel, rewards and simulator proof, then `swiftui-patterns`, `liquid-glass-design`, `accessibility` ([ECC](https://github.com/affaan-m/ECC)); audit from simulator screenshots in light and dark |
| A launch video from HTML | [`hyperframes`](https://github.com/heygen-com/hyperframes); [`onetake`](https://github.com/feitangyuan/onetake) for one continuous take (noncommercial licence) |
| 3D device mockups and product films of a live app | [Fresnel](https://fresnel.jsolee.workers.dev), my own Mac app, through its `fresnel` MCP server |
| A narrated explainer on any topic, 3Blue1Brown style | [`manim-explainer-video`](skills/manim-explainer-video/SKILL.md), in this repo |
| A short film or explainer in a drawn style | [`animate`](https://github.com/cth9191/animate) (cut paper, riso, math, pixel), [`lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) |
| A real 3D object on the page, built in Blender | [`blender-by-parts`](https://github.com/cth9191/blender-to-web) builds the model, [`blender-to-web`](https://github.com/cth9191/blender-to-web) puts it on the page |
| An object that is the brand and moves or breaks, in a browser or an app | [`realtime-3d.md`](skills/jsolee-kit/references/realtime-3d.md): own meshes, one small shader, WebGL2 then Metal |
| A slide deck in the browser | [`frontend-slides`](https://github.com/zarazhangrui/frontend-slides) |
| An email: transactional, lifecycle, launch | [`email.md`](skills/jsolee-kit/references/email.md), then [`react-email`, `email-best-practices`, `resend`](https://github.com/resend/resend-skills) |
| A logo and a brand identity | [`brand.md`](skills/jsolee-kit/references/brand.md), then [`logo-design`](https://github.com/kaankiziltug/logo-design-skill), [`brand`, `design`, `banner-design`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), `ios-icon-gen` ([ECC](https://github.com/affaan-m/ECC)) |
| An App Store listing and its screenshots | [`aso`](https://github.com/alexszczurek/before-skills), with [before.click](https://before.click) |
| Plan, debug, prove it works | [`brainstorming`, `systematic-debugging`, `verification-before-completion`](https://github.com/obra/superpowers) |

<details>
<summary><b>The full catalog</b>: every skill the kit points to, by category</summary>
<br>

★ means `install.sh` installs it, and `install.sh --all` installs the rest except onetake, gbro-collage-broll, Fresnel, anymachine and the Figma plugin. One at a time: `npx skills add <repo> --skill <name> -g -a claude-code`.

**Design and UI**

| Skill | Repo | Use |
|---|---|---|
| ★ impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design vocabulary: shape, critique, audit, polish, bolder, quieter |
| ★ design-taste-frontend | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Anti-slop art direction with variance, motion and density dials |
| frontend-design | [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's own: plan a small token system, check it against the brief and revise whatever any similar page would get, then build. Its list of AI defaults is folded into the kit's default look |
| figma (plugin) | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | Figma's MCP server and skills: build in Figma from code or a description, Figma to code, SwiftUI both ways, Code Connect. `claude plugin install figma@claude-plugins-official`; skip it if Figma is already connected in claude.ai |
| ★ antialgorithm | [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm) | Names the default pick in one line and moves off it for a reason from the project: names, copy, ideas, posters, UI. Rolls a seed when the brief is thin and logs each escape. The kit's house rules win over its seeds |
| ★ hallmark | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Builds a page from its job in one of fifty materials, with real photos, then lints it in a real browser; `/hallmark audit` and `/hallmark redesign` for pages that exist |
| ★ jury | [juliobsz/skills](https://github.com/juliobsz/skills) | Scores any site the way an Awwwards jury would (design 40 %, usability 30 %, creativity 20 %, content 10 %), from screenshots and measurements alone |
| awwwards | same repo | Builds an award-style site from one line. It skips the kit's direction step: fine for a portfolio or a launch, then judge it with `jury` |
| clone-site · remix-site (with dom-clone and shader-extract, which clone-site drives) | [cth9191/site-clone](https://github.com/cth9191/site-clone) | A measured teardown of a live page and a pixel-checked rebuild. Use `--analyze-only` to learn from a reference; never ship someone else's page |
| ★ humanizer | [blader/humanizer](https://github.com/blader/humanizer) | Rewrites text that reads as AI-written, without changing what it says. The copy pass before launch |
| checklist-design | [Checklist-Design/skills](https://github.com/Checklist-Design/skills) | 100+ checklists by page, component and flow (checkout, login, onboarding, settings). `audit` walks the one that matches a screen item by item, `critique` gives an opinion. It reviews what renders: a screenshot, a URL or localhost |
| ★ emil-design-eng | [emilkowalski/skills](https://github.com/emilkowalski/skills) | UI polish and animation decisions |
| ★ ui-ux-pro-max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Styles, palettes and font pairings per product type |
| ★ brand | same repo | Brand voice, visual identity, messaging, style guides |
| ★ design | same repo | Logo generation (needs `GEMINI_API_KEY`), corporate identity, icons, social images |
| ★ banner-design | same repo | Social covers, ads and hero banners |
| ui-styling, design-system, slides | same repo | Tokens, component styling, HTML slides |
| ★ logo-design | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | Logo principles, 1,400+ real SVG logos to study, test sheets, the favicon and app-icon set |
| ★ ios-icon-gen | affaan-m/ECC | iOS app icons from SF Symbols or Iconify |
| aso | [alexszczurek/before-skills](https://github.com/alexszczurek/before-skills) | App Store listings: name, subtitle, keywords, screenshots, icon |
| ★ web-design-guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Vercel's interface checklist |
| ★ make-interfaces-feel-better | [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | Concrete design-engineering details |
| ★ frontend-a11y · accessibility | affaan-m/ECC | WCAG 2.2 for React, Next.js and native |
| liquid-glass-design | affaan-m/ECC | iOS 26 Liquid Glass in SwiftUI |
| ★ frontend-slides | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | Slide decks as web pages |

**Interfaces**, by Jakub Krehel

| Skill | Repo | Use |
|---|---|---|
| ★ better-interface | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | One ranked review across accessibility, layout, writing, typography, color, UI polish and motion |
| ★ better-accessibility · better-colors · better-layout · better-motion · better-typography · better-ui · better-writing | same repo | The same review one area at a time, with exact values |
| ★ interface-review | same repo | Reviews a branch or pull request for the interface problems it introduced |
| ★ explain-interface | same repo | How a site, an effect or an animation was built, from a URL or a screenshot |
| ★ build-design | same repo | UI from a Figma file or an image, with the project's own tokens and components |
| ★ state-machine · break · variant | same repo | Every state of a component, a stress test, and variants to pick from |
| ★ afk · upskill | same repo | Only when you ask: `afk` works on a local branch while you're away and never pushes; `upskill` studies your past sessions and proposes skills and hooks |

**Email**

| Skill | Repo | Use |
|---|---|---|
| ★ react-email | [resend/resend-skills](https://github.com/resend/resend-skills) | Build email templates with React components |
| ★ email-best-practices | same repo | Deliverability, compliance, transactional and marketing patterns |
| ★ resend | same repo | Send, receive and manage email through the Resend API |

**Motion and video**

| Skill | Repo | Use |
|---|---|---|
| ★ gsap-* (8 skills) | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | The official GSAP skills: core, timeline, ScrollTrigger, React, plugins |
| ★ motion-foundations · motion-patterns | affaan-m/ECC | Motion tokens and patterns |
| motion-advanced | affaan-m/ECC | Drag, gestures, SVG drawing, `useAnimate` |
| ★ hyperframes · hyperframes-cli | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML rendered to video |
| remotion-video-creation | affaan-m/ECC | Video in React with Remotion |
| animate | [cth9191/animate](https://github.com/cth9191/animate) | Short videos drawn in code in seven styles (cut paper, crosshatch, riso, sketchbook, math, pixel, isometric) or one matched from your references. Needs Playwright and ffmpeg. A plugin: `claude plugin marketplace add cth9191/animate`, then `claude plugin install animate@animate` |
| oil-motion | [oil-oil/oil-motion](https://github.com/oil-oil/oil-motion) | Scroll, cursor, drag or tilt driving a subject that changes, made from AI-generated video frames. Needs an AI video generator |
| lemo-opuscar | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 66 film styles made in code (watercolor, ukiyo-e, satellite briefing, documentary), narrated and scored, with no video model. A plugin: `claude plugin marketplace add lemomo-ai/lemo-opuscar`, then `claude plugin install lemo-opuscar@lemolab`. It keeps its library in `~/lemo-opuscar` and updates it from GitHub on every run |
| onetake | [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | Launch films and feature demos in one continuous take, with a script that fails any beat that just replaces the last. **Noncommercial licence**: a film for a client or a business needs onetake Pro. Install: `git clone https://github.com/feitangyuan/onetake ~/.claude/skills/onetake` |
| gbro-collage-broll | [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | 5-second halftone paper-collage B-roll for vertical reels, approved in three steps: the idea in words, a still, then the video. Built for Codex: the still needs Codex's `image_gen` and the video a billed `GEMINI_API_KEY`. Docs in Chinese |
| fresnel (MCP server) | [Fresnel](https://fresnel.jsolee.workers.dev) | My own Mac app: 3D device mockups and product films of a live app, directed from Claude. The first choice for mockup videos |
| ★ manim-explainer-video | this repo | Narrated 3Blue1Brown-style explainers on any topic, 6 to 20 minutes: storyboard, Manim scenes in 2D and 3D, ElevenLabs narration synced word by word, 4K render and a YouTube package |

**3D**

| Skill | Repo | Use |
|---|---|---|
| blender-by-parts · blender-to-web | [cth9191/blender-to-web](https://github.com/cth9191/blender-to-web) | Agents build a detailed model in Blender from a file of numbers, then take it to a live Three.js page. Needs Blender 5, Python with Pillow, and Node |
| anymachine | [apekshik/anymachine](https://github.com/apekshik/anymachine) | A pipeline, not a skill: working machines (hinges, hydraulics, rigs) built in Blender Python from a reference image |

**Stack**

| Skill | Repo | Use |
|---|---|---|
| ★ vercel-react-best-practices | vercel-labs/agent-skills | Vercel's React and Next.js performance rules |
| ★ react-patterns · react-performance | affaan-m/ECC | Hooks, server/client boundaries, Suspense |
| ★ prisma-patterns | affaan-m/ECC | Schemas, queries, transaction and serverless traps |
| ★ react-native-patterns | affaan-m/ECC | Expo Router, TanStack Query, lists |
| postgres-patterns · database-migrations | affaan-m/ECC | Postgres and migrations |
| swiftui-patterns · swift-concurrency-6-2 | affaan-m/ECC | iOS |
| ★ error-handling | affaan-m/ECC | Typed errors, retries, messages users can act on |
| ★ conventional-commit-review | affaan-m/ECC | Commit messages |

**Workflow**

| Skill | Repo | Use |
|---|---|---|
| ★ brainstorming · systematic-debugging · verification-before-completion | [obra/superpowers](https://github.com/obra/superpowers) | Think before building, debug with method, prove it works |
| writing-plans · executing-plans · test-driven-development · using-git-worktrees | obra/superpowers | Plan and execute larger changes |
| fullstack-guardian · spec-miner · the-fool · debugging-wizard | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | Specialist roles |
| create-plans · debug-like-expert · create-agent-skills | [glittercowboy/taches-cc-resources](https://github.com/glittercowboy/taches-cc-resources) | Planning and writing skills |
| gsd (Get Shit Done) | [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | Phase-based project execution |
| obsidian-markdown · json-canvas · obsidian-bases | [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | Writing to an Obsidian vault |
| skill-creator · docx · pdf · pptx · xlsx | [anthropics/skills](https://github.com/anthropics/skills) | Writing skills, office files |

</details>

<br>

## Mods

Mods change Claude Code itself: panes beside the chat, bands above the prompt, hooks on every tool call.

### comunitat

<p align="center">
  <img alt="One Claude crab per running subagent, dressed for the tool it is using" src="assets/comunitat-crabs.svg" width="100%">
</p>

My mod. When Claude starts subagents, a panel opens and each one shows up as the Claude crab, **dressed for the tool it's using right now**: a detective reading, a pirate searching, an engineer at the terminal, an astronaut on the web. Next to each crab: its task, the file or command it's on, the model, how long it's been running and how many tools it has used. Finished agents fold into a list marked ✓, ✗ or ■.

`/projecte` opens a second panel: a live map of the repository.

- **Now**: what needs you, each item linked to GitHub. PRs ready to merge, failing CI, changes requested, PRs waiting for review and for how long, unreleased commits, stale branches, merged branches to delete. Also the team (one color per person, git identities merged) and every branch with its task, PR, CI and the agents working on it.
- **History**: the project's whole life on the base branch. Each branch is an arc in its author's color, from its first commit to its merge. Releases sit underneath.

It refreshes every two minutes while open, and fetches from GitHub every ten. Animated crabs in the desktop app, a text version in the terminal and VS Code, and the animations stop when the system asks for reduced motion.

```text
/plugin install comunitat --marketplace Jsolee/jsolee-kit
```

> [!NOTE]
> PR data needs [`gh`](https://cli.github.com) signed in; without it the panel still shows branches.

### Mods I run

Other people's mods I keep on every day.

| Mod | What it does | Install |
|---|---|---|
| **filetree** · [data-goblin](https://github.com/data-goblin/claude-code-filetree) | File tree of the session with git status, lines changed, and a shimmer on files Claude touches | `/plugin install filetree --marketplace data-goblin/claude-code-filetree` |
| **savvy-progress** · [JohnnyVizz](https://github.com/JohnnyVizz/claude-kit) | Progress bar above the prompt and a live agents panel. comunitat's crabs come from here. | `/plugin install savvy-progress --marketplace JohnnyVizz/claude-kit` |
| **cache-tax** · [karanb192](https://github.com/karanb192/claude-code-mods) | Stops a cold send once and shows its price, keeps the one-hour prompt cache warm for as long as you set | `/plugin install cache-tax --marketplace karanb192/claude-code-mods` |
| **ponytail** · [DietrichGebert](https://github.com/DietrichGebert/ponytail) | Forces the laziest solution that works: YAGNI, stdlib first, the shortest diff | `/plugin install ponytail --marketplace DietrichGebert/ponytail` |
| **blast-radius** · [Anthropic playground](https://github.com/anthropics/claude-code-playground) | Holds risky shell commands (`rm -rf`, `reset --hard`, force push, migrations) and shows what they'd change, with Proceed and Cancel | see below |
| **replay-theater** · [Anthropic playground](https://github.com/anthropics/claude-code-playground) | Steps through the file edits of the last turn, one diff at a time | see below |

<details>
<summary>Installing the playground mods</summary>
<br>

Their marketplace lives in a subfolder of the repo, so add it from a clone:

```bash
git clone --depth 1 https://github.com/anthropics/claude-code-playground
```

```text
/plugin marketplace add ./claude-code-playground/claude-code/mods
/plugin install blast-radius@claude-code-playground-mods
/plugin install replay-theater@claude-code-playground-mods
```

</details>

<br>

## Prompts to try

Paste these into Claude Code with the kit installed.

```text
Use jsolee-kit to redesign the hero. Pull three references from supahero and land-book,
tell me in one line what you take from each, then build it.
```

```text
Audit this landing against the jsolee-kit house rules and the ship checklist.
List every violation with file and line, then fix them.
```

```text
Add one signature motion moment to the pricing page with GSAP ScrollTrigger.
Honor prefers-reduced-motion and keep everything else still.
```

```text
Use jsolee-kit to build our order-shipped email. Pull references from reallygoodemails,
tell me what you take from each, and make it work in Outlook, in dark mode and with images off.
```

```text
Use jsolee-kit to design a logo for this product. Three ideas in black first, test the best
one at 16 px, then write the one-page brand system into DESIGN.md.
```

```text
Make a 10-minute explainer on how public-key cryptography works, for undergraduates.
Use manim-explainer-video and start with the grilling session.
```

```text
Make a 16-second film of yourapp.com with Fresnel: record the sign-up flow, cut to the music
and end on the logo.
```

```text
I'm about to build an onboarding flow in Expo. Which skills from jsolee-kit should I use, and in what order?
```

<br>

## FAQ

<details>
<summary><b>Does it work with Cursor, Codex or other agents?</b></summary>
<br>

The skill does: `SKILL.md` is plain Markdown, and the `skills` CLI installs it into many agents (drop `-a claude-code` and it asks which). The mods are Claude Code only.

</details>

<details>
<summary><b>Why not copy the 59 skills into this repo?</b></summary>
<br>

Licenses, and freshness. Each skill installs from its author's repo, keeps its license, and stays current with `npx skills update`. This repo only holds what's mine.

</details>

<details>
<summary><b>How do I see or remove what <code>install.sh</code> added?</b></summary>
<br>

`npx skills list` shows what's installed, `npx skills remove <name>` takes one out.

</details>

<details>
<summary><b>This is too loud for my project.</b></summary>
<br>

Then say so. The kit asks for one picture from your subject's own world, finished well, and your brief wins over everything in it. "Make it quieter" works too, through `impeccable`. Product screens people use all day usually want the smaller move: see the clinic's front desk in [Six real situations](#six-real-situations).

</details>

<details>
<summary><b>Some rules are too strict for my brand.</b></summary>
<br>

They're mine, built from the tells I kept catching in my own projects. Your brief and your design system win over them. To change them for good, fork the repo, edit `skills/jsolee-kit/SKILL.md` and `references/finish.md`, and install from your fork.

</details>

<details>
<summary><b>Will it slow Claude down or eat my context?</b></summary>
<br>

The skill is under 80 lines and only loads for design work. The catalogs in `references/` load only when the task calls for them. A page does take longer: in the [study](evals/README.md), about 8 minutes against 5.

</details>

<br>

## Contributing

PRs welcome. For a quick idea, [open a suggestion](https://github.com/Jsolee/jsolee-kit/issues/new?template=suggest-reference.yml) instead. Especially wanted:

- **A reference site**, with one line on what to take from it.
- **A house rule**, with the tell and the fix, ideally as a `diff`.
- **A skill you use every day**, with its repo and when to reach for it.

Keep `SKILL.md` short: longer lists go into `references/`. A change to the method needs a run on a brief the kit hasn't seen: see [`evals/`](evals/README.md).

<br>

## Credits

The skills this kit points to belong to their authors: [Paul Bakaus](https://github.com/pbakaus/impeccable), [Jakub Krehel](https://github.com/jakubkrehel/skills), [Leonxlnx](https://github.com/Leonxlnx/taste-skill), [Together AI](https://github.com/Nutlope/hallmark), [mankidev](https://github.com/mankidev/antialgorithm), [juliobsz](https://github.com/juliobsz/skills), [blader](https://github.com/blader/humanizer), [Checklist Design](https://github.com/Checklist-Design/skills), [kaankiziltug](https://github.com/kaankiziltug/logo-design-skill), [cth9191](https://github.com/cth9191), [oil-oil](https://github.com/oil-oil/oil-motion), [alexszczurek](https://github.com/alexszczurek/before-skills), [Emil Kowalski](https://github.com/emilkowalski/skills), [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [GreenSock](https://github.com/greensock/gsap-skills), [HeyGen](https://github.com/heygen-com/hyperframes), [Vercel](https://github.com/vercel-labs/agent-skills), [Resend](https://github.com/resend/resend-skills), [affaan-m](https://github.com/affaan-m/ECC), [obra](https://github.com/obra/superpowers), [zarazhangrui](https://github.com/zarazhangrui/frontend-slides), [Jeffallan](https://github.com/Jeffallan/claude-skills), [glittercowboy](https://github.com/glittercowboy/taches-cc-resources), [kepano](https://github.com/kepano/obsidian-skills) and [Anthropic](https://github.com/anthropics/skills). comunitat's pixel crab and its costumes come from [savvy-progress](https://github.com/JohnnyVizz/claude-kit) by johnnyvizz (MIT; the notice is in [`crab.ts`](plugins/comunitat/hooks/crab.ts)). The photos in [`examples/real/`](examples/real) come from Unsplash; each photographer is credited in [its README](examples/real/README.md#photos). The five app genres in [`apps.md`](skills/jsolee-kit/references/apps.md) come from [Buildercult](https://www.youtube.com/watch?v=w7k7Z-6Cg44); [`native.md`](skills/jsolee-kit/references/native.md) leans on Wyatt Feaster's and Tim Gabe's videos, and [`micro.md`](skills/jsolee-kit/references/micro.md) on Jakub Antalik's interaction studies. The film was made with Fresnel. The earlier demo film used "Happy Beats / Business Moves Vol. 1" from [ende.app](https://ende.app/en) and sound effects by [Kenney](https://kenney.nl) (CC0).

<br>

## Star history

<a href="https://star-history.com/#Jsolee/jsolee-kit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Jsolee/jsolee-kit&type=Date&theme=dark">
    <img alt="Star history" src="https://api.star-history.com/svg?repos=Jsolee/jsolee-kit&type=Date" width="100%">
  </picture>
</a>

If the kit saved you from one more indigo gradient, a ⭐ helps other people find it.

<br>

<p align="center">
  <sub>MIT · Made by <a href="https://joan-sole.com">Joan Solé</a>, fullstack developer</sub>
</p>
