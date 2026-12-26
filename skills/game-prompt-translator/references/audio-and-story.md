# Audio and story: sound, music, dialogue, characters, emotion

Templates to adapt. Claude can write sound specifications, synthesis code, mixing logic, scripts and dialogue. Say plainly when a recording, composer or voice actor is still needed.

**In this file:** better sound · repetitive sound · better music · better story · natural dialogue · interesting characters · choices that matter · more emotional

## "Make it sound better" / "Better sound effects"
*Also: "the audio is bad", "it sounds cheap"*

**Could mean**
- **Mix**: everything at the same level, fighting for space.
- **Thin sounds**: single layer, no body.
- **Missing sounds**: actions in silence.
- **No space**: a cave sounds like a cupboard.

**Check first:** record two minutes of play and listen without watching. What is missing, what hurts, what masks what?

**Better prompt**
```text
Aim: you could follow the game with your eyes shut. Every sound says what it is, where it is and how much it matters.
Change:
- Coverage: list every action and state change, and mark those without a sound. Fill the 10 most frequent first.
- Layers: sharp start (first 10 ms), body that tells the material, tail that tells the space.
- Mix: groups for [voice, player, enemies, world, music, interface]. Priority in that order. Music dips 3-6 dB under speech, 50 ms down and 400 ms back.
- Room in the spectrum: cut music slightly around 2-4 kHz so speech and warnings come through.
- Space: reverb per area, muffling behind walls, quieter and duller with distance.
- Limits: at most [4] copies of one sound at once, oldest quietest first to go.
- Loudness: about -24 LUFS overall on console and PC, -18 on mobile. No clipping.
Keep: sounds players already use as signals.
Done when: with eyes shut, testers name what's happening and from which direction 8 times in 10.
```

## "The sounds are repetitive"
*Also: "the footsteps are annoying", "that sound gets old"*

**Could mean**
- **One sample repeated.**
- **Too loud or too bright** for how often it plays.
- **Short music loop** with a memorable hook.

**Check first:** which sound plays most per minute? That's the one, even if players blame another.

**Better prompt**
```text
Aim: sounds heard a thousand times stay pleasant because they're never quite the same and never ask for attention.
For the 5 most frequent sounds:
- [4-8] variations, never the same one twice running.
- Random pitch within +/-5% and level within +/-2 dB. Small start offset for layered parts.
- Let the game shape them: speed, weight, surface, health.
- More often means quieter, softer at the start, less in the 2-5 kHz range.
- Rapid repeats: thin out layers after the third in one second.
Music: loops of [2+ min], or 3-4 parts that come and go with the action, with stretches of silence.
Keep: reward sounds consistent. Recognition is part of the reward.
Done when: after 20 minutes testers don't mention it, and no two neighbouring repeats are identical.
```

## "Make the music better" / "Add epic music"
*Also: "the music doesn't fit"*

**Could mean**
- **Wrong mood or period.**
- **Doesn't respond** to what's happening.
- **No identity**: could be from any game.
- **Never stops.**

**Check first:** mute it. If the scene works better, the scene needed quiet.

**Better prompt**
```text
Aim: music with a memory. A short theme that means [home], first heard whole, later broken, finally answered.
Direction:
- Palette: [3-4] instruments from the world of the game ([prepared piano, bowed metal, a small brass section that sounds tired]). Named exclusions: [no choir, no trailer drums].
- Theme: [5-7] notes, singable, able to survive in major, minor, slow and as a single instrument.
- Tempo and key per state: explore [70 bpm], tension [same tempo, fewer notes, low drone], fight [140 bpm].
- Adaptive: stems that enter and leave on the bar. Fight ends with a proper ending, not a fade.
- Silence: at least [a third] of exploration has no music.
- Leave the speech range open.
Deliver: a brief for a composer, or [generated / synthesised placeholder] marked as such, plus the code that switches layers.
Keep: any theme players already recognise, and enough quiet for gameplay sounds.
Done when: a tester can hum the theme after an hour, and transitions are never noticed.
```

## "Write a better story"
*Also: "the story is boring", "add a story"*

**Could mean**
- **No want**: the hero has no clear desire.
- **No cost**: nothing is hard to choose.
- **Told, not played**: story and play don't touch.
- **Too much background.**

**Check first:** what does the player do most? The story should make that action mean something.

**Better prompt**
```text
Aim: a story only this game could tell, because it's about what the player does: [sorting other people's letters].
Before any scenes, write one line each:
- Want: [name] wants [concrete thing] because [private reason].
- Obstacle: someone with a good reason to stop them.
- Cost: what they must give up to get it.
- Question the story asks and never answers aloud: [who has the right to know the truth?].
- Change: the main action means something different at the end than at the start.
Then outline [5] turns, each caused by the last ("therefore", never "and then").
Put it into play: each turn changes what the player can do, where they can go or how something works.
Economy: no scene over [90 s]. Enter late, leave early. Background only when someone needs it.
Leave out: chosen ones, amnesia, ancient evils, unless given a real twist.
Keep: established names, places and facts.
Done when: a tester retells it with "because", and remembers one choice they didn't want to make.
```

## "Make the dialogue more natural"
*Also: "the dialogue is cringe", "everyone sounds the same"*

**Could mean**
- **Explaining**: characters say what both already know.
- **Same voice** for everyone.
- **Too direct**: people state their feelings.
- **Too long.**

**Check first:** cover the names. Can you tell who is speaking?

**Better prompt**
```text
Aim: people talking past each other, wanting things, leaving the important part unsaid.
For each speaker, define: what they want in this scene, what they won't say, rhythm (short and clipped / long and wandering), [2] habits of speech, and one word they'd never use.
Rewrite:
- Cut the first and last line of every exchange. Then cut a third of the rest.
- Replace statements of feeling with an action, a change of subject or a detail.
- Move exposition into disagreement, or into the world.
- Interruptions, unfinished sentences and wrong answers, in moderation.
- At most [2 lines / 25 words] at a time on screen.
- Player replies differ in attitude and result, not only wording, and the short version matches what's then said.
Read aloud. Anything hard to say goes.
Keep: plot facts, quest information (say it once clearly, then log it).
Show: 3 before-and-after lines first, for tone.
Done when: with names hidden, readers identify each speaker 8 times in 10.
```

## "Make the characters more interesting"
*Also: "the characters are flat", "give them personality"*

**Could mean**
- **No contradiction**: one trait each.
- **No role in play**: they could be replaced by a sign.
- **No relationships** except with the player.

**Check first:** describe each without job, looks or history. If nothing's left, start there.

**Better prompt**
```text
Aim: characters players argue about afterwards.
For each of [4] characters:
- Contradiction: [a generous man who keeps count].
- Want and need, pulling in different directions.
- A habit seen in action: [always repairs things that aren't broken].
- An opinion about each of the others, at least one mistaken.
- Role in play: what the player can do only with them, or because of them.
- One moment where they act against type, and the reason is discoverable.
- How they show it without words: stance, room, what they carry.
Introduce through what they do in their first [10 s], not by description.
Avoid: tragic backstory as a substitute for personality, and stereotypes.
Keep: established facts.
Done when: testers predict how each would react to a new situation, disagree about one of them, and use names, not roles.
```

## "Make choices matter"
*Also: "choices feel fake", "add branching"*

**Could mean**
- **No visible consequence.**
- **Obvious right answer.**
- **Uninformed**: the player guesses.
- **Wants different endings**: costly, and often not what is missing.

**Check first:** do players hesitate? A choice without hesitation doesn't weigh anything, whatever it leads to.

**Better prompt**
```text
Aim: the player's thumb hovers over the button.
For each major choice ([4] in total):
- Two things the player cares about, and only one can be kept. Both defensible.
- Enough known to choose, not enough to be sure.
- Three echoes: at once (a face, a silence), later ([20 min]: someone mentions it), and lasting (a place or person changed).
- The game doesn't judge: no points, no good/evil colours.
Structure: branches that rejoin, with remembered facts that alter scenes, dialogue and who is present. Reserve full branches for the last act.
Small choices: [10] with quick, charming reactions and no plot weight.
Technical: store facts ("told_mara_truth"), not branches, and log which scenes read each fact.
Keep: total writing within [2x] a linear script.
Done when: testers split near 50/50 on each major choice, and mention consequences they noticed.
```

## "Make it more emotional"
*Also: "make players cry", "make it sad"*

**Could mean**
- **No attachment yet**: loss before love.
- **Pushed too hard**: music and tears tell the player what to feel.
- **Player not involved**: it happens to someone else.

**Check first:** how much ordinary, happy time has the player spent with what's about to be lost?

**Better prompt**
```text
Aim: grief that arrives quietly, through something small. [The second cup, still set out.]
Change:
- Attachment first: [3] ordinary shared moments, with a small ritual the player performs ([ring the bell, she waves back]).
- The ritual carries it: afterwards, let the player do it again, and nothing answers.
- The player's hands are involved: they do the hard thing themselves, with normal controls, slowly.
- Understate: fewer words, no swelling strings, hold the quiet [5 s] longer than is comfortable.
- One specific detail over general sadness.
- Time after: a calm stretch with nothing to do but walk.
Leave out: slow motion, crying close-ups, characters explaining the loss.
Care: content note for heavy themes. Never use a player's real data or guilt about quitting.
Keep: the player's control and pace. Let them stay as long as they want, or move on.
Done when: testers go quiet, and mention the small detail rather than the event.
```
