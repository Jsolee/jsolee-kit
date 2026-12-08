# App screens: pick a genre

Asked for an app with no direction, a model builds the average of every app: a gradient from the calm ones, emojis from the cute ones, stat cards from the dashboards, white space from the minimal ones. It has no point of view, and people judge how good a screen looks in about 50 ms. The apps that earn picked one genre, kept its rules and broke one thing. The five genres come from Buildercult's [Why your vibe-coded app looks cheap](https://www.youtube.com/watch?v=w7k7Z-6Cg44) (November 2026).

## 1. Name the genre from what the user does

**Quiet**: productivity, planners, finance, travel, tools. Apps you open to get something done.
- Rules: neutral background with one accent, type does the work, big numbers and small labels, a lot of space, no decoration.
- Stand out: one signature moment worth a screenshot, calm everywhere else. Flighty takes over the lock screen and the Dynamic Island when a flight goes live; Structured shows the whole day as one colored timeline.

**Character**: habits, wellness, learning, companions, kids. Apps that need the user back every day.
- Rules: a character with real emotions, rounded shapes, bold colors you own, a big celebration for each win.
- Stand out: give the character a job. It changes because of what the user does, and the app stops working without it (Finch, Duolingo, Tolan). A mascot sitting in a corner is decoration.

**Atmosphere**: sleep, meditation, focus, mood. Apps the user steps into.
- Rules: full-screen imagery or 3D, dark or soft color, slow motion, very little text, sound as part of the design.
- Stand out: one material nobody else owns, used everywhere: the home screen, the score, the ads. Calm sells a lake; Opal built its brand on one gem.

**Data**: fitness, health, sleep, money. Apps that turn a life into numbers.
- Rules: one hero number per screen, color that means something (green good, red warning, never decoration), rings and gauges instead of tables, numbers that roll.
- Stand out: say what the number means in plain words, next to it. Bevel gives every score a coach's line.

**Loud**: social, events, dating, creators. The user's taste is the product.
- Rules: huge expressive type, the user's content as the design, themes and effects to pick and copy.
- Stand out: a strict layout underneath, only the skin is loud. Every theme someone picks is a reason to share and to pay (Partiful).

Genres move. Trackers went from a dashboard (MyFitnessPal) to a pet (Finch): people drop a chore, not something that needs them. If the app asks for a daily log, try Character before Data.

## 2. Apps that work outside the app

When the job happens where the user already is (home screen, lock screen, Dynamic Island), design the widget first, the notification second and the app last. A widget gets two seconds and a few centimeters: one number, one action, readable at a glance. The app is the settings.

A notification may be the screen people see most. Make it specific, well timed and human: what happened and what to do, not "Don't forget to log today". When reminders stop working, say so and stop sending them.

## 3. What every genre shares

- One job per screen. One system: one font family, one icon set, one spacing scale.
- Motion that settles like a real object: SwiftUI's `.smooth` or `.snappy`, no bounce.
- Copy that sounds like a person (`humanizer`). A blocked action says what rule the user set and why, not "Access denied".
- Design the moments AI skips: the empty screen, the error, the win (`state-machine`, `break`).

## 4. Build the app's design language

1. List the apps that earn most in the category: the App Store's top grossing chart, or [AppMonkey](https://appmonkey.io) (revenue estimates by category, with an MCP for Claude; the MCP is paid, and it comes from the same people as the genre map).
2. Pull their real screens from Mobbin, their store pages from before.click ([inspiration.md](inspiration.md)).
3. Name their genre and write their rules down as values: colors, type, spacing, corner radius, motion, voice.
4. Find what they all do the same way. That's the default to break (`antialgorithm`).
5. Add what's yours: your color, your character, your voice. Write it all into `DESIGN.md`; every screen reads it first (step 1).
