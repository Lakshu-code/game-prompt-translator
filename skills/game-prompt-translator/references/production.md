# Production: performance, mobile, multiplayer, bugs, polish, "like X"

Templates to adapt. These requests are vague about scope, so the first step is usually to measure or list.

**In this file:** optimise · mobile · multiplayer · polish · fix the bugs · better physics · make a game like X · finish it · clean up the code

## "Optimise it" / "Make it run faster"
*Also: "it's laggy", "the FPS is low"*

**Could mean**
- **GPU limited**: gets better at lower resolution.
- **CPU limited**: doesn't.
- **Spikes**: average is fine, but it hitches (memory clean-up, loading, shader compilation).
- **Input or network delay**: not performance at all.

**Check first:** profile the worst scene on the weakest target device. Guessing usually optimises the wrong thing.

**Better prompt**
```text
Aim: steady [60 fps] (16.7 ms per frame) on [target device] in the heaviest scene, looking the same to the player.
1. Baseline: average, worst 1%, longest hitch, memory and draw calls in [scene]. Say whether CPU or GPU is the limit, with evidence.
2. List the top 5 costs in ms.
3. Fix the largest, measure, commit, repeat. Usual suspects:
   - GPU: overdraw, shadow-casting lights, full-screen effects, resolution scale.
   - CPU: work every frame that could be every 10th, too many separate draws (batch or instance), physics pairs, pathfinding all at once.
   - Hitches: create-and-destroy (pool), loading on the main thread, shaders compiled on first use, allocations in the frame loop.
4. Quality settings that scale the most expensive items, with a sensible automatic default.
Keep: visual result in side-by-side screenshots, game behaviour, readable code.
Done when: a before/after table shows the target met for the average and the worst 1%, on the target device.
```

## "Make it work on mobile"
*Also: "port it to phones", "add touch controls"*

**Could mean**
- **Controls**: touch.
- **Performance and heat.**
- **Layout**: small screen, notches, thumbs.
- **Session shape**: interrupted, one-handed, two minutes long.

**Check first:** can the core action be done with one or two thumbs without covering what matters? If not, the design has to adapt, not only the controls.

**Better prompt**
```text
Aim: feels made for a phone: playable on a bus, with a thumb, for three minutes.
Change:
- Controls: prefer direct gestures ([drag to aim, release to fire]) over virtual sticks. If there's a stick, it appears where the thumb lands.
- Targets: at least 48 dp / 44 pt, 8 apart, in the lower corners. Nothing vital under thumbs.
- Layout: safe areas for notches and gesture bars, [portrait/landscape], text of at least 16 sp.
- Help: generous hit areas, more input buffering, light aim assist.
- Session: save on every pause, resume in under [3 s], rounds of [2-3 min].
- Performance: [30/60 fps] on a [4-year-old mid-range phone], with a third of each frame unused to limit heat. Compressed textures ([ASTC]).
- Phone manners: works muted, handles calls, low battery mode, offline.
Keep: the desktop version unchanged.
Done when: 15 minutes on the real device stays at target, without getting hot, and a new player finishes the first level one-handed.
```

## "Add multiplayer"
*Also: "make it online", "let me play with friends"*

**Could mean** very different amounts of work:
- **Same screen**: days.
- **Sharing**: ghosts, scores, taking turns online. Modest.
- **Online co-op**: large.
- **Competitive real-time**: very large, plus cheating and servers.

**Check first:** which one gives the feeling they want? Confirm before starting, because this touches every system.

**Better prompt**
```text
Aim: [two friends laughing at the same disaster]. Mode: [online co-op, 2-4 players], [real-time].
First: list what is shared state and what is local, and name systems that assume a single player. Show this plan before changing code.
Design: what do players do together that one couldn't? Add [2] interactions that need both.
Network:
- Authority: [host / dedicated server] decides. Clients send inputs, not results.
- Local player: predict at once, then correct smoothly when the server disagrees.
- Others: shown about 100 ms in the past, interpolated.
- Send [20-30] updates per second, only what changed and what's nearby.
- Fixed simulation step, with seeded randomness.
Sessions: invite code, join in progress, reconnect within [60 s], what happens when the host leaves.
Test from day one at 100 ms delay, 2% loss, with 2 clients on one machine.
Order: two moving players, one shared object, one enemy, then everything else.
Keep: single-player works offline throughout.
Done when: 30 minutes at 100 ms and 2% loss without a desync, and local actions still respond instantly.
```

## "Polish it"
*Also: "make it feel finished", "it feels unfinished"*

**Could mean**
- **Rough edges**: pops, gaps, placeholders, missing sounds.
- **Missing states**: empty, loading, error, pause.
- **Feel**: see `feel-and-controls.md`.

**Check first:** play from launch to quit as a stranger and write down every wince. That list is the job.

**Better prompt**
```text
Aim: nothing reminds the player that this was built. No wince between launch and quit.
1. Play through and list every rough edge: what, where, how often seen, how much it hurts, time to fix.
2. Sort by (times seen x how much it hurts) / effort. Fix the top [15]. Leave the rest on the list.
Look especially at:
- First minute, and the 5 most frequent actions.
- Things that pop: appearing, vanishing, camera cuts, menu changes. Give each 100-250 ms of transition.
- Silence where there should be sound.
- Edges: pause during anything, window resized, controller unplugged, save missing, zero items, a very long name.
- Leftovers: placeholder art, debug text, default icon, default font, spelling.
No new features.
Keep: behaviour and balance.
Done when: a second run-through produces a list under a third as long, and none of the top 15 are on it.
```

## "Fix the bugs" / "It's broken"
*Also: "it doesn't work", "something's wrong with..."*

**Could mean** a crash, wrong behaviour, a visual glitch, or a design they don't like. The last one isn't a bug.

**Check first:** expected, actual, steps, how often. Reproduce it before changing anything.

**Better prompt**
```text
Aim: find the real cause of [the player falls through the floor sometimes] and make sure it stays fixed.
1. Reproduce: smallest steps that trigger it. Note frame rate, speed, position and version. If it's occasional, automate [500] attempts.
2. Explain the cause in one sentence, with evidence (log, value, frame) before editing. If unsure, list hypotheses and test the cheapest first.
3. Fix the cause, not the symptom. No teleporting the player back up.
4. Look for the same mistake elsewhere.
5. Add a test or an automated scene that fails without the fix.
Common causes in games: fast objects skipping thin colliders, logic tied to frame rate, order of start-up, state left over after restart, two things changing the same value.
Keep: the change small. No refactoring in the same edit.
Done when: the original steps pass [500] times, at 30 and at 144 fps, and the explanation accounts for everything that was seen.
```

## "Make the physics better" / "More realistic physics"
*Also: "the physics are weird", "ragdolls are glitchy"*

**Could mean**
- **Unstable**: jitter, explosions, tunnelling.
- **Feels wrong**: floaty or weightless objects.
- **Not enough reacts.**
- **Real accuracy** (rarely needed outside simulators).

**Check first:** scale. Physics engines expect metres and kilograms. A 20-unit-high crate falls like a building.

**Better prompt**
```text
Aim: objects behave the way hands expect: heavy things resist, light things skitter, stacks stand until they're pushed.
Change:
- Scale: 1 unit = 1 m, real masses, with neighbouring bodies within a 10:1 mass ratio.
- Stability: fixed step [60 Hz], more solver iterations, continuous collision for fast or thin objects, sleep when still.
- Material pairs: friction and bounce for [wood, metal, ice, rubber].
- Gravity: [1.5-2x] for props if the scene feels like slow motion.
- Shapes: simple colliders, never detailed meshes on moving objects.
- Ragdolls: joint limits, inherit velocity from the animation, fade to a settled pose after [2 s].
- Characters: driven by controlled movement, not by raw forces. Push objects with a capped force.
- Sound and dust scaled to the strength of the impact.
Keep: puzzles and jumps that rely on current behaviour. Test each one.
Done when: a stack of [10] crates stands for 60 s, nothing passes through walls at top speed, and results match at 30 and 144 fps.
```

## "Make me a game like [X]"
*Also: "clone X", "X but with Y"*

**Could mean**
- **The feeling** X gives.
- **One mechanic** from it.
- **The genre**, with X as the best-known example.
- **All of it**: usually far beyond the scope.

**Check first:** "which moment in X do you love most?" One question that saves the project.

**Better prompt**
```text
Aim: the feeling of [quiet mastery over a hostile place] that [X] gives, in an original game about [a lighthouse in a sea of sand].
1. Break X down: core loop in 5 verbs, what creates tension, what rewards, what makes a session end. Mark the [2] things that cause the feeling.
2. Keep those two. Change the setting, the look, and at least one basic rule: [the resource is light, not food].
3. First build: one screen, one loop, [3 minutes] of play, plain shapes. Only: [move, gather, one threat, one upgrade]. Playable today.
4. Test whether the feeling is there. If not, adjust the loop before adding anything.
5. Grow one system at a time, always playable.
Original names, characters, art, music, levels and text. Mechanics can inspire. Content can't be copied.
Engine: [engine and version], for [platform].
Leave for later: [multiplayer, crafting, open world].
Keep: scope to the first build until the feeling is proven.
Done when: someone who loves X plays three minutes, says "oh, I know this feeling", and can also say what's different.
```

## "Finish the game" / "Get it ready for release"
*Also: "make it shippable"*

**Could mean**
- **Complete the content.**
- **Cut to what's done** (usually the better answer).
- **Release tasks**: builds, store page, saves, ratings.

**Check first:** is there a complete path from start to end credits? If not, that comes before everything else.

**Better prompt**
```text
Aim: a smaller game that is truly finished, rather than a bigger one that nearly is.
1. Inventory: every feature and level, marked done / nearly / started / idea. Be honest.
2. Cut or postpone everything that isn't needed for one complete path. Show me the cut list before removing anything.
3. Close the path: start, middle, ending, credits, back to the menu.
4. Must-haves: saves that survive updates, settings, pause, quit, remapping, subtitles, crash logging, version number.
5. Test: clean machine, no internet, full disk, longest play session, every ending.
6. Release: builds for [platforms], icon, store text, [5] screenshots of real play, a 30 s trailer plan, content rating, licences for all assets and fonts.
From now on: only fixes. New ideas go on a list for later.
Keep: the one thing players love most.
Done when: three people who've never seen it finish it from the store build, with no help and no blocking bugs.
```

## "Clean up the code" / "Make the code better"
*Also: "refactor this", "it's spaghetti"*

**Could mean**
- **Hard to change**: one edit breaks three things.
- **Hard to tune**: numbers buried in logic.
- **Hard to read.**
- **Slow**: that's optimisation, a separate job.

**Check first:** what change was painful last time? Improve that path, not everything.

**Better prompt**
```text
Aim: adding [a new enemy] means one new data file and one small script, with nothing else touched.
1. Map: what each script is responsible for, and who knows about whom. Name the 3 worst knots.
2. Safety first: automated checks or a recorded play-through covering [move, fight, save, load].
3. In small steps, each one playable and committed:
   - Tuning values into data files or exposed parameters.
   - Player states ([idle, run, jump, attack]) in one explicit state machine instead of scattered flags.
   - Systems announce events ("enemy_died"), and sound, score and effects listen.
   - Split files that do more than one job, starting with [player.gd].
4. Follow the engine's own conventions. No framework, no layers for imagined needs.
Keep: behaviour identical, including feel. No new features.
Done when: the recorded play-through matches before and after, and a test enemy is added in under [20 min].
```
