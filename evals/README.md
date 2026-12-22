# Does the kit help? The Opus 5.6 study

December 2026. Same brief, same model (Claude Opus 5.6, default effort), with and without the kit. Two models that don't know what is being compared pick the page they would ship.

**Short answer:** v1.7.2 didn't help. It tied with no kit and lost to one line, "Make visuals look better.", which is [Anthropic's own advice](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) for this model. The rewrite, now [`SKILL.md`](../skills/jsolee-kit/SKILL.md), beats that line on 10 of 12 pages it wasn't first written on, ties one and loses one.

![Four briefs the kit had never seen: the one-line prompt on the left, the new kit on the right](fresh-briefs.jpg)

## Results

Overall is the judges' average, 1 to 10. "First" counts verdicts.

| Round | Briefs | Version | First | Overall |
|---|---|---|---|---|
| 1. Baseline | A to D | no kit | 0/24 | 6.6 |
| | | one line | **21/24** | **8.2** |
| | | v1.7.2 | 3/24 | 6.1 |
| 2. Two candidates | A to D | k2, short rewrite | **18/24** | **8.1** |
| | | k3, v1.7.2 plus a paragraph asking for finish | 1/24 | 5.8 |
| | | one line | 5/24 | 7.5 |
| 3a. k4, repeat | A to D | k4 | **15/16** | **8.2** |
| | | one line | 1/16 | 6.8 |
| 3b. k4, new briefs | E to H | k4 | 12/24 | 7.6 |
| | | one line | 12/24 | 7.6 |
| | | no kit | 0/24 | 5.6 |
| 4. k5, new briefs, two builds each | I to L | **k5** | **32/32** | **8.2** |
| | | one line | 0/32 | 6.9 |
| 5. k5, where k4 only tied | E to H | **k5** | **11/16** | **8.0** |
| | | one line | 5/16 | 7.3 |

Round 5 by brief: clinic 4/4, film season 4/4, billing page 2/4, garden app 1/4.

Accessibility and layout barely differ: with or without the kit, Opus 5.6 almost always passes axe and fits 390 px. That part of the old kit was solving a problem the model no longer has.

**Cost, round 4:** $1.60 and 7.8 minutes a page with k5, $1.05 and 5.0 minutes with the one line (API list prices). A few runs that rendered 3D took 18 to 33 minutes.

## What we learned

1. **A long list of don'ts makes plain pages.** v1.7.2 pushed towards one huge word on flat color. The one line pushed towards drawing the subject.
2. **Adding "make it better" on top of the old rules doesn't fix it** (k3 came last). The rules had to go.
3. **What wins is a picture from the subject's own world, carried through the page,** better still when people can use it.
4. **Ambition without finish loses.** k4 pasted a rope over a photo and cloned a 3D audience. k5 added: choose a technique you can finish flawlessly, one visual language per page.
5. **The companion skills hardly get used.** Across every build with the kit, `antialgorithm` was the only one opened, once. The six steps and the long skill map were mostly read and skipped.
6. **The kit loads by itself:** in all 32 builds that had it, without being named.

## Be skeptical

- The judges are models (Sonnet 5.6 and Opus 5.6) looking at screenshots. They like illustration, and they don't use the page.
- 12 briefs, one or two builds each. Verdicts on the same page aren't independent: count pages, not verdicts.
- k2 to k5 were tuned on A to D, k5 also on what went wrong in E to H. Only I to L were never seen before.
- The kit was tested with 25 companion skills installed, not with hundreds, and only on Opus 5.6.
- An earlier round was thrown away: the builders could see what was being tested.
- The pages of rounds 1 and 2 were lost when the computer restarted; the numbers were already written down.
- Emails, logos, redesigns of existing sites and native apps weren't tested.

## Run it

Needs `claude` logged in and Playwright installed globally (`npm i -g playwright axe-core`). Each build costs about $1 to $2 of your plan.

```bash
python3 evals/run.py work A 1        # the working tree; also: bare, nudge, or a git ref such as v1.7.2
python3 evals/run.py nudge A 1
python3 evals/judge.py try work,nudge A1
```

Change the kit, then add a brief it has never seen. The old ones only tell you that you learned the old ones.
