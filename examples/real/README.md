# Six real situations

Six fictional businesses with ordinary jobs to do. Each folder holds two files:

- `after.html`: built with jsolee-kit (the workflow, the references, the skills it points to).
- `before.html`: a staged AI-slop version of the same brief, made on purpose with the [20 slop signals](../../skills/jsolee-kit/references/slop.md). It shows what the kit steers away from. It is not a recording of Claude without the kit; that honest test lives in the main README.

Photos come from Unsplash (free licence), credited at the end. Open any file in a browser: they're single HTML pages, and the forms, the invoice and the availability checker work.

## The study

Before writing the briefs I captured the 43 sites in the kit's [reference library](../../skills/jsolee-kit/references/inspiration.md) at 1440 px and read them side by side. Three didn't make it: land-book and deck.gallery blocked the headless browser, and igloo.inc rendered black. What the pages that sell a real business have in common:

1. **Real material carries them.** Photos of the food, the shop or the street, or the product's own interface at a size you can read. Decoration never stands in for it.
2. **Confident, calm type.** One large size, set well. A second face only where it earns its place.
3. **Space and a short palette.** A ground, an ink and one accent, often lifted from the photo.
4. **A plain ask.** A price, a booking form or a sign-up, on the first screen or one scroll down.
5. **Loud is for launches.** The award-winning motion and 3D pages suit studios and product launches. A bakery sells appetite; a clinic sells trust.

The last point changed the kit: the Commit rule in [`SKILL.md`](../../skills/jsolee-kit/SKILL.md) now asks for the volume the business needs, and for real material first.

## How they were made

Each `after.html` was built by one Claude Code agent (Claude Opus 5.5) following the kit:
- It read the brief, wrote three directions and threw away the default.
- It took something specific from two or three of the captured references.
- It built with the skills the kit maps: `impeccable`, `design-taste-frontend`, Jakub Krehel's `better-*` skills, `emil-design-eng` and `make-interfaces-feel-better`. The email added `email-best-practices` and `react-email`, and the identity added `brand` and `design`.
- It checked every screen in headless Chrome at 1440 and 390 px, then ran the slop check.

Each `before.html` came from one agent told to hit as many slop signals as it could, with the same facts and no photos.

**Then a second pass, to gallery level.** The first versions were calm, correct and attractive, and nobody would have gasped. Each page went back to an agent with one bar: good enough to be featured on Awwwards, Godly, Land-book or Brand New, and still exactly right for the business. The brief asked for:
- one big idea you can see on the first screen;
- photography used boldly and type at poster scale;
- a composed grid with tension;
- one signature motion moment (GSAP and ScrollTrigger, honouring reduced motion);
- a hover or focus state on everything interactive.

Each agent studied three to five live award-winning sites in its category, then went round at least three times: screenshots at 1440 and 390 px, the three weakest spots, fixes. That bar is now in the kit as [`references/gallery.md`](../../skills/jsolee-kit/references/gallery.md).

## The briefs

### Pliego, invoicing for freelancers in Spain (landing page)

Pliego lets autónomos send invoices that already meet Spanish rules (VeriFactu, IRPF withholding, VAT) from a phone or a laptop, and drafts the quarterly VAT return (Modelo 303) from those invoices. One plan: €9 a month, first three months free, cancel any time. Built in Valencia by two people who were freelancers for ten years.

The page sells calm: "your quarter is already done". It needs the product in use (an invoice being created, with the IRPF line computed), the three things it does, the price, and a sign-up.

Photo: a desk by a window ([photo-1654372066425-d0a1eccb2549](https://unsplash.com/photos/1gwWda2hbi0)).

### Fibra Gràcia, a neighbourhood fibre co-op (pricing page)

A cooperative that runs fibre in Gràcia, Barcelona. Members own it; no contract term, no installation fee, prices that only change by vote at the yearly assembly. 2,140 member households.

Plans:
- 300 Mb, €24 a month
- 1 Gb, €32 a month (most members)
- 1 Gb + landline, €38 a month

Plus a one-off €50 member share, returned if you leave. The page needs the three plans, an availability checker (street and number), what membership means, and the next assembly date (Thursday 21 January 2027, Casal del Barri).

Photo: Eixample facades with trees ([photo-1666990322608-6b16ce27a35b](https://unsplash.com/photos/98npNmI_zVk)).

### Clínica Dental Mar, reception dashboard (product UI)

A three-chair dental clinic in Barceloneta. The screen sits on the front desk all day. Today is Thursday 3 December 2026, 10:40. The receptionist needs: who is in each chair and how late it's running, who is in the waiting room, the day's schedule (about 18 appointments), patients to call back (recalls due), and unpaid balances to collect at checkout. Two dentists (Dra. Puig, Dr. Ferrer) and a hygienist (Laia).

It must be readable at a glance from a metre away and stay calm all day.

### Bodega Llum, a natural wine bar (website)

A small natural-wine bar and kitchen in Poblenou, Barcelona, open Tuesday to Saturday from 18:00. Forty wines, twelve by the glass, a short menu of plates that changes weekly. Bookings for up to 8; the bar counter is kept for walk-ins.

The site needs: the mood, this week's glasses and plates with prices, a booking form (date, time, people), hours and address (Carrer de Pujades 112).

Photos: bottle shelves ([photo-1596641069082-b1d5ac2b6fc1](https://unsplash.com/photos/Itd6WPgPU2w)), orange wine on a terrace ([photo-1647183362892-439e33208224](https://unsplash.com/photos/VdXeANPXqrI)), natural wines on a shelf ([photo-1705917893237-87fbd7dcff11](https://unsplash.com/photos/c6YzyhazaNI)), a single glass ([photo-1662738221889-2344690f7dc1](https://unsplash.com/photos/WT_r3dUwx6I)), small plates ([photo-1780821531390-d381eb3fc3e9](https://unsplash.com/photos/iJaqT7lRwPA)), bread and plates ([photo-1607374739836-e594a445c7f6](https://unsplash.com/photos/iB3I42BMlKc)).

### Bodega Llum, booking confirmation (email)

Marta's booking: Thursday 10 December 2026, 21:00, 4 people, a table inside. The email confirms it, lets her change or cancel, adds it to her calendar, gives the address and how to get there (Llacuna metro, L4), and says the one thing to know (the table is held for 15 minutes).

Photo: glasses in low light ([photo-1662738221342-8106801cee08](https://unsplash.com/photos/qRfjRzzily0)).

### Forn Mirall, a bakery (logo and brand sheet)

A sourdough bakery in Sant Antoni, Barcelona, opened in 1962 and taken over by the founder's granddaughter. Long ferments, a wood-fired oven, a short list: pa de pagès, a rye loaf, coca, croissants on weekends. "Mirall" means mirror; the shop has an old mirror behind the counter.

The sheet needs: the logo (mark and wordmark), the palette, the type, and the identity applied to a paper bag, the awning, a price label and an Instagram post.

Photos: a scored loaf ([photo-1638788449271-9bb9121c1bfc](https://unsplash.com/photos/i43GqebrlbY)), a cut loaf ([photo-1656945731569-d621bfce4ca3](https://unsplash.com/photos/hhTv305D4kw)), bread and bags on shelves ([photo-1780409903258-6e44752cb616](https://unsplash.com/photos/jOVCr-bxZlI)), a storefront with an awning ([photo-1775637659246-a508a5baa4eb](https://unsplash.com/photos/9cz_zzcgFYg)), a loaf on a counter ([photo-1686154596696-d6f594a98af9](https://unsplash.com/photos/NPYmhef4kX4)).

## What each one chose

| | The big idea | The signature moment | Type | Studied |
|---|---|---|---|---|
| Pliego | The invoice is paper, and the quarter files itself | Eighteen invoices stack up through October, November and December while the Modelo 303 fills itself, and the scene ends on "Done before 30 January" | Ibarra Real Nova, cut for Ibarra's 1780 *Quixote*, with Atkinson Hyperlegible Next for figures | Mercury, Stripe Press, Found, Apartamento |
| Fibra Gràcia | The map of Gràcia is the price list | A line of light runs down each connected street, the street's name fills the screen, then the count rises to 2,140 households | Archivo at its narrowest and heaviest | Festa Major de Gràcia posters, Primavera Sound, Dutch Design Week, Stamen |
| Clínica Dental Mar | Three chairs, one now line | Send Marc in: his name travels from the waiting room to chair 2, the chair fills with green, his block slides into the timeline | Atkinson Hyperlegible Next, tabular figures | Notion Calendar, Linear, Things |
| Bodega Llum | Light through a glass of wine | The glass beside the list takes the colour of each of the twelve wines as you scroll or hover, from pale pét-nat to Etna red | Commissioner, flared, "Llum" at weight 240 | Casa Momo, The Rechabite, Blanchette Soho, Noble Rot |
| Bodega Llum email | A ticket for Thursday night | 21:00 as wide as the column, and a tear-off stub for when plans change | Young Serif, Charter (Georgia in Gmail and Outlook) | OpenTable, Château de Pommard and Bar Bacetti on Really Good Emails |
| Forn Mirall | The identity painted on the real shop | The two cuts draw into the mark, which lands on the awning; strokes of light cross the name gilded on the old mirror | Trochut, Andreu Balius's revival of Joan Trochut's 1940s Barcelona printers' type, with Archivo | Hozon by AE Studio, Blanchette Soho, The Rechabite |

Each page kept at most one slop signal, by choice.

## Photos

From [Unsplash](https://unsplash.com/license), hotlinked from its CDN:

- Pliego: [a desk by a window](https://unsplash.com/photos/1gwWda2hbi0) by Annie Spratt.
- Fibra Gràcia: [Eixample facades](https://unsplash.com/photos/98npNmI_zVk) by Rita Candeias. The street map is drawn from [OpenStreetMap](https://www.openstreetmap.org/copyright) data, © OpenStreetMap contributors (ODbL).
- Bodega Llum and its email: [glasses in low light](https://unsplash.com/photos/qRfjRzzily0) and [a single glass](https://unsplash.com/photos/WT_r3dUwx6I) by Rick Barrett, [bottle shelves](https://unsplash.com/photos/Itd6WPgPU2w) by Gabriella Clare Marino, [natural wines](https://unsplash.com/photos/c6YzyhazaNI) by Ambitious Studio* | Rick Barrett, [small plates](https://unsplash.com/photos/iJaqT7lRwPA) by tommao wang.
- Forn Mirall: [a scored loaf](https://unsplash.com/photos/i43GqebrlbY) by Jens Meyers, [a cut loaf](https://unsplash.com/photos/hhTv305D4kw) by Yael Hofnung, [bread and bags](https://unsplash.com/photos/jOVCr-bxZlI) by wenbin sia, [a loaf on a counter](https://unsplash.com/photos/NPYmhef4kX4) by Ben Stein, [a shopfront](https://unsplash.com/photos/xr-zwOL-alM) by Se. Tsuchiya, [an old mirror](https://unsplash.com/photos/_NaHtuLyEnM) by Jason Leung, [an apron](https://unsplash.com/photos/admbIJdOxUs) by Maite Paternain, [a bread bag](https://unsplash.com/photos/CsEQS4PyKo8) by Gabre Cameron, [a tote](https://unsplash.com/photos/PENodSVsL1s) by Mediamodifier, [a card](https://unsplash.com/photos/UfKsb8GF4FA) by Avtar Singh, [a box](https://unsplash.com/photos/73rC6UnE4Ko) by Egor Komarov, [a phone](https://unsplash.com/photos/u1b6E6IkSGQ) by personalgraphic.com, [a laptop](https://unsplash.com/photos/j4uuKnN43_M) by Alex Knight.
