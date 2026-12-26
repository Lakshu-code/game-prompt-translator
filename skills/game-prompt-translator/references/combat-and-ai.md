# Combat and AI: fighting, weapons, enemies, bosses, stealth, NPCs

Templates to adapt. Times assume 60 fps: 1 frame is about 17 ms.

**In this file:** better combat · hits need impact · better guns · smarter enemies · more enemy variety · unfair enemies · better boss · more epic · more intense · better stealth · believable NPCs

## "Make the combat better" / "Make combat fun"
*Also: "combat is boring", "it's just button mashing"*

**Could mean**
- **One best move**: no reason to use anything else.
- **No conversation**: enemies don't ask questions the player has to answer.
- **No impact**: see "Make the hits feel powerful".
- **No positioning**: the space doesn't matter.

**Check first:** watch or log one fight. What share of actions is the most-used move? Over about 70% points to the first cause.

**Better prompt**
```text
Aim: combat as a quick, readable conversation. The enemy asks a question, the player has a moment to choose an answer, and the choice shows.
Change:
- Verbs: every player move has a job no other move does as well ([light = interrupt, heavy = break guard, dodge = reposition, parry = big reward, big risk]).
- Questions: each enemy type makes one habit fail ([shield stops frontal light attacks, archer punishes standing still]).
- Rhythm: enemy windup [0.4-0.8 s], strike, then an opening of [0.6-1.2 s].
- Group rules: at most [2] enemies attack at once (attack tokens); others circle, taunt and reposition.
- Space: each arena offers [cover, a drop, a hazard] that both sides can use.
- Resource: one meter that rewards aggression ([hits restore stamina]) so defence isn't the best plan.
Keep: controls and existing animations where possible.
Done when: no single move is above half of all actions across 5 test fights, and testers can say why they lost.
```

## "Make the hits feel powerful" / "Hits have no impact"
*Also: "make it punchier", "attacks feel weak"*

**Could mean**
- **Nothing pauses**: no hit stop, so contact is invisible.
- **Target doesn't react.**
- **Sound is thin or late.**
- **Contact is mistimed**: damage lands before or after the visual contact.

**Check first:** step through one hit frame by frame. Do damage, flash, sound and reaction start on the same frame?

**Better prompt**
```text
Aim: every hit lands with a crack you feel in your hands: the blade bites, the world holds its breath, and the target gives way.
On the contact frame, all together:
- Hit stop: light 2-4 frames, heavy 5-8, finishing blow 8-12. Freeze attacker and target, not the interface or sound.
- Target: white or bright flash for 2 frames, directional flinch, knockback with fast start and hard friction. Vibrate the target slightly during the freeze.
- Spark at the exact contact point, oriented along the swing.
- Camera: small kick along the hit direction, settling in 0.15-0.25 s. Heavy hits only.
- Sound in three layers: sharp transient (first 10 ms), body by material (flesh, metal, wood), low tail for heavy hits. 4+ variants, pitch within +/-5%.
- Rumble: short and strong, scaled to the hit.
Keep: damage, combo timing (extend cancel windows by the freeze length).
Options: sliders for shake, flash and hit stop.
Done when: light, heavy and critical hits can be told apart with the sound off, and again with the picture off.
```

## "Make the guns feel better" / "Better gunplay"
*Also: "guns feel like toys", "shooting is boring"*

**Could mean**
- **Firing feedback**: recoil, sound, flash, casing.
- **Hit confirmation**: the player can't tell if they hit.
- **Aiming**: raw input, sensitivity, assist.
- **Sameness**: all weapons are the same with different numbers.

**Check first:** shoot a wall, then an enemy. Which one feels wrong?

**Better prompt**
```text
Aim: each gun is a small, violent machine with its own temper. [The revolver barks, bucks and makes you wait for the next one.]
Firing (starts on the input frame):
- Recoil: view kicks up in 1-2 frames and recovers over [0.15-0.25 s]. Learnable pattern first, small random part second.
- Weapon model moves separately from the camera: back 3-5 cm, slight roll, overshoot, settle.
- Flash for 1-2 frames with a light pulse on nearby walls; casing; wisp of smoke after sustained fire.
- Sound layers: mechanical click, close crack, low body, room-dependent tail.
Hitting:
- Marker and tick on hit, distinct ones for headshot and kill. Reaction depends on body part.
- Surface effects by material, with debris kicked back towards the shooter.
Identity: each weapon has a best range, a rhythm and a weakness. Write them in one line each before tuning.
Pad: gentle slowdown near targets, adjustable.
Keep: time to kill at [0.3-0.6 s].
Done when: players name the weapon from sound alone and have a favourite for a reason other than damage.
```

## "Make the enemies smarter"
*Also: "the AI is dumb", "better enemy AI"*

**Could mean**
- **They look stupid**: stuck on walls, run into fire, ignore a dead friend.
- **They're predictable.**
- **They're clever, but nobody can tell**: intentions aren't shown.
- **They die too fast** to show any behaviour.

**Check first:** watch 10 encounters and write down each stupid moment. Fix those before adding cleverness, because one stupid moment outweighs ten clever ones.

**Better prompt**
```text
Aim: enemies that seem to think, talk to each other and want to live. The player should feel hunted by people, not chased by magnets.
1. Remove stupidity: path failures, blocked doorways, standing in hazards, no reaction to nearby deaths or shots.
2. Senses: vision cone [110 degrees, 20 m], hearing radius per sound, and a short "what was that?" delay ([0.4-1.0 s]) before full alert. Lose track after [6 s] and search the last known position.
3. Three behaviours players notice: [flank when an ally holds attention, fall back to cover when hurt, flush a hiding player with a thrown object].
4. Say it out loud: a call and gesture before each ("Going left!", "He's reloading!"). A plan the player can hear reads as intelligence.
5. Roles by token: one pressures, one flanks, the rest hold. Never everyone at once.
6. Enough lifetime to show it: standard enemies survive [4-6 s] of contact.
Structure: [state machine for up to about 6 states, behaviour tree beyond that].
Leave out: better aim or more health as a stand-in for intelligence.
Keep: current difficulty. If smarter behaviour makes fights harder, lower damage to compensate.
Done when: testers describe enemies using intentions ("they were trying to flush me out") and no enemy gets stuck in 20 runs.
```

## "Add more enemy variety"
*Also: "enemies all feel the same", "add more enemies"*

**Could mean**
- **New behaviours** (what usually helps).
- **New combinations** of the enemies you have.
- **New looks** only.

**Check first:** write one line per enemy: "forces the player to ___". Two with the same line are one enemy.

**Better prompt**
```text
Aim: a small cast where each member changes what the player does, and any two together make a new problem.
Fill the gaps in this grid, and don't duplicate: [rusher, ranged, blocker, area denial, support, ambusher].
For each new enemy:
- Demand: the player habit it breaks.
- Tell: silhouette, colour and sound recognisable at [20 m] and in a crowd.
- Weakness: one clear, satisfying answer using an existing player move.
- Partner: which current enemy it is nastiest with, and why.
Introduce: alone and safe, then alone and real, then combined.
Build: data-driven, sharing movement and perception with existing enemies.
Limit: [3] new enemies. Prefer one strong idea to three stat changes.
Keep: existing enemies and the habits players have learned from them.
Done when: each pair of enemies makes testers choose a different first target or position.
```

## "The enemies are unfair" / "It feels cheap"
*Also: "I died and didn't know why"*

**Could mean**
- **No warning**: windup too short or invisible.
- **Off-screen attacks.**
- **Hitboxes larger than the visuals.**
- **Stun chains**: one mistake becomes death.
- **Input read or perfect tracking.**

**Check first:** for the last 10 deaths, could the player have known, and could they have acted?

**Better prompt**
```text
Aim: hard but honest. After each death the player says "I should have", not "how was I supposed to".
Change:
- Warning: at least [0.5 s] of clear windup for dangerous attacks, longer for the biggest. Pose, sound and glow together, never glow alone.
- Aim commits: attacks stop tracking [0.2 s] before they land.
- Off screen: no attack starts out of view without a directional sound and edge indicator.
- Hitboxes: enemy attacks slightly smaller than they look, player attacks slightly larger.
- Chains: brief invulnerability after a hit ([0.6-1.0 s]), and no more than [2] hits without a chance to act.
- Limits: attack tokens so blows don't overlap into something unavoidable.
- Death shows its cause.
Keep: enemy damage and health. This is about fairness, not ease.
Done when: every one of 10 recorded deaths has a visible cause and a move that would have prevented it.
```

## "Make a better boss fight"
*Also: "the boss is boring", "add a boss"*

**Could mean**
- **Sponge**: a normal enemy with a lot of health.
- **No arc**: minute 3 plays like minute 1.
- **Doesn't test what the game taught.**
- **No entrance or ending.**

**Check first:** which skills has the player learned by this point? The boss is their exam.

**Better prompt**
```text
Aim: [boss] is a character you argue with by fighting. Theme: [a lighthouse keeper who won't let anyone leave].
Structure ([3-5 min] for a prepared player):
- Entrance: under [10 s], shows size and signature move safely. Skipped on retries.
- Phase 1, learn: 3 attacks, clear tells, generous openings. Each is answered by a skill already taught.
- Phase 2, combine (at 65%): the same attacks chained, plus one that changes the arena ([the floor floods]).
- Phase 3, desperate (at 30%): faster and riskier for both sides. New music layer. Bigger openings.
- Ending: a final blow with ceremony, and a quiet moment after.
Rules:
- Every attack has a distinct silhouette and sound at the start. Recovery length matches the size of the attack.
- Punish waiting: something slowly worsens if the player only defends.
- No long invulnerable stretches with nothing to do.
- Retry is under [5 s] from death.
Keep: player abilities unchanged. No one-off gimmick controls.
Done when: testers win in [5-10] tries, get further on most of them, and can describe each phase.
```

## "Make it more epic"
*Also: "make it feel bigger", "more intense and grand"*

**Could mean**
- **Scale**: things aren't large relative to the player.
- **Stakes**: nothing important is at risk.
- **Contrast**: everything is loud, so nothing is.

**Check first:** what comes just before? Epic is a difference, not a level.

**Better prompt**
```text
Aim: the player feels small, then rises to meet it.
Change:
- Quiet first: [20-40 s] of calm, narrow space and thin sound before the moment.
- Scale cues: known-size objects next to the huge thing (birds, people, doors). Slow movement: large things take [2-3 s] to turn. Haze across its height. Low camera, wider lens.
- Weight: each step shakes dust loose, and the sound arrives late from far away.
- Stakes: name one specific thing that will be lost ([the bridge with the villagers still on it]).
- Music: begins sparse, and the main theme arrives with the player's decisive action, not before.
- Agency: the player causes the climax.
Leave out: constant shake, constant choir, slow motion more than once.
Keep: readable threats and full control during the moment.
Done when: testers mention this moment first when asked about the session.
```

## "Make it more intense"
*Also: "it needs more tension", "it's not exciting"*

**Could mean**
- **Pressure**: too much time and safety.
- **Presentation**: danger exists but isn't felt.
- **No valleys**: constant action has numbed the player.

**Check first:** draw the intensity of the last 10 minutes as a line. Flat and high needs rest, not more.

**Better prompt**
```text
Aim: a pulse that climbs. Short breaths of safety, each one shorter than the last.
Change:
- Shape: waves of [60-90 s] pressure and [15-25 s] relief, each peak higher than the one before.
- Squeeze one thing at a time: space (closing fire), time (a visible countdown) or resources (last magazine).
- Near misses: when the player is almost dead, small hidden help ([the last 10% of health absorbs more]) so escapes are narrow, not lucky.
- Senses: heartbeat and muffled highs at low health, music layers added with enemy count, tighter framing.
- Decisions under pressure: two reasonable options, both costly.
Keep: controls fully responsive, threats readable.
Done when: testers lean in at the peaks, let out a breath in the valleys, and don't describe it as exhausting.
```

## "Make the stealth better"
*Also: "stealth is frustrating", "guards see me through walls"*

**Could mean**
- **Unclear detection**: the player can't tell what is safe.
- **All or nothing**: one slip means restart.
- **Waiting game**: nothing to do but watch patrols.

**Check first:** can a player predict, before moving, whether they'll be seen?

**Better prompt**
```text
Aim: the thrill of holding your breath behind a curtain. Always in danger, always with one more idea.
Change:
- Detection fills a meter: faster when close, lit, moving or in the centre of view. Peripheral vision is slow. Show direction and amount.
- Stages: unaware, curious (stops, looks, says so), searching (goes to the last known spot), alert. Each has its own posture, voice and colour or icon.
- Information: visible light levels, sound radius on noisy surfaces, a way to look around corners.
- Tools to act, not wait: [throw a bottle, put out a lamp, whistle].
- Recovery: from alert, breaking line of sight for [8 s] and moving [15 m] gives a real chance to escape.
- Patrols: regular enough to learn, with one variation per route.
Keep: the same senses and rules for every guard, so learning one teaches them all.
Done when: testers predict detection correctly 9 times in 10, and recover from being seen about half the time.
```

## "Make the NPCs more realistic"
*Also: "NPCs feel like robots", "make the characters feel alive"*

**Could mean**
- **Behaviour**: they stand still and wait for the player.
- **Reaction**: they don't notice what happens.
- **Conversation**: repeated or stiff lines. See `audio-and-story.md`.
- **Looks and animation.**

**Check first:** stand near one for 60 seconds and do something odd. The gap is usually behaviour, not graphics.

**Better prompt**
```text
Aim: people with somewhere to be. The player interrupts lives already in progress.
Change:
- Routine: each named NPC has a daily schedule with 3-5 places and one private habit ([feeds the gulls at dusk]).
- Attention: eyes first, then head, then shoulders, within [2 m]. They look away again.
- Reactions to 6 things: being bumped, a drawn weapon, rain, a nearby noise, being stared at, seeing the player again.
- Memory: [2-3] facts each about the player, mentioned later at a natural moment.
- Each other: short exchanges between NPCs that don't involve the player.
- Never repeat the same line within [10 min]; fall back to a nod or a sound.
Cost: full behaviour near the player, simple position updates when far away.
Keep: quest givers easy to find at any hour (note, sign or assistant).
Done when: following one NPC for a full day is interesting, and testers use their names.
```
