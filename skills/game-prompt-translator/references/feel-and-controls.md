# Feel and controls: movement, juice, weight, speed, camera, vehicles

Templates to adapt. Times assume 60 fps: 1 frame is about 17 ms. Change one factor at a time and play between changes, because feel is the sum of many small things and you need to know which one helped.

**In this file:** controls feel better · floaty · unresponsive or laggy · smoother movement · faster · heavier · add juice · more satisfying · better camera · driving feels wrong · more immersive

## "Make the controls feel better"
*Also: "the controls are clunky", "it doesn't feel good to play"*

**Could mean**
- **Dropped inputs**: presses during another action are ignored.
- **Long lock-outs**: animations can't be cancelled.
- **Poor acceleration curve**: too slippery or too abrupt.
- **Awkward mapping**: common actions on hard-to-reach buttons.

**Check first:** which action, on which device? Try the same action on gamepad, keyboard and touch. If just one of them feels wrong, look at its button mapping and dead zones before you touch the movement values.

**Better prompt**
```text
Aim: the character does what the player meant, a fraction before they finish thinking it.
Change:
- Buffer: remember [jump, attack, dodge] presses for 0.10-0.15 s and fire them at the first legal frame.
- Cancel windows: movement and dodge can interrupt the recovery of any attack after [40%] of it. List the cancel rules in one table.
- Acceleration: full speed in [0.08-0.12 s], stop in [0.06-0.10 s], turning around faster than starting.
- Stick: radial dead zone [0.15], response curve slightly above linear for fine aim.
- Instant acknowledgement: every press shows something on the next frame (pose snap, sound, dust), even if the action has a windup.
Keep: attack damage timings, top speed.
Done when: in a 60-second recording, every press leads to an action or a clear "can't do that" cue.
```

## "It feels floaty"
*Also: "the jump feels off", "there's no gravity"*

**Could mean**
- **Same gravity up and down**: the most common cause.
- **Too long at the peak.**
- **Too much air control** or slow landing recovery.
- **Not jumping at all**: missing contact cues, or low frame rate that feels like float.

**Check first:** frame rate, then time to peak and total air time. More than about 0.8 s in the air for an ordinary jump tends to feel floaty.

**Better prompt**
```text
Aim: a crisp, committed leap: off the ground at once, a short breath at the top, then a decisive drop.
Change:
- Derive the arc from design values: height [same as now, so platforms stay reachable], time to peak [0.38 s]. gravity = 2h / t^2, jump velocity = 2h / t.
- Falling gravity [1.8x]. Cap fall speed at [1.5x jump velocity].
- Half gravity within a small speed band at the peak, only while jump is held.
- Early release cuts upward speed to [40%], so taps make short hops.
- Coyote time 0.10 s, jump buffer 0.12 s, corner correction of a few pixels.
- Landing: 2-3 frame squash, dust, soft thud scaled to fall speed. No movement lock.
Keep: run speed and jump height. Less air time means less reach. Without peak hang, reach = run speed x time to peak x (1 + 1 / sqrt(fall gravity scale)); hang adds roughly 10-15%. For an exact figure, step through the script's own loop. Report reach before and after, compare it with the widest gap ([4 tiles]), and add hang or air speed if it gets tight.
Done when: tap and hold are clearly different heights, no fair-looking jump is refused, and every gap and platform in the existing levels can still be reached.
```

## "It feels unresponsive" / "The controls are laggy"
*Also: "there's input lag", "it feels delayed"*

**Could mean**
- **Low or uneven frame rate.**
- **Real input delay**: input read in the wrong step, extra buffered frames, V-sync queue.
- **Windup before anything visible.**
- **Slow acceleration** that reads as delay.
- **Network delay** in online play.

**Check first:** measure it. Film the screen and the button at high speed, or log the frame of input and the frame of first visible change. Don't tune anything until you know which one it is.

**Better prompt**
```text
Aim: the gap between press and response is too short to notice.
First measure and report: frame time (average and worst 1%), frames from press to first visible change for [jump, attack, move].
Then fix in this order:
1. Read input every rendered frame, store it, and consume it in the physics step. Never read "just pressed" only inside a fixed step.
2. Reduce queued frames, and offer V-sync off or low-latency mode.
3. Show a reaction on the very next frame: a pose snap, a sound, a flash on the button.
4. Shorten player windups to [3-5 frames] and move the weight into the recovery.
5. Online: predict the local player's actions at once and reconcile with the server.
Keep: enemy timings and fairness.
Done when: first visible change is within [3 frames] of the press, before and after figures are reported, and the worst 1% of frames stay under [20 ms].
```

## "Make the movement smoother"
*Also: "movement is jerky", "it stutters"*

**Could mean**
- **Stutter**: physics and rendering run at different rates with no interpolation.
- **Camera jitter**: the camera updates before the character, or in a different step.
- **No easing**: speed jumps between 0 and full.
- **Snagging** on tile seams and small steps.

**Check first:** does the character jitter against the world, or does the world jitter around the character? The second is the camera.

**Better prompt**
```text
Aim: movement that glides over the ground, with no hitch in body, camera or world.
Change:
- Fixed-step physics with rendered positions interpolated between steps.
- Camera follows after movement each frame, using frame-rate independent damping.
- Ease in over [0.10 s] and out over [0.08 s]. Keep turns quick.
- Slopes and steps up to [0.3 m] are climbed without losing speed; snap to the ground when going downhill.
- Merge tile colliders or use a rounded base to stop seam snags.
Keep: top speed, stopping distance within 10%.
Done when: running the whole level at 30, 60 and 144 fps looks and measures the same, with no visible jitter.
```

## "Make it faster" / "Give it a sense of speed"
*Also: "it feels slow", "make it more fast-paced"*

**Could mean**
- **Perceived speed**: the numbers are fine, but it doesn't look fast.
- **Real speed**: movement values are too low.
- **Pace**: too much waiting between decisions. See `systems-and-balance.md`.

**Check first:** raising top speed breaks jumps, levels and enemy timings. Try perception first.

**Better prompt**
```text
Aim: the rush of leaning out of a train window, at almost the same real speed.
Change:
- Field of view widens by [8-12 degrees] as speed rises, eased over 0.3 s, and tightens on braking.
- Camera drops lower, pulls back slightly and leads in the direction of travel.
- Near objects: posts, grass, wall panels at a regular rhythm. Speed is read from what passes close by.
- Speed lines or edge blur above [80%] of top speed only.
- Sound: wind rises in volume and pitch, and music gains a layer.
- Body: lean, faster step rhythm, trailing cloth.
- Contrast: slower moments before fast ones, or the speed stops registering.
Then, if still needed, raise top speed by [10%] and re-check jumps and turns.
Comfort: field of view and blur have sliders.
Keep: jump distances, level layout and enemy timings.
Done when: testers guess a clearly higher speed than before while the real value has changed by less than 10%.
```

## "Make it feel heavier" / "It needs more weight"
*Also: "it feels weightless", "add impact"*

**Could mean**
- **Character weight**: a big body starts and stops like a small one.
- **Weapon weight**: swings have one constant speed.
- **Object weight**: props move as if hollow.

**Check first:** make it heavy in the animation and the world's response before adding input delay. Weight and sluggishness are different things.

**Better prompt**
```text
Aim: [a two-metre suit of iron] that takes effort to start and more to stop, yet always obeys.
Change:
- Response stays instant: on frame 1 the body snaps into a bracing pose, then the slow part begins.
- Swing: windup [12-18 frames] with ease-in, strike [3-4 frames], recovery [20-30 frames] that drags the shoulders round.
- Contact: hit stop [5-8 frames], target driven back, weapon briefly catches.
- Footfalls: low thud, dust, slight camera dip on each step, loose objects rattle nearby.
- Momentum: [0.25 s] to stop, small slide on sharp turns.
- Sound: more low end, slower tail, a creak or strain before the strike.
Keep: total time per attack within [10%], dodge always available.
Done when: with the sound off it still looks heavy, and testers call it "powerful", not "slow".
```

## "Add juice" / "Make it juicy"
*Also: "it feels dry", "add game feel"*

**Could mean**
- **Key actions lack feedback** in one or more channels.
- **Everything has equal feedback**, so nothing feels important.
- **Motion is linear.**

**Check first:** list the 5 most frequent player actions and what each gives back in sight, sound and camera. The gaps are the work. If controls are poor, fix those first, because juice won't hide them.

**Better prompt**
```text
Aim: every action gets an answer, and the size of the answer matches the size of the moment. The feeling to amplify is [scrappy triumph], not noise.
Rank events, then spend by rank:
- Small (step, menu move): one sound with slight pitch variation, 1-2 frame reaction.
- Medium (normal hit, pickup): sound, particles, 2-3 frames of hit stop, target flash, squash and stretch.
- Large (kill, critical, level clear): all of the above, 6-8 frames of hit stop, camera kick, brief music swell.
Craft:
- Ease everything. Nothing important moves in a straight line at constant speed.
- Shake from a decaying "trauma" value, squared, with a cap. Kick along the hit direction.
- Pickups fly to the counter, and the counter bumps on arrival.
- Rapid repeats rise in pitch, then reset.
Restraint: effects never cover enemies or hazards. Shake, flash and hit stop have sliders.
Keep: gameplay rules and numbers.
Done when: a viewer can rank events by importance with the sound off, and the busiest fight is still readable.
```

## "Make it more satisfying"
*Also: "it doesn't feel rewarding"*

**Could mean**
- **Weak payoff**: success isn't marked.
- **No build-up**: reward without tension before it.
- **No visible progress.**

**Check first:** which moment should satisfy? Satisfaction comes from release, so look at what comes just before.

**Better prompt**
```text
Aim: the click of a well-made lock. [Clearing a row / landing the parry / closing the deal] resolves tension with a clean, final snap.
Change:
- Build: raise tension for [1-2 s] before the moment: rising tone, narrowing gap, a held breath.
- Snap: payoff lands within 1 frame of success. Sharp transient, short freeze, brightest frame of the sequence.
- Cascade: consequences arrive in sequence, 40-80 ms apart, each a little higher in pitch.
- Settle: a quiet half-second to enjoy it before the next demand.
- Trace: something in the world stays changed.
- Skill shows: a perfect result looks and sounds distinctly better than an acceptable one.
Keep: reward values.
Done when: players repeat the action when they don't need to.
```

## "Fix the camera" / "Better camera"
*Also: "the camera is annoying", "I can't see where I'm going"*

**Could mean**
- **2D**: no look-ahead, or it moves at every tiny step.
- **3D**: clips through walls, swings wildly, fights the player's stick.
- **Combat**: threats are off screen.
- **Motion sickness.**

**Check first:** record two minutes and note each time the player couldn't see what they needed.

**Better prompt**
```text
Aim: a camera nobody notices, that always seems to know what the player wants to see next.
2D:
- Dead zone about [15% of screen width] so small steps don't move it. Look ahead [2-3 tiles] in the facing direction, eased over 0.4 s.
- Vertical: follow only on landing or past a threshold, with extra view downwards when falling.
- Clamp to level bounds. Blend zones for special framing.
3D:
- Spring arm with sphere-cast collision: move in fast, back out slowly. Fade objects between camera and character.
- Manual input always wins, and auto-recentre waits [1.5 s] after the last input.
- Combat: widen to keep the target and nearest threat in frame. Add off-screen indicators.
Comfort: sliders for sensitivity, field of view, shake and auto-centring. Invert options.
Keep: aim direction during any camera move.
Done when: in the same two-minute route the "couldn't see" count drops to near zero.
```

## "The driving feels wrong" / "Better car physics"
*Also: "the car is slippery", "vehicles feel like boxes"*

**Could mean**
- **Arcade goal, realistic tuning** (or the reverse).
- **Grip**: all or nothing, with no warning before a slide.
- **No body motion**: the car doesn't lean, dip or squat.

**Check first:** arcade, sim-lite or sim? It decides everything else.

**Better prompt**
```text
Aim: [arcade]: a car that is eager, forgiving, and slides because the player asked it to.
Change:
- Grip curve: peaks at [8-10 degrees] of slip, then falls away gently, so slides start slowly and can be caught.
- Steering: less angle at high speed, quick return to centre, mild counter-steer help.
- Weight transfer: the nose dips under braking and the body rolls in corners. Visual roll about 1.5x physical.
- Drift: brake-tap or handbrake breaks rear grip, throttle holds the angle, clean exits give a small boost.
- Low centre of mass, plus downforce that grows with speed, to prevent rollovers.
- Feedback: tyre noise begins before grip is lost, engine pitch follows load, controller rumble per surface.
Keep: lap time targets within [5%].
Done when: a new driver finishes a lap without spinning out, and an expert can still find [2-3 s].
```

## "Make it more immersive"
*Also: "I want players to feel like they're there"*

**Could mean**
- **Interruptions**: menus, markers and loading break attention.
- **World doesn't respond** to reasonable actions.
- **Senses are thin**: little ambience, no body presence.
- **Rules are inconsistent**: one crate breaks, another doesn't.

**Check first:** find where attention breaks. Removing breaks helps more than adding detail.

**Better prompt**
```text
Aim: the player forgets the controller. Attention stays on [the ship, the storm, the failing engine], never on the interface.
Remove breaks:
- Move information into the world: [gauge on the wrist, damage shown on the suit, map as a real object].
- Hide HUD elements when unchanged for [4 s]. Bring them back instantly when needed.
- Mask loading with [lifts, narrow passages].
Add presence:
- Body: visible hands, breath tied to effort, footsteps by surface, leaning into doors.
- Layered sound: constant bed, mid-distance activity, occasional close detail with direction.
- Consistent rules: list 10 things a player will try ([shoot the lamp, knock on the door]) and make each one respond.
Keep: accessibility options for a full HUD, subtitles and markers.
Done when: testers describe events as "I did", not "the character did".
```
