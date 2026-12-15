# Micro-interactions: a menu

Eighteen small moves, after a set of interaction studies by Jakub Antalik that went around in December 2026. Pick the two or three the product repeats most; every one you add is one more thing to tune. Never animate what the user repeats all day.

| Move | Where it earns its place | Web | SwiftUI |
|---|---|---|---|
| 3D tilt | A hero object, a card you hold | pointer or gyro to `rotateX/Y`, `perspective` on the parent | `TiltSource` (motion) into the model's turn |
| Number pop-in | A count that changes: score, streak, points | tabular figures, a short vertical roll | `.contentTransition(.numericText())` with `.animation(_, value:)` |
| Tab swap | A segmented control | a sliding pill with a shared layout id | `matchedGeometryEffect` |
| Confetti burst | A real win, once | a canvas burst from the button, 600 ms | rays and motes from the object |
| Gooey plus reveal | A + that opens options | an SVG goo filter, a few shapes | `Canvas` with `alphaThreshold` and `blur` |
| Icon swap | Play and pause, copy and done | cross-fade with a small rotate and scale | `.contentTransition(.symbolEffect(.replace))` |
| Success check | A task finished | an SVG path with `stroke-dashoffset` | `.symbolEffect(.bounce, value:)` on a checkmark |
| Avatar group hover | Who is in this | overlap, spread on hover | `HStack` with negative spacing, spacing animates |
| Card stack | A pile to flip through | offset and scale by index | `ZStack` with `offset` and `scaleEffect` by index |
| Error shake | A wrong answer | `translateX` keyframes, 300 ms | `keyframeAnimator` on a counter of wrong moves |
| Input clear with dissolve | A field you empty | opacity and blur out, then clear | `.transition(.opacity)` plus blur |
| Skeleton loader | A wait over about 400 ms | gray blocks with a moving highlight | `.redacted(reason: .placeholder)` plus a shimmer |
| Text reveal, shimmer | A status that is working ("Analysing") | `background-clip: text` with a moving gradient | a masked gradient that slides across the text |
| Dropdown morph | A menu that grows from its button | animate `clip-path` or height from the trigger | `Menu`, or `matchedGeometryEffect` into a card |
| Toast | An event while the user is elsewhere | fixed region with `role="status"`, 3 to 4 s, dismissible | one `ViewModifier` on the shared background; see `native.md` |
| Open and close like | A toggle that means something | scale pop and a fill, 250 ms | `symbolEffect(.bounce)` and `.sensoryFeedback` |
| Learn more | A link that points | arrow slides 4 px | the same, on `isPressed` |
| Checkbox check | A to-do | the tick draws itself | `checkmark` symbol with `.contentTransition` |

Rules: duration 150 to 300 ms, ease-out, one haptic on iOS for what you touch. Honor reduced motion by replacing the movement with a fade.
