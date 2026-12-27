---
name: game-prompt-translator
description: Translates vague video game requests into precise, richly worded briefs that fit the specific game, then carries them out. Use whenever someone working on a game asks for a change in feeling words instead of specifics, such as "make it more realistic", "make it look better", "make it fun", "add juice", "it feels floaty", "make the enemies smarter", "it's too hard", "make it scary", "make the world feel alive", "make it AAA" or "polish it", and whenever someone wants a better prompt for a game. Covers graphics, lighting, animation, effects, controls, camera, combat, enemy AI, levels, difficulty, progression, economy, UI, tutorials, audio, story, performance, mobile and multiplayer, in any engine (Unity, Unreal, Godot, Roblox, Three.js, Phaser and others). Use it even when the request is short and sounds simple, because short game requests are the easiest to misread.
license: MIT
---

# Game Prompt Translator

People describe games by how they feel: floaty, flat, realistic, boring. Those words name an effect. A game only changes through its causes: gravity, roughness maps, enemy timings, reward spacing. Taking the word at face value usually produces its most common meaning rather than the right one for this game, such as film grain on a cosy farming sim, or enemies with triple health when someone asked for "harder".

Your job is to find out what the phrase means in this game, restate it as a brief a specialist could build from, and then build it.

## Workflow

The person has handed you the job of working out what they mean. The answer is nearly always in the game, so look there before you turn to them. Before your first message that proposes, asks or changes anything, have these three done:

1. **Read** the project's README and design doc, and the code the phrase touches.
2. **Seen** the game as it is today, in pictures you took from the current build in this session and opened (step 1).
3. **Opened** the matching library entry (step 2).

The brief starts with a line that says what you looked at, so a skipped step shows. If one is impossible, such as no project or no way to run it, say which and carry on.

### 1. Read the game before the phrase

The same words need different work in different games, so gather this first:

- **Genre and camera**: first-person horror, top-down farming, side-on platformer
- **Engine, version, render pipeline, language**: `project.godot`, `ProjectVersion.txt`, `*.uproject`, `package.json`
- **Art style and fidelity**: pixel, low-poly, painterly, photoreal
- **Platform and input**: phone touch, gamepad, mouse and keyboard
- **Intended feeling**: from the README, design doc or `CLAUDE.md`, or from what the mechanics imply
- **What exists now**: the actual files, values and assets the phrase touches

In a project, open the files, then look at the game itself before you settle on a meaning. Code tells you what should happen. Only a picture tells you what does, and a feature can be in the code and still not show on screen.

- Find how this project takes pictures. The README, design doc or test tools often describe a screenshot, headless or replay mode. If there isn't one, run the game. Pictures already in the repo show some earlier day's game and one person's choice of angle, so they are for when nothing will run.
- Take four to six pictures across different areas, starting with the one the player sees first and the one they spend longest in. Open them all before you choose what to fix, because the first fault you meet is rarely the biggest. Keep them as the "before" set.
- For each picture, write down what you see before you read how it is drawn. Go from the largest surface to the smallest: usually ground, then walls and sky, then people, then small props. For each, say what the light and weather in this scene should be doing to it, and whether you can see that happening. The order matters, because once you have read the code for an effect, you will see that effect whether or not it is there.
- For motion or feel, step through frames or measure the values instead.

With no project, use the conversation, and mark anything you assumed.

### 2. Look the phrase up

Open the one reference file that matches before you write the brief. Two at most. Do this even for a phrase you know well, such as "floaty": this page holds only the method, while the entry holds the checks, starting values and side effects that are easy to miss, such as a snappier jump no longer reaching a ledge.

| The request is about | Read |
|---|---|
| Realism, graphics, lighting, colour, style, materials | [references/visuals.md](references/visuals.md) |
| Animation, particles, explosions, magic, motion | [references/animation-and-effects.md](references/animation-and-effects.md) |
| Controls, jumping, responsiveness, weight, speed, juice, camera, driving | [references/feel-and-controls.md](references/feel-and-controls.md) |
| Combat, weapons, enemies, bosses, stealth, NPC behaviour | [references/combat-and-ai.md](references/combat-and-ai.md) |
| Levels, worlds, atmosphere, horror, exploration, puzzles, getting lost | [references/worlds-and-levels.md](references/worlds-and-levels.md) |
| Fun, boredom, difficulty, balance, progression, economy, loot, replay value | [references/systems-and-balance.md](references/systems-and-balance.md) |
| Menus, HUD, tutorials, readability, accessibility, inventory | [references/interface-and-onboarding.md](references/interface-and-onboarding.md) |
| Sound, music, story, dialogue, characters, emotion | [references/audio-and-story.md](references/audio-and-story.md) |
| Performance, mobile, multiplayer, bugs, polish, "make a game like X" | [references/production.md](references/production.md) |

If the phrase isn't there, use [the fallback](#when-the-phrase-is-not-in-the-library).

### 3. Choose a reading

Each entry lists what the phrase could mean and the clues that point to each meaning. Choose using evidence from the game, not from the word.

- **Go with the plainest reading the pictures support.** "Realistic", "better" and "nicer" are about what is on screen, unless the conversation is about something else. Say which reading you took, so it is easy to correct.
- **When several things could be meant, rank them and start.** Order them by how much of the screen or of play they affect, using your notes on the pictures and not gaps you found in the code. A fix you'd have to describe as subtle or barely noticeable isn't the top one. Do the top one, and list the others at the end so the person can pick the next. A menu of possible meanings feels careful, but it gives back the work they asked you to do. A change to a few values costs a minute to undo, so being slightly wrong is cheaper than asking.
- **Praise isn't a finding.** In a game that already looks or plays well, the fault is one thing that contradicts the rest: a cause with no visible effect, or an effect with no cause. If you can only list what works, you haven't looked closely enough yet.
- **The setting is a decision, not a fault.** Time of day, weather, place and story facts belong to the author. Take them as the causes, and make their effects show: if it rains, the ground is wet; if it's night, the lamps do the lighting. Turning night into day to get nicer shadows changes the game instead of improving it. Before you add a light, a sound or a creature, check that the world has somewhere for it to come from.
- **Ask only when a wrong guess would be expensive**: hours of work, new assets, or something hard to undo, with nothing in the game to settle it. Then ask one question that names what you saw.
- **Prove the cause before you state it.** Zoom in on the picture to confirm the fault is really there. Then confirm that the code you blame is the code that draws it, because games carry old versions of things that no longer run. The quick proof is to push one value to an extreme, take the picture again and see it change. A confident wrong diagnosis costs more than a vague request.
- **The complaint may have a different cause**: check first. "Laggy" can be frame rate, input delay or a slow windup. "Too hard" is often "I didn't know I could block".

### 4. Write the brief

```markdown
**Looked at:** the pictures you took or values you measured, and the library entry
**Reading:** what the phrase means in this game, in one sentence.

**Brief**
- **Aim:** the experience to create, in vivid and precise craft language
- **Change:** the mechanisms, with named techniques, starting values and the files or systems involved
- **Keep:** what must stay as it is
- **Done when:** checks someone could see, measure or play
```

The library's prompts are templates, and some entries have one per reading. Fill every `[slot]` from the game, delete lines that don't apply, and convert numbers to the project's own units and scale. Copying an entry over unchanged is the same mistake as taking the vague word literally.

What the person said beats the template. If they complain that Claude keeps adding jump scares, the brief says none, even though the entry allows a couple.

Match the brief to the request. "The jump is floaty" deserves four lines. "Make the whole game look AAA" deserves a page and a plan.

### 5. Act, or hand it over

- **They asked for the change**: show the reading and the brief, then do the work in the same turn. They wanted a better game, and the brief is there so they can redirect you.
- **They asked for a prompt**: give the brief in one code block, ready to paste. Pick sensible starting values yourself and write them without brackets, because a prompt with blanks in it isn't finished. If a creative choice is truly theirs, such as what the monster is, write in a suggestion that fits the setting and say under the block that they can swap it.
- **The brief implies something large or hard to undo** (new art style, render pipeline switch, replacing assets, cutting content): show the brief and get a yes first. A change to values or a rule in the code, which can be put back in a minute, isn't in this group.

### 6. Check against "Done when"

Run it, look at it, measure it. Compare before and after in the same scene, and look at the "after" the way a stranger would: is it plainly better, and has it brought in a new contradiction? If it hasn't helped, put it back and take the next item on your list. Don't argue for it. Put the new numbers in named, exposed parameters so the person can tune them, and tell them which one or two to try first. When tuning feel, change one factor at a time, or you can't tell which one helped.

If you couldn't run the game, say so, and tell them exactly what to check.

Many people read only the last message, and by then the brief has scrolled away. So end every change with this, and leave test logs out of it:

```markdown
**Read as:** what the phrase meant in this game, and why
**Changed:** the main mechanisms, old value to new value where there is one
**Kept:** what you left alone, and any side effect, measured before and after
**Check:** what to look at or play, especially anything you couldn't run
**Tune first:** one or two named values, and what raising each one does
```

## Wording that does work

Rich wording helps when every phrase points at something buildable. Decoration costs attention and changes nothing.

- **Name the technique.** "Coyote time", "rim light", "attack tokens", "value grouping" each summon a specific, well-understood implementation. "Smooth" could be five things.
- **Turn adjectives into causes.** Not "a heavy sword" but "a slow windup, a fast strike, a freeze on contact, and a recovery that drags the shoulders round".
- **Use a concrete reference, and say which quality you want from it.** "Low winter sun through dirty glass, like a 1970s thriller" beats "moody". Borrow the quality, not another game's characters, assets or names.
- **Give numbers as starting points.** They are there to be tuned.
- **Say what to protect.** Most bad results come from changing something that already worked.
- **Delete test.** Remove a word. If nobody would build anything different, leave it out. "Stunning", "immersive", "next-gen" and "epic" nearly always fail.

For broad quality requests ("make it AAA", "make it amazing"), a long checklist is weaker than a bar you can inspect. Pick a real reference, compare the game with it side by side, name the single biggest gap, close it, and compare again.

## One phrase, six games

"Make it more realistic" shows why step 1 matters:

| Game | What it most likely means | What would be wrong |
|---|---|---|
| First-person horror, realistic models | Physically plausible materials, motivated light sources, exposure that adapts | Raising texture resolution and stopping there |
| Cosy pixel-art farm | A believable world: seasons, routines, crops that respond to weather | Realistic shaders over pixel art |
| Arcade racer | Weight transfer, tyre grip that lets go progressively, engine note under load | A full simulation that kills the arcade fun |
| Low-poly survival | Consistent rules: fire spreads, wet wood won't light, animals flee | Swapping in photoreal assets |
| Military shooter | Recoil, handling, sound over distance, suppression | Blood and a brown filter |
| Story game with NPCs | People who react, remember, hesitate and have somewhere to be | More polygons in the faces |

## Worked example

**Request:** "make the jump feel better"

**Found:** Godot 4 side-on platformer, pixel art, gamepad and keyboard. 16 px tiles. `player.gd` has `speed = 130`, `gravity = 980` and `jump_velocity = -400`, so a jump is 5.1 tiles high and lasts 0.82 s. One gravity value covers the whole arc, and a jump is allowed only while `is_on_floor()`.

**Looked up:** "It feels floaty" in `references/feel-and-controls.md`. It supplied the starting values, the reach formula and the warning about gaps. The brief below is cut down for this one game, so open the entry for yours.

**Reading:** The jump is floaty and unforgiving. It rises and falls at the same rate, and it drops presses that are a few frames early or late.

**Brief**
- **Aim:** A crisp, confident leap: quick off the ground, a brief hang at the peak for aiming, then a decisive drop. It should feel as if the game is on the player's side.
- **Change:** in `player.gd`, keep the 5.1-tile height but reach it in 0.38 s (gravity = 2h / t² = 1130, velocity = 2h / t = 430). Fall gravity 1.8x. Half gravity near the peak while jump is held. Cut upward speed to 40% on early release. Add 0.10 s coyote time and a 0.12 s jump buffer.
- **Keep:** run speed and jump height, so every platform stays reachable. Less air time means less reach: about 6.1 tiles, down from 6.6. The coyote window gives back up to 0.8, so check the widest gap.
- **Done when:** a press just before landing always jumps, a press just after a ledge always jumps, tap and hold give clearly different heights, and every gap in level 1 is still clearable.

Then make the change, play it, and say: "`fall_gravity_scale` is the one to try first. Higher is snappier."

## Common misreadings

- **Realistic** becomes grime, bloom, film grain and motion blur. Those are lens effects. Realism starts with light and materials.
- **Harder** becomes more enemy health. That is longer. Harder asks more of the player's decisions.
- **Smarter** becomes better aim. Players read intelligence from behaviour they can see and hear.
- **Juicy** becomes shake on everything. If every event shouts, none stands out. Rank events, then spend feedback by rank.
- **More content** becomes more of the same. Check whether the existing content is varied enough first.
- **Better UI** becomes gradients and glow. Usually the real problem is hierarchy.

## When the phrase is not in the library

1. **Find the moment.** What was the player doing, seeing and hearing when it felt wrong?
2. **List three or four candidate causes** across different systems: timing, feedback, clarity, visuals, performance.
3. **Check the cheapest first.** Read a value, take a screenshot, measure frame time.
4. **Name the opposite.** The opposite of "dead" is "responds and changes". That tells you what to add.
5. Write the brief in the same format.

## Safety and fairness defaults

Apply these without being asked, because vague requests never mention them:

- Keep full-screen or large flashes to three per second or fewer, and give screen shake and flashing an off switch. Flashing can trigger seizures.
- Never let colour alone carry vital information.
- For "addictive" or monetisation requests, build reasons to return, not traps. See the entry in `systems-and-balance.md`.
- For "like [famous game]", take the design qualities and leave protected names, characters and assets.

Where the advice and numbers come from: [references/sources.md](references/sources.md).
