# Native apps: feel, rewards, proof

Learned building a native SwiftUI game-like app. Pick the genre first with [apps.md](apps.md).

## Make it feel expensive

- **Every button gives**: scale to 0.96 and one soft haptic, written once in the button style, never per screen.
- **Haptics are a vocabulary**, not one buzz. Short transients for what you touch (press: intensity 0.4, sharpness 0.35; changing tab: 0.36 / 0.8; a piece set down: two knocks 30 ms apart). Shapes for what you watch: a continuous hum with intensity curves while something charges, ticks closing in, a heavy double knock when it breaks, splinters falling further apart.
- A Core Haptics parameter curve scales everything in its pattern: play the hum and its curve as one pattern, the knocks as another. Stop them if the finger lifts. Offer an off switch.
- Nested corners are concentric (outer = inner + padding), targets are 44 pt, a play triangle is nudged 1 or 2 pt right, swapped symbols use `.contentTransition(.symbolEffect(.replace))`, changing figures use `monospacedDigit()`.
- A wrong move shakes the board once (`keyframeAnimator` on a counter), with the haptic. Counts that change roll with `.contentTransition(.numericText())`. Fade a cluster of overlapping views with `.compositingGroup()` before `.opacity`, or the overlaps show. Red is never alone: the timer in its last seconds also says so in words.
- An event that happens while the user is elsewhere (a mission done, a reward earned) is a toast, not something found the next day: one `ViewModifier` with an overlay that reads a queue on the data model, attached where every screen already gets its background. Full-screen covers don't inherit the root's overlay, so the shared background modifier is the place. Haptic once per item, an accessibility announcement, 3 to 4 s, tap to dismiss, and say nothing for what was caught up at launch.
- Few places, one thing to do: three tabs, one primary button per screen. When you cut screens, list every action the old ones had and check each still exists.

## Never leave someone guessing

Mostly from Wyatt Feaster's videos on why apps feel [expensive](https://www.youtube.com/watch?v=SAxKK5fbjbc) or [cheap](https://www.youtube.com/watch?v=q4TdOOkCDbw), and on the [psychology behind it](https://www.youtube.com/watch?v=MVOpq3WRnbo).

- Progress is countable and names what adds to it today: "2 points to go: today's puzzle adds one", never a bar that just is.
- Design the best moment and the last one, and fix the worst: a wrong answer shows why (play the reply that punishes it), a finished task shows what it moved.
- Every empty, locked, finished or failed state says how it is obtained or what to do next. An empty slot you can tap and be told nothing is a dead end.
- Of the choices on screen, mark the one that is different (the one that completes a set).
- Buttons name their outcome. Ask for a permission at the moment it is useful, after the app has given something.
- A wait says what it is waiting for. Never pad it to look busy. Never animate what the user repeats all day.
- A premium look is a decision only this product would take. Name it before each release ([Tim Gabe](https://www.youtube.com/watch?v=pqWPKgfBDiw)).

## A reward worth coming back for

The loop that worked: effort fills something you can see, you choose between two, you hold to open it, it comes out, it takes its place in a set, and a complete set changes the product (you play with it). A reward you can only look at wears off.

- It must never end. When the fixed set is complete, rewards keep coming from three sources that need no server: weekly goals (three, the same for everyone, each paid once and kept by week), a monthly item that does not return, and "finds" made from a number (a pattern and two colors drawn from a seeded hash, a rarity by pattern) so nothing is stored and there is no last one. Keep the finds out of the fixed count, and show a few with a button for the rest, since the list only grows. A league against rivals needs real people; without a server it would be invented, so leave it out.
- The first one costs almost nothing; later ones a steady amount. Simulate the economy in thirty lines (an occasional, a regular and a daily user) before building.
- Nothing is lost, expires or is sold. Old rewards turn into new ones on update.
- Show the empty places as silhouettes. Offer the sets closest to complete.
- Settle what is inside before it is opened (a stable seed), and save at the moment it breaks: quitting can't reroll it or lose it.
- Only usable whole: half sets mixed on screen look like a mess.

Timing of an opening that felt right: hold 2 s with cracks landing on the haptic ticks; draw in for 0.16 s; flash under 0.3 s; splinters 1 to 2.4 s; name at +0.85 s; it drops into its slot at +0.55 s and the thunk lands 0.24 s later; buttons last. Reduce Motion keeps the haptics and cross-fades. Write widgets, files and images after the animation, never on the frame it breaks.

## Art rendered in Blender

When an object is the brand, render it: `Blender -b -P script.py`, materials driven by parameters so a new variant is one line; stills as WebP at 360 px. Blender exits 0 when the script throws, so check the files exist, and make the batch script resume. What has to move is drawn live from the same meshes: [realtime-3d.md](realtime-3d.md).

## SwiftUI traps

- A `fullScreenCover` or `sheet` closure can build your `@Observable` model again; `@State` keeps the first and drops the rest. Keep `init` inert and start timers, engines and holds in an idempotent `onAppear` method.
- `self.times?[i] = max(0, (self.times?[i] ?? 0) - dt)` on an observed property traps at runtime (exclusive access). Read the array out, change it, write it back.
- `.scrollIndicators(.never)` does not reach sheets or full-screen covers; set it inside each.
- A drag cancelled by the system never calls `onEnded`. For press-and-hold, track it with `@GestureState`.
- `onAppear`/`onDisappear` that start and stop something shared must not depend on a flag that changes in between.
- A share image drawn in `body` runs on every update, at screen scale. Draw it once, `format.scale = 1`.
- Widgets refuse large images: downscale. New fields in a shared `Codable` file are optional, or old files stop decoding.
- Something that presents itself (a reward, a tip) rechecks after its delay that nothing else is on screen.
- An entrance animation inside a full-screen cover waits for the cover to arrive, or it is seen flying over the screen behind.
- A view that is leaving still takes touches. When one screen replaces another inside a `ZStack`, give the arriving one a higher `zIndex`, or a quick press lands on the old one.
- What breaks or vanishes needs `.transition(.identity)`: the default cross-fade leaves it drawn over what replaced it.
- One task variable per job: cancelling "the reply task" to stop an extra animation also cancels whatever else it held.
- A cover whose content reads state that can change goes blank under the user. Use `fullScreenCover(item:)` with the value captured.

## The store listing

- One continuous drawing across all the screenshots, with a device now and then straddling two, reads as a product; nine separate cards read as a template. Draw the backdrop from something real in the app (a ridge that is a real game's graph).
- Script it: a debug launch argument per screen, `simctl` captures per language, 3D devices with Fresnel, one command to rebuild all of it when the UI changes.
- In App Store Connect, check which language is selected after every switch and before saving: a stale click adds a localisation.

## Opponents and timed modes

- Order bots by something true in the product's world, not by an Elo you cannot calibrate, and prove the order by self-play in a test.
- Weak bots may blunder but should not hand over pieces for nothing past the first levels; that is what people complain about.
- Drive a timed mode in a test until it ends: it catches crashes no screenshot shows.

## Prove it in the simulator

- Seed a state by writing the app's data file in `xcrun simctl get_app_container <udid> <bundle> data`, then relaunch. Preferences live in the plist inside that container: `defaults write <container>/Library/Preferences/<bundle>`, not the bundle name.
- A debug launch argument that opens each screen (`-scene vitrine`) pays for itself.
- Judge motion from `simctl io <udid> recordVideo` and `ffmpeg` frames, on an idle machine: under load the simulator drops frames.
- The simulator has no haptics: say they are untested until they run on a phone.
- `xcodebuild test` can hang after the last test: wrap it, `perl -e 'alarm 480; exec @ARGV' xcodebuild …`.
- Audio engines can hang a headless simulator: keep them behind the sound setting and turn it off for tests.
