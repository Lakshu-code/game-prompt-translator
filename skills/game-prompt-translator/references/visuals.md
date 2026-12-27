# Visuals: graphics, lighting, colour, style, materials

Templates to adapt, not to paste unchanged. Fill the `[slots]`, convert units, and drop lines that don't fit the game. Numbers are starting points.

**In this file:** more realistic · look better · AAA · looks flat · looks generic · better lighting · more cinematic · more colourful · darker and grittier · cuter or cosier · retro · art doesn't match · better textures · cooler character

## "Make it more realistic"
*Also: "it looks fake", "more lifelike graphics"*

**Could mean**
- **Physically believable rendering** (realistic models, 3D): light and surfaces don't behave like the real thing.
- **Believable world** (stylised or 2D art): the look is fine, but nothing reacts, ages or follows rules.
- **One broken cause and effect** (advanced renderer, already near photoreal): most of it convinces, so the eye goes straight to the thing that contradicts the rest.
- **Realistic motion or handling** (sims, shooters, racers): things have no weight. See `feel-and-controls.md`.

**Check first:** take pictures and look at them, whatever the code claims. Then screenshot in neutral midday light. If it already looks fake there, the materials are wrong. If it only looks fake in the real scene, the lighting is.

**Better prompt** (believable rendering, for realistic 3D)
```text
Aim: [scene] should look photographed, not rendered: light with an obvious source, surfaces that show what they are made of and how they have been used.
Change:
- Materials: physically based. Keep non-metal base colour within roughly sRGB 50-240 with no baked-in shadows; metals bright (170+) with metallic at 1. Break up roughness with smudges, wear and damp so highlights vary across each surface.
- Light: one motivated key ([low sun through the east windows]), soft bounced fill, contact shadows or ambient occlusion where objects meet. Real colour temperatures: sun about 5500 K, tungsten about 2900 K, overcast about 7000 K.
- Camera: filmic tone mapping and gentle auto exposure. Field of view [60-75].
- Imperfection: slight rotation, scale and tint variation on repeated props; worn edges where hands and feet go.
- Scale: check doors (about 2.1 m), steps (about 17 cm) and props against a 1.8 m figure.
Keep: art direction, layout, frame rate at [60 fps].
Leave out: heavy bloom, film grain, chromatic aberration, a brown filter.
Done when: a grey sphere and a chrome sphere sit naturally in the scene, you can name each material with textures hidden, and it holds up at noon and at night.
```

**Better prompt** (believable world, for pixel, low-poly or painterly games)
```text
Aim: [game] keeps its drawn look but behaves like a real place, with weather, habits and consequences a player could learn by watching.
Change:
- Cause and effect: pick 5 things that ignore each other today and connect them. [Rain darkens soil, wet soil speeds growth, hens shelter from rain, wind bends crops and carries smoke, mud slows walking slightly.]
- Time: a day cycle done with the existing palette ([4] tinted versions, not a smooth filter), with shadows that lengthen and lamps that come on.
- Life: each creature has 3 states and a reason to change between them ([peck, wander, roost at dusk]).
- Growth and wear: things pass through visible stages, with +/-15% random timing so neighbours don't change in step.
- Weight: small settle on landing, slower start when carrying something.
- Sound follows the same causes: rain on leaves, then on the roof when indoors.
Keep: pixel size, palette, proportions, and the game's promises to the player ([nothing dies, no timers]).
Leave out: realistic textures, bloom, film grain, smooth gradients.
Done when: a player can predict something ("it's clouding over, the hens will go in") and be right, and a still screenshot is clearly the same art style as before.
```

**Better prompt** (already near photoreal, so find what gives it away)
```text
Aim: nothing in [scene] contradicts anything else. Everything that should have a visible effect on its surroundings has one.
First, without changing anything: take pictures of [3-5 places players spend time]. From the pictures and not the code, go from the largest surface to the smallest and list every cause whose effect is missing or wrong. Check:
- Weather on surfaces: rain wets, darkens, pools in low spots and splashes; snow settles; wind moves cloth, hair and smoke the same way.
- Light on surroundings: every bright sign or lamp spills its colour onto what is near it, and is reflected where the surface is smooth or wet.
- Contact: feet, wheels and furniture have contact shadows, and leave prints or ripples where the ground is soft or wet.
- Materials up close: skin, cloth and metal differ in how sharp their highlights are, and dirt sits where hands, feet and water would leave it.
- Repetition: no identical faces, props or puddle shapes in one view.
Take the one that covers the most of the screen. Push the value you think causes it to an extreme and take the picture again: if nothing changes, it is the wrong value. Then set it properly, at its cause (the material or light rule, not a filter on top).
Keep: art direction, layout, mood, and frame time within [10%] of [33 ms].
Leave out: bloom, film grain, sharpening and colour grading used to hide it.
Done when: the same pictures taken again show the effect in every place its cause is present, nowhere it isn't (dry under roofs), and the frame time is reported before and after.
```

## "Make it look better" / "Better graphics"
*Also: "it looks bad", "upgrade the visuals"*

**Could mean**
- **No focal point** (you can't tell where to look): composition and value contrast.
- **Default everything** (engine grey sky, one white light, untextured shapes): no art direction yet.
- **Inconsistent parts**: see "The art doesn't match".
- **Technical roughness** (jagged edges, blurry textures, shimmering): settings.

**Check first:** take a screenshot, squint at it, then view it in greyscale. Name the single biggest problem before touching anything.

**Better prompt**
```text
Aim: [game] should read clearly at a glance and look like one deliberate place, with the mood of [reference and the quality you want from it].
Work in this order and show a screenshot after each step:
1. Values: in greyscale, separate background, play space and interactive objects into three distinct brightness bands. The player is the strongest contrast on screen.
2. Palette: [1 dominant, 1 supporting, 1 accent]. The accent is reserved for things the player can use.
3. Light: replace the default light with a key, a softer fill of a different temperature, and a rim that separates characters from the background.
4. Depth: foreground framing, atmospheric fade with distance, soft contact shadows.
5. Finish: anti-aliasing, tone mapping, restrained bloom on true light sources only.
Keep: gameplay, collision, layout, [target frame rate].
Done when: a stranger shown a screenshot for two seconds can point to the player, the goal and the danger.
```

## "Make it look AAA" / "Next-gen graphics"
*Also: "make it look professional", "make it amazing"*

**Could mean**
- **Consistency and finish** (most cases): no placeholder parts anywhere in the frame.
- **Rendering features**: global illumination, high-detail geometry, volumetrics.
- **Presentation**: transitions, menus, title screen, sound.

**Check first:** scope. A small team reaches this look by narrowing the frame, not by matching a large studio's asset count. This often changes a lot, so agree the plan first.

**Better prompt**
```text
Aim: one small slice of [game], [the first room], finished to a standard that stands beside [reference game] in a side-by-side screenshot.
Method:
1. Build a reference board: 3 screenshots of [reference] with a similar camera and setting. Write down what they do with light, material, density and motion.
2. Finish only this slice: final lighting, materials, animation, effects, sound and UI. No placeholders in view.
3. Compare side by side at the same resolution. Name the single biggest gap. Fix it. Compare again. Repeat until the remaining gaps are asset count, not craft.
4. Write the rules you settled on into an art guide of one page, then apply them to the rest.
Keep: original characters, names and designs. Take quality from the reference, not content.
Budget: [60 fps on target hardware].
Done when: someone who hasn't seen the game picks the slice as "a real game" and can't point to an unfinished element.
```

## "It looks flat"
*Also: "no depth", "looks dull", "looks washed out"*

**Could mean**
- **Even lighting**: everything has the same brightness.
- **No depth cues**: foreground, middle and background share contrast and colour.
- **2D without layering**: no parallax, shadow or overlap.
- **Washed out**: colour space or tone mapping is set wrong.

**Check first:** look at the image histogram or a greyscale screenshot. Bunched in the middle means a value problem.

**Better prompt**
```text
Aim: a scene with real depth, where the eye travels from a dark, crisp foreground through a lit play space to a pale, soft distance.
Change:
- Key-to-fill ratio around 4:1, with the key from the side or behind, never straight from the camera.
- Cool shadows against warm light, or the reverse. Never pure black or grey shadows.
- Ambient occlusion and contact shadows so objects sit on the ground.
- Distance: reduce contrast and saturation and shift towards the sky colour. In 2D, 3-5 parallax layers with less detail the further back they are.
- Rim light or a subtle outline on the player and enemies.
Check: colour space and tone mapping are correct before adjusting anything by eye.
Keep: palette hues, layout.
Done when: in greyscale you can still count three separate planes, and no object appears to float.
```

## "It looks generic" / "It looks AI-made"
*Also: "looks like an asset flip", "it has no style"*

**Could mean**
- **Unchanged defaults**: stock sky, stock fonts, popular asset packs, purple-blue gradients.
- **No point of view**: nothing in the frame could only belong to this game.
- **Mixed sources**: several packs with different shape languages.

**Check first:** ask what this game is about that others aren't. The style should come from there.

**Better prompt**
```text
Aim: a look someone would recognise from a cropped screenshot, grown from [what is specific about this world: a drowned railway town, a kitchen seen by an ant].
Decide and write down before making anything:
- Shape language: [tall leaning triangles for danger, squat rounded forms for safety].
- Palette: 5 named colours taken from [a specific real source: 1960s Polish film posters, oxidised copper roofs], with a rule for each.
- One signature rule applied everywhere: [shadows are hatched / light sources are always round / nothing is perfectly vertical].
- Type: one display face with character plus one plain, readable face.
Then rework the most visible 20%: player, main enemy, ground, sky, HUD.
Avoid: default skyboxes, default fonts, purple-to-blue gradients, glow on everything, untouched store assets.
Keep: gameplay, collision, and any element testers already remember.
Done when: with the logo hidden, two screenshots from different levels are obviously the same game and not a different one.
```

## "Better lighting"
*Also: "the lighting feels off", "make the lighting moody"*

**Could mean**
- **No motivation**: light comes from nowhere.
- **No purpose**: the player isn't guided, and important things aren't lit.
- **Mood mismatch**: a tense scene lit like an office.
- **Too dark or too bright** to play.

**Check first:** list each light and why it exists. Remove any without a reason.

**Better prompt**
```text
Aim: light that tells the player where they are, what time it is, where to go and how to feel. Mood: [a specific image: 5 am in a hospital corridor, one tube failing].
Change:
- Key: [source, direction, temperature]. Every visible light has a fixture, window or flame that explains it.
- Contrast: [low-key: about 70% of the frame in shadow, detail still visible].
- Guidance: the exit and the next objective are the brightest or warmest spots in view. Dead ends fall off.
- Colour script: safe areas [warm amber], hostile areas [sickly green-white], with the change at the threshold.
- Volumetrics only where there is dust, mist or smoke to justify them.
- Characters: a soft light or rim so faces and silhouettes always read.
Performance: bake what never moves; limit shadow-casting lights to [2-4] in view.
Keep: enemy visibility, brightness setting in the options menu.
Done when: a first-time player walks towards the exit without a marker, and nothing important is lost on a dim laptop screen.
```

## "Make it more cinematic"
*Also: "like a movie"*

**Could mean**
- **Camera and framing** in key moments.
- **Grading and light** that hold a mood.
- **Staging**: reveals, pauses, scale.
- **Cutscenes**: check, because these take control away.

**Check first:** which moments? Cinematic everywhere tires the player and blocks play.

**Better prompt**
```text
Aim: [3 named moments: first sight of the city, the bridge collapse, the final door] staged with the confidence of a film, while the player keeps control wherever possible.
Change:
- Framing: compose the reveal through the level itself: a narrow, dark approach, then a wide, bright view with the subject on a third.
- Lens: tighten field of view by 10-15 degrees for intimacy, widen for scale, always eased over 0.6-1.2 s.
- Depth of field only in dialogue and cutscenes, never while the player is aiming or navigating.
- Grade: one look per act ([cold teal shadows, amber skin tones]) built with a lookup table on top of correct exposure.
- Sound: drop the music and thin the ambience for 1-2 s before the reveal.
- Cutscenes: under [20 s], skippable, matching the gameplay camera at both ends.
Keep: input response, HUD during danger.
Done when: each moment makes a good still, and no player reports feeling that control was taken away.
```

## "Make it more colourful" / "More vibrant"
*Also: "make the colours pop"*

**Could mean**
- **More saturation** (rarely the fix by itself).
- **More contrast between hues**: colours pop beside quiet neighbours.
- **More variety between areas**: every level shares a palette.

**Check first:** if everything is already saturated, the fix is to calm most of it down.

**Better prompt**
```text
Aim: colour that feels generous and sunlit, where the important things sing because the rest is quieter.
Change:
- Proportions about 60% calm base, 30% supporting hue, 10% vivid accent. Accent only on the player, pickups and goals.
- Pair accents with near-complements: [coral pickups against teal water].
- Shadows carry colour (blue-violet), never grey. Lights slightly warm.
- Give each area its own dominant hue and one shared colour that ties the game together.
- Raise saturation in midtones; ease it off in highlights and deep shadows.
Accessibility: every colour-coded thing also differs by shape, icon or pattern. Check with colour-blind simulation.
Keep: enemy and hazard colours exactly as players have learned them.
Done when: pickups are found at a glance in the busiest scene, and each area is recognisable from its palette alone.
```

## "Make it darker" / "Make it gritty"
*Also: "more mature", "more serious"*

**Could mean**
- **Tone**: consequences, scarcity, moral weight.
- **Surface**: wear, dirt, damage, weather.
- **Brightness**: literally less light (the usual misreading).

**Check first:** is the request about how it looks or what happens in it?

**Better prompt**
```text
Aim: a world that has been hard to live in: patched, weathered, short of everything, still inhabited.
Change:
- Surfaces tell their history: water stains below leaks, polished metal where hands go, repairs made from the wrong materials. Dirt collects where dirt collects, not evenly.
- Palette: desaturate the world, not the people. Keep one living colour ([the red of a scarf, a lit window]).
- Light: overcast or practical sources, long soft shadows, detail still readable in the dark areas.
- Consequence: [injuries persist, shops run out, people refer to what was lost].
- Sound: wind through gaps, distant machinery, quiet.
Leave out: a brown filter, gore as a substitute for mood, darkness that hides gameplay.
Keep: humour and warmth in small amounts, so the dark parts have contrast.
Done when: a screenshot of an empty room suggests who lived there and what went wrong.
```

## "Make it cuter" / "Make it cosy"
*Also: "make it more charming", "more wholesome"*

**Could mean**
- **Character appeal**: proportions, faces, reactions.
- **Comfort**: warmth, safety, small rituals.
- **Lower pressure**: timers and penalties undercut a cosy look.

**Check first:** look for mechanics that create stress. A soft look over a harsh timer still feels stressful.

**Better prompt**
```text
Aim: the feeling of coming in from the rain to a warm kitchen. Small, safe, handmade, pleased to see you.
Change:
- Shapes: rounded corners, thick forms, slightly wonky lines. Characters with large heads (about 1:2 to 1:3), low wide-set eyes, tiny hands.
- Light: pools of warm lamplight (2700-3000 K) against cool dusk. Long golden evenings.
- Motion: gentle squash and stretch, breathing idles, things that wobble when brushed past.
- Reactions: everything touched replies: the cat stretches, the kettle sings, the plant perks up.
- Pressure: no fail states in [core activity]; timers become times of day; unfinished tasks wait.
- Sound: soft attacks, felt piano, fire, rain on glass, small wooden clicks for the UI.
Keep: goals and progress. Cosy still needs something to look forward to.
Done when: a player lingers for a minute with nothing to do and doesn't feel they are wasting time.
```

## "Make it look retro"
*Also: "old-school", "PS1 style", "8-bit"*

**Could mean** a specific era. Pin it down, because the rules differ:
- **8-bit**: tiny palettes, tile grids, hardware sprite limits.
- **16-bit**: richer palettes, parallax, larger sprites.
- **Early 3D**: low polygon counts, unfiltered textures, vertex wobble, short draw distance.

**Check first:** native resolution and texture filtering. Mixed pixel sizes break the look faster than anything.

**Better prompt**
```text
Aim: a faithful [early 3D console, about 1997] look, as fondly remembered, with modern comfort.
Rules:
- Render at [320x240], scale up by whole numbers with nearest-neighbour filtering. One pixel size everywhere, including UI and effects.
- Textures [64-128 px], limited palette, ordered dithering. No normal maps, no smooth gradients.
- Models [300-800] triangles, vertex-lit, with vertex snapping and slight affine texture warp.
- Fog closes in at [25 m] and matches the sky colour.
- Animation on stepped keys at [12-15 fps]; gameplay and camera stay at full frame rate.
- Sound: low sample rates, short loops, simple reverb.
Modernise: controls, camera, checkpoints, text size. Make wobble and dithering adjustable.
Keep: current gameplay timings and hitboxes.
Done when: a screenshot could pass for the era, and the controls couldn't.
```

## "The art doesn't match" / "Make the style consistent"
*Also: "the assets look out of place"*

**Could mean** a mismatch in any of: outline, detail density, palette, pixel size, lighting model, proportions.

**Check first:** put every asset side by side on one neutral sheet under the same light. The outliers show themselves.

**Better prompt**
```text
Aim: every element looks as if one person made it in one week.
1. Pick the anchor: [the asset that best represents the game]. Everything moves towards it.
2. Write its rules: outline (thickness, colour), detail density, texel density ([512 px per metre] or one pixel size), palette, highlight style, corner roundness, head-to-body ratio.
3. Sort all assets: matches / fixable / replace. List them before changing any.
4. Fix the cheap things first: shared palette or gradient map, one shader for all, same outline, same texel density.
5. Replace what can't be fixed, most-seen first.
Keep: silhouettes players already recognise, collision sizes.
Done when: the side-by-side sheet has no obvious outlier, and a new asset can be made from the written rules alone.
```

## "Better textures" / "Better materials"
*Also: "it looks like plastic", "textures look blurry"*

**Could mean**
- **Plastic look**: uniform roughness, wrong metallic values.
- **Blurry or stretched**: low or uneven texel density, poor UVs.
- **Obvious tiling**: repeats at a distance.

**Check first:** which of the three? The fixes don't overlap.

**Better prompt**
```text
Aim: surfaces you can almost feel: chalky plaster, oiled wood, cold worn steel.
Change:
- Roughness carries the story: at least [0.2] variation across each material, smoother where touched, rougher where weathered. Metallic is 0 or 1, nothing between except at dirt edges.
- Layer: base, then large-scale colour variation, then edge wear and settled dust driven by curvature and occlusion.
- Texel density: consistent [512-1024 px per metre] at eye level, half that out of reach.
- Tiling: break up with a second, larger noise pattern, rotated variants and decals at natural focal points.
- Filtering: mipmaps on, anisotropic filtering 8x or higher, normal maps imported as normal maps.
Memory budget: [size], compressed.
Keep: the art style's level of detail. Stylised games need clean shapes more than fine grain.
Done when: nothing reads as plastic under a moving light, and no repeat is visible from the main camera.
```

## "Make the character look cooler"
*Also: "better character design"*

**Could mean**
- **Weak silhouette**: unrecognisable in black.
- **Too much detail**: nothing leads.
- **No personality** in pose or movement.

**Check first:** fill the character with black at gameplay size. Is it still recognisable?

**Better prompt**
```text
Aim: [character] is recognisable at 64 px, and their design tells you who they are before they move: [a courier who has outrun three wars].
Change:
- Silhouette: one big, asymmetrical idea ([an oversized satchel worn high on one shoulder]). Clear gaps between limbs and body.
- Detail by thirds: busy near the face and hands, calm elsewhere.
- Colour: 3 main colours, with the brightest near the head. Distinct from every enemy and background.
- Story props: 2 worn, useful objects that hint at history. Nothing that is only decoration.
- Pose: an idle stance that shows attitude ([weight on the back foot, always half turned to leave]).
Original design. Not modelled on an existing character.
Keep: hitbox, rig, animation set.
Done when: a new player describes the character's job or temperament from one still image.
```
