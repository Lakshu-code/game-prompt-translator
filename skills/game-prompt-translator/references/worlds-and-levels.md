# Worlds and levels: layout, atmosphere, horror, exploration, puzzles

Templates to adapt. Distances assume a 1.8 m character moving at about 5 m/s. Convert to tiles or units as needed.

**In this file:** world feels alive · feels empty · more interesting level · bigger map · players get lost · scarier · more atmospheric · open world is boring · random levels feel the same · better puzzles · natural environment · tell a story through the world

## "Make the world feel alive"
*Also: "the world feels dead", "it's static"*

**Could mean**
- **Nothing moves** without the player.
- **Nothing reacts** to the player.
- **Nothing changes** over time.

**Check first:** stand still for 30 seconds, then walk through and touch things, then come back later. Which of the three fails?

**Better prompt**
```text
Aim: a place that was busy before the player arrived and will carry on when they leave.
Three layers, in this order:
1. Reacts (most noticeable): grass bends, birds scatter at [6 m], puddles ripple, doors creak, people glance up. Pick the 10 things players touch most.
2. Moves: one shared wind drives trees, cloth, smoke and sound. Small creatures with simple habits. Distant activity: smoke, lights, a train.
3. Changes: time of day, weather, and [2-3] lasting results of player actions ([the burned mill gets rebuilt]).
Sound: a constant bed plus random one-off details every [8-20 s] from believable positions.
Budget: full detail within [30 m], cheap versions beyond, nothing simulated out of sight unless it matters.
Keep: gameplay objects clearly different from ambient life.
Done when: a 30-second recording with no input is pleasant to watch, and a second visit differs from the first.
```

## "It feels empty"
*Also: "there's nothing to do", "the map is barren"*

**Could mean**
- **Too much space** for the content.
- **Visually bare**: missing middle-sized detail.
- **Nothing to do**: scenery without interaction.

**Check first:** time the walk between interesting things. More than about 30-40 s with nothing to see, decide or do is a spacing problem.

**Better prompt**
```text
Aim: there is always something ahead worth walking towards, and room to breathe on the way.
Change:
- Shrink first: cut or compress stretches longer than [30 s] without a decision, discovery or view.
- Three sizes of detail: large landmarks ([1 per 200 m]), medium clusters ([ruin, camp, fallen tree] every 40-60 m), small dressing gathered around the medium ones. Fix the medium layer first, since it's usually the missing one.
- Cluster, don't scatter: groups with clear gaps look natural, and even spacing looks computer-made.
- Give each cluster one small reason: a pickup, a view, a clue, a creature.
Keep: deliberate emptiness where it has a purpose (dread, awe). Mark those places.
Done when: from any point on the main route at least one point of interest is in view, and testers leave the path by choice.
```

## "Make the level more interesting"
*Also: "the level is boring", "better level design"*

**Could mean**
- **No central idea**: a string of rooms.
- **No development**: the same situation repeats.
- **Flat**: no height, no loops, no choice of route.
- **No rhythm** between tension and rest.

**Check first:** describe the level in one sentence without using its theme. If you can't, it needs an idea.

**Better prompt**
```text
Aim: a level built on one idea, [platforms that only exist while lit], explored until it surprises.
Structure:
- Introduce safely, develop, twist, then combine in a final test. Each step changes one thing.
- Rhythm: alternate intensity ([calm, skill, calm, fight, view, climax]). Sketch the curve before building.
- Layout: at least one loop that opens a shortcut back, two routes through the main space (fast and risky, slow and safe), and height differences that matter.
- Show the goal early, hide it, then reveal it again closer.
- One secret for people who look behind them.
- One memorable view or moment.
Build in plain blocks first, play it, then decorate.
Keep: player abilities and [6-8 min] length.
Done when: the block version is already fun, and testers can sketch the layout from memory.
```

## "Make the map bigger"
*Also: "the world is too small"*

**Could mean**
- **Feels small**: everything is visible at once.
- **Content runs out.**
- **Travel is too quick** to feel like a journey.

**Check first:** size multiplies cost and emptiness. Try making it feel bigger first.

**Better prompt**
```text
Aim: a world that feels as if it carries on past the horizon, without diluting what's in it.
Try in this order:
1. Block long views. Winding routes, hills and gates, so no spot shows more than [a third] of the map.
2. Go vertical: cellars, roofs, a cliff path. Same footprint, twice the space.
3. Imply more: distant places that can't be reached, roads leading off, people mentioning elsewhere.
4. Give districts strong contrast in shape, colour, sound and rules.
5. Only then add area: one new region of [size] with its own idea, at the same density as the best current region.
Technical: stream by region, simplify distant geometry, stay within [memory budget].
Keep: travel time between the places players visit most.
Done when: testers overestimate the map's size, and density per minute of walking hasn't dropped.
```

## "Players get lost" / "Players don't know where to go"
*Also: "make it clearer where to go"*

**Could mean**
- **Everything looks equally important.**
- **Areas look the same.**
- **Goal forgotten or never understood**: an interface problem, not a layout one.

**Check first:** ask a lost tester "what are you trying to do?" If they can't answer, fix the goal, not the map.

**Better prompt**
```text
Aim: players feel they found the way themselves.
Change, from subtle to obvious, and stop when it works:
1. Start facing the way forward with a clear view of it.
2. Landmark: one tall, distinctive shape visible from most of the level.
3. Light and contrast on the correct exit. Lower the contrast on everything decorative.
4. Leading lines: pipes, fences, paths, broken walls that point where they should.
5. One consistent colour or material for things that can be [climbed, opened]. Never use it on decoration.
6. Breadcrumbs: pickups, footprints or lamps along the route.
7. Movement and sound at the destination.
8. A marker or hint after [90 s] without progress, with an option to turn it off.
Keep: side paths. Mark them as optional by making them darker or narrower.
Done when: 4 of 5 new players reach the exit without help and without mentioning the guidance.
```

## "Make it scary" / "Make it scarier"
*Also: "it isn't scary enough", "make it creepy"*

**Could mean**
- **Dread**: fear of what might come. Lasts longest.
- **Shock**: jump scares. Wears off fast.
- **Vulnerability**: few resources, weak character.
- **Unease**: something is quietly wrong.

**Check first:** how often do players see the threat? Overexposure is the most common reason fear fades. Then check release: tension that never lets go goes numb.

**Better prompt**
```text
Aim: the player dreads opening the next door because of what they imagine, not what they've seen. Core fear: [being followed by something patient].
Change:
- Ration the threat: heard before seen, seen in part before whole. First full view after [15 min].
- Sound leads: near-silence, then small close noises with direction and no visible cause. Remove a constant sound (the fridge hum) just before something happens.
- Sight: a narrow light, edges that hide things, detail still readable. Darkness conceals but doesn't blind.
- Cycle: build [2-4 min], release [20-40 s], and sometimes release with nothing there. Real safe rooms, used honestly.
- Break a rule once: after teaching that [doors stop it], let one door fail.
- Scarcity: always slightly less [light, ammo, stamina] than feels comfortable, never truly none.
- Jump scares: [none if they are the complaint, otherwise 2 at most in the whole game, each earned by build-up].
Comfort: content warning, and options for brightness, flashing and sudden loud sounds.
Keep: responsive controls. Fear should come from the situation, not from fighting the character.
Done when: testers slow down, hesitate at doors, and invent explanations for noises that mean nothing.
```

## "Make it more atmospheric"
*Also: "it needs more mood", "more ambience"*

**Could mean** any missing layer: light, air, sound, weather, evidence of life.

**Check first:** name the mood in terms of a real place and time. "Atmospheric" on its own has no direction.

**Better prompt**
```text
Aim: the mood of [a seaside town out of season, 4 pm in February].
Build from one sentence, and make every layer agree with it:
- Light: [low, white, sideways; lamps already on].
- Air: [thin sea mist, visible breath, slow gulls]. Fog matches the sky colour and thickens low down.
- Sound: [halyards tapping masts, distant arcade music, long gaps]. Interiors muffle the outside.
- Surfaces: [salt-stained paint, wet concrete that reflects the lamps].
- Movement: one slow, constant motion and one rare one ([a door that swings every minute or so]).
- Absence: something that should be here and isn't ([no people, but warm cups]).
Leave out any element from a different mood, even a good one.
Keep: readability of paths and interactive objects.
Done when: testers describe the place in words close to the original sentence.
```

## "The open world is boring" / "Make exploring fun"
*Also: "nobody explores", "make exploration rewarding"*

**Could mean**
- **Icons do the exploring**: the map lists everything.
- **Rewards don't matter.**
- **Travel is dull.**
- **Discoveries repeat**: the tenth identical camp.

**Check first:** turn map icons off and play for 15 minutes. Is there still a reason to go anywhere?

**Better prompt**
```text
Aim: curiosity leads. "What's that?" pulls the player off the road, and the answer is worth it.
Change:
- Sight: from any hill, 3 intriguing shapes at different distances, partly hidden.
- Map: records what the player has found instead of announcing what they haven't.
- Rewards by kind, not amount: [a new ability, a shortcut, a story, a view, a strange character]. No more than a third are currency.
- Handmade over repeated: [12] unique places beat 60 copies. Give each a small story and one interaction found nowhere else.
- Travel is play: [gliding, climbing, shortcuts to unlock, weather that changes the route].
- Connections: something found here explains something seen there.
Keep: main quest pacing, optional markers for players who want them.
Done when: with icons off, testers leave the main path at least once every [5 min] and can recall 3 discoveries.
```

## "The random levels all feel the same"
*Also: "the procedural generation is boring"*

**Could mean**
- **Random without structure**: noise, no rhythm.
- **Variation players can't see**: different layouts, same decisions.
- **Too few or too similar building blocks.**

**Check first:** generate 20 at once and view them side by side. What is always the same?

**Better prompt**
```text
Aim: each run has a personality you could name afterwards ("the flooded one with two shops").
Change:
- Plan first, then fill: generate a graph of beats (start, challenge, choice, treasure, rest, boss) and place rooms to suit.
- Handmade rooms: [30-50] with swappable parts, each tagged by purpose, difficulty and connections.
- One strong modifier per run or floor ([darkness, flood, rival hunter]) that changes decisions, not only looks.
- Avoid repeats: track what was seen in the last [3] runs and lower its odds.
- Guarantees: always solvable, critical items reachable, difficulty within a set band.
- Reproducible: one seed per run, shown to the player.
Tool: a debug view that makes 100 levels and reports length, branches, room use and failures.
Keep: existing rooms players like, and current run length.
Done when: 100 of 100 are completable, and testers can tell 3 runs apart from memory.
```

## "Make better puzzles"
*Also: "the puzzles are boring / confusing"*

**Could mean**
- **Busywork**: the solution is obvious but slow.
- **Guesswork**: the rules aren't clear.
- **No insight**: nothing to realise.

**Check first:** do players fail because they don't understand the rules, or because they haven't seen the idea? Only the second is the puzzle.

**Better prompt**
```text
Aim: that quiet "oh!" when something seen all along suddenly means something else.
For each puzzle write one sentence first: "The player realises that ___."
Change:
- One insight each. Remove any element that isn't needed for it, except one honest false trail.
- Teach every rule earlier, in a place where it can't be missed.
- Make the wrong assumption natural, and let failure show why it's wrong.
- State is visible: what's connected, what's powered, what changed.
- Execution is quick after the idea arrives: under [15 s]. Undo and reset are instant.
- Order: introduce, apply, reverse, combine.
- Hints in 3 steps: point at the area, point at the rule, show the first move.
Keep: core mechanic. New puzzles come from new implications, not new gadgets.
Done when: testers finish smiling rather than relieved, and nobody solves one without knowing why it worked.
```

## "Make the environment look more natural"
*Also: "better nature", "the terrain looks fake"*

**Could mean**
- **Even scattering**: plants placed like wallpaper.
- **Terrain without causes**: random bumps, no water logic.
- **Hard edges** where materials meet.

**Check first:** ask of each feature "why is it here?" Nature always has a reason: water, light, soil, slope.

**Better prompt**
```text
Aim: a landscape shaped by water, wind and time, not by a brush.
Change:
- Terrain: erosion pass, valleys that drain somewhere, steep rock and gentle deposits below it.
- Rules for growth: moss on the shaded side, reeds near water, thin grass on ridges, saplings around parent trees.
- Distribution: clumps with clearings, mixed ages and sizes (many small, few large), scale variation +/-25%, tint variation +/-8%.
- Transitions: blend ground materials by height and noise. Roots, stones and leaf litter hide every joint between object and ground.
- Wind: one direction, gusts that travel visibly across the field.
Budget: instanced foliage, simplified at distance, density falls after [40 m].
Keep: paths and playable areas clear and readable.
Done when: an aerial view shows no grid or even spacing, and you can guess where the water is without seeing it.
```

## "Tell the story through the environment"
*Also: "add environmental storytelling", "add lore"*

**Could mean**
- **Scenes to read**: arrangements that imply events.
- **Text**: notes and logs. Often overused.
- **World logic**: architecture and objects that fit a culture.

**Check first:** what should the player conclude, without being told?

**Better prompt**
```text
Aim: players work out what happened here and feel clever for it. Truth: [the crew sealed the door from the inside, and one of them changed their mind].
Change:
- Cause and effect: show results, never the event. [Barricade, scratches on the wrong side, a chair facing the door.]
- Three clues that agree, at three levels of attention: seen in passing, seen when stopping, found when searching.
- People over events: one personal object with obvious use and care.
- Order: place clues so the first impression is slightly wrong and later corrected.
- Text: at most [1] note, under 40 words, and never explaining what the room already shows.
Keep: the critical path. Nothing needed for progress depends on this.
Done when: 3 of 5 testers tell roughly the right story unprompted, and their versions differ in interesting ways.
```
