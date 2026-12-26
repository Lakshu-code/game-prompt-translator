# Animation and effects: motion, particles, explosions, magic

Templates to adapt. Times assume 60 fps: 1 frame is about 17 ms.

**In this file:** smoother animation · stiff or robotic · bigger explosions · cooler magic · more particles · better death

## "Make the animations smoother"
*Also: "the animation is choppy", "it snaps between animations"*

**Could mean**
- **Transitions pop**: missing or badly timed blends.
- **Playback stutters**: frame rate, or animation updated on the physics step without interpolation.
- **Feet slide**: playback speed doesn't match movement speed.
- **Too few frames** (2D): though more frames can also make it feel slower.

**Check first:** record at 60 fps and step through. Does it break inside a clip or between clips?

**Better prompt**
```text
Aim: movement that flows from one action to the next like a practised athlete, without costing any responsiveness.
Change:
- Blends: 0.10-0.15 s for locomotion, 0.05 s into attacks and jumps, 0.20 s back to idle. Player input can always interrupt a blend.
- Locomotion: one blend space driven by actual velocity, with stride length matched so feet stay planted.
- Add the missing in-betweens: run-to-stop, turn-around (over 135 degrees), landing (light and heavy).
- Interpolate visuals between physics steps.
- Layer the upper body so [reloading, waving] doesn't freeze the legs.
Keep: gameplay timings. Movement starts on the frame of input, and the animation catches up.
Done when: stepping frame by frame shows no single-frame jumps, feet don't slide at any speed, and input delay hasn't grown.
```

## "The animations look stiff" / "Robotic"
*Also: "the movement looks unnatural"*

**Could mean**
- **Linear motion**: constant speed with no easing.
- **Everything moves at once**: no overlap or follow-through.
- **No anticipation or settle**: actions start and stop dead.
- **Dead idle**: nobody is breathing.

**Check first:** the curves. Straight lines between keys are the usual cause.

**Better prompt**
```text
Aim: a body with weight and intention: it gathers, commits, overshoots and settles.
Change:
- Timing: replace linear curves with ease-out for player actions (fast start, soft end), ease-in for falls and heavy starts.
- Anticipation: 2-4 frames for the player, 20-40 frames for enemies, where the windup is also the warning.
- Overlap: hips lead, then chest, arm, hand, prop. Offset each by 1-3 frames. Hair, cloth and straps arrive last.
- Overshoot by 5-10% and settle over 6-10 frames.
- Exaggerate key poses about 20% beyond realistic, so they read at gameplay distance.
- Idle: breathing on a 3-4 s cycle, a weight shift every 6-10 s, 2-3 rare fidgets.
Keep: hit timings and move distances.
Done when: any key pose reads as a silhouette, and no two body parts start or stop on the same frame.
```

## "Make the explosions better" / "Bigger explosions"
*Also: "the explosions look weak"*

**Could mean**
- **No build-up and after-effect**: one sprite, then nothing.
- **No effect on the world**: nothing moves, burns or gets marked.
- **Sound and camera don't take part.**

**Check first:** size is rarely the problem. Count the stages: is there a flash, a burst, debris, smoke and a leftover?

**Better prompt**
```text
Aim: a blast you feel in your chest: a crack of light, a violent push, then a slow, dirty aftermath.
Timeline:
- 0-50 ms: small, near-white core and a light pulse on nearby surfaces. [60-80 ms] of hit stop if the player caused it.
- 50-200 ms: fireball expands fast and slows sharply (strong ease-out), orange to deep red. Shockwave ring or dust ripple along the ground.
- 100-800 ms: 10-20 debris chunks with gravity and bounce, sparks with trails, embers.
- 0.5-3 s: dark smoke that rolls, rises and thins. Scorch mark stays.
World: push loose objects outward, scaled by distance; shake foliage; stagger enemies at the edge.
Camera: trauma-based shake that falls off with distance, settling within 0.4 s.
Sound: sharp crack, low thump, debris patter, then a brief duck of everything else.
Safety: no more than 3 bright flashes a second, even with chained explosions. Shake and flash can be turned off.
Budget: pooled particles, at most [200] per blast, [3] at full quality at once.
Keep: damage, blast radius, and the player's view of nearby threats.
Done when: with the sound off you can judge its distance and power, and five at once still hold [60 fps].
```

## "Make the magic look cool" / "Cooler abilities"
*Also: "better spell effects"*

**Could mean**
- **No identity**: fire, ice and heal differ only by colour.
- **No readability**: beautiful, but nobody can see the hit area.
- **No stages**: the cast has no gather, release and impact.

**Check first:** can an opponent tell which ability is coming before it lands?

**Better prompt**
```text
Aim: each ability is recognisable by its shape and movement alone, before colour. [Frost creeps and cracks. Lightning is instant and jagged. Healing rises and blooms.]
For each ability define:
- Gather (0.2-0.5 s): energy drawn in towards the hands, rising pitch, light on the caster's face.
- Release (1-3 frames): brightest moment, recoil through the body.
- Travel: one motion rule ([spirals, crawls along the ground, arcs]). Trail shows where it came from.
- Impact: shape matches the real hit area to within 5%.
- Residue (1-3 s): [frost on the floor, charred edges, drifting petals].
Hierarchy: basic abilities small and quick; the ultimate gets the largest shape, a pause and its own sound.
Clarity: danger areas have a clear edge for the whole time they can hurt. Allied effects at about 40% intensity.
Keep: damage, range, cooldown.
Done when: in black and white, testers can name each element, and can say afterwards exactly why they were hit.
```

## "Add particles" / "Add more effects"
*Also: "make it more dynamic"*

**Could mean**
- **Actions lack reaction**: footsteps, landings, impacts.
- **The air is empty**: no dust, leaves or haze.
- **Important events don't stand out.**

**Check first:** what each particle would tell the player. If the answer is nothing, keep it faint or skip it.

**Better prompt**
```text
Aim: a world that answers every touch, with a quiet life of its own underneath.
Three tiers, kept visually distinct:
1. Information (bright, sharp): pickups, damage, ready abilities. Always visible.
2. Reaction (medium): dust on landing scaled to fall speed, sparks on metal, splinters on wood, ripples in water. Chosen by surface type.
3. Ambience (faint, slow): [pollen in light shafts, ash, drifting leaves] moving with one shared wind direction.
Craft: random size, speed and rotation within +/-30%; ease out and shrink instead of vanishing; inherit some of the source's velocity.
Budget: pooled, [500] on screen at once, ambience is cut first.
Keep: tier 1 readable over everything else.
Done when: turning effects off makes the world feel dead, and turning them on never hides an enemy.
```

## "Make deaths more satisfying"
*Also: "enemies just disappear", "better death animation"*

**Could mean**
- **Enemy deaths**: no reward for the kill.
- **Player deaths**: feel cheap, slow or confusing.

**Check first:** whose death? They need opposite treatment.

**Better prompt**
```text
Aim (enemies): a clear full stop at the end of the fight. Aim (player): "my mistake, again", in under two seconds.
Enemies:
- Killing blow: [80-120 ms] hit stop, longer than a normal hit, with its own sound.
- The body reacts to the direction and force of the final hit, then collapses, shatters or dissolves in a way that suits [enemy type].
- Reward bursts out and is drawn to the player after 0.4 s.
- Remains fade after [5 s], never popping out in view.
Player:
- Freeze for a moment, show what did it (highlight the attacker or hazard).
- Back in control within [1.5 s], close to where they failed, with no menu in between.
Keep: score and drop rules.
Done when: testers can always say what killed them, and nobody mentions the wait.
```
