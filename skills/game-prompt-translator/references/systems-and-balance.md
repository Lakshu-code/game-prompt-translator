# Systems and balance: fun, difficulty, progression, economy, replay value

Templates to adapt. For anything numeric, put the values in one data file or table so they can be tuned without touching code.

**In this file:** make it fun · boring or repetitive · too hard · too easy · addictive · balance · better progression · more replayable · more depth · pacing · economy is broken · better loot · more content · more unique · add a feature

## "Make it fun" / "Make it more fun"
*Also: "it's not fun", "something's missing"*

**Could mean** a specific kind of enjoyment is missing. Work out which kind this game promises:
- **Sensation**: it feels good to touch.
- **Challenge**: getting better at something.
- **Discovery**: finding things out.
- **Expression**: doing it my way.
- **Fantasy or story**: being someone, somewhere.
- **Company**: playing with or against people.
- **Unwinding**: calm, familiar rhythm.

**Check first:** play the core loop for five minutes with nothing else. If the basic action isn't enjoyable alone, adding features won't help.

**Better prompt**
```text
Aim: [game] should deliver [challenge] first and [expression] second. In one sentence, the good moment is: "[I barely made it, and it was my plan]".
1. Write out the core loop as verbs ([scout, commit, escape, upgrade]) and mark where a real decision happens. No decision means no fun yet.
2. Fix the weakest step first:
   - Action feels dull: feel and feedback.
   - Choice is obvious: add a trade-off, so each option costs something.
   - Outcome is predictable: add variation the player can read and respond to.
   - Reward is meaningless: connect it to the next choice.
3. Make the good moment happen within [2 minutes] of starting, and at least every [3 minutes] after.
4. Cut one thing that never leads to that moment.
Keep: what testers already enjoy. List it first.
Done when: testers ask for another go without being offered one.
```

## "It's boring" / "It gets repetitive"
*Also: "it gets old fast", "it's the same thing over and over"*

**Could mean**
- **Mastered**: no new challenge.
- **Predictable**: same situation, same answer.
- **Too long between decisions.**
- **No purpose**: actions don't lead anywhere.

**Check first:** at which minute do players stop paying attention, and what have they seen three times by then?

**Better prompt**
```text
Aim: the same verbs, but each time they mean something slightly different.
Change:
- Map minutes 0-20: what's new, what's decided, what's rewarded. Mark any stretch over [3 min] without at least one.
- Vary the situation before adding verbs: combine enemies, change the space, limit a resource, flip the goal (defend instead of attack).
- Introduce something new every [5-8 min]: a rule, a tool, a place, a twist.
- Cut repetition: shorten or skip anything the player has already mastered.
- Break the pattern once per session with a different kind of scene.
Keep: the core loop and its controls.
Done when: the timeline has no empty stretch, and interest holds past the minute where it used to drop.
```

## "It's too hard"
*Also: "players keep dying", "make it easier"*

**Could mean**
- **Unclear**: players don't know a rule, move or danger.
- **Unfair**: see `combat-and-ai.md`.
- **Spike**: one place is far harder than its surroundings.
- **Punishing**: failure costs too much time.
- **Really too hard** for the intended audience.

**Check first:** where do they die, and what did they not do that would have helped? If most never used [block], it isn't a damage problem.

**Better prompt**
```text
Aim: players feel stretched, not stopped. Every failure teaches something, and the next try begins at once.
First: log deaths by place and cause across [5] sessions. Then fix in this order and stop when it works:
1. Clarity: teach the missing skill in a safe place just before it's needed.
2. Cost of failure: checkpoint within [30 s] of play, restart in under [2 s], keep what was learned or earned.
3. Fairness: longer windups, smaller enemy hitboxes, no off-screen attacks.
4. Spikes: smooth the worst point to within [20%] of the rooms on either side.
5. Numbers last: adjust damage or health by [10-15%] at a time.
Options: separate settings for damage taken, timing windows and game speed, named without judgement.
Keep: the final challenge and the pride of beating it.
Done when: the hardest point takes [3-5] tries for the intended player, and deaths are spread out, not piled in one spot.
```

## "It's too easy" / "Make it harder"
*Also: "there's no challenge", "make it more challenging"*

**Could mean**
- **One strong strategy** beats everything.
- **Slack resources**: always full health and ammo.
- **Skills never tested together.**
- **Experts want more**, while others are fine.

**Check first:** don't raise health. Ask which decisions players no longer have to make.

**Better prompt**
```text
Aim: challenge that demands sharper thinking, not longer fights.
Change:
- Combine: pair threats that need opposite answers ([one punishes staying, one punishes moving]).
- Tighten windows by [15-20%], but keep warnings just as clear.
- Resources: arrive at each big fight with a real choice about what to save.
- Counter the best strategy softly: add enemies it doesn't suit, without banning it.
- Ask for mastery: optional goals ([no damage, under 60 s]) with worthwhile rewards.
- Harder modes change behaviour and placement first, numbers second.
Leave out: more enemy health, instant deaths, hidden information.
Keep: the normal path for current players. Put extra challenge in optional content or higher difficulty.
Done when: fight length is within [10%] of before, success rate drops to [target], and testers name a new tactic they had to learn.
```

## "Make it addictive"
*Also: "keep players coming back", "increase retention"*

**Could mean**
- **Compelling**: "one more turn", because the next goal is close.
- **Habit**: a reason to return tomorrow.
- **Compulsion**: pressure, loss and gambling-like rewards. Don't build this one.

**Check first:** why do players leave? The first session decides most of it.

**Better prompt**
```text
Aim: players come back because they're looking forward to something, and leave feeling good about the time spent.
Change:
- Overlapping goals: one about to finish ([1 min]), one this session ([15 min]), one long-term ([days]). At any stopping point, something is nearly done.
- Unfinished ideas: end sessions with a new option just unlocked.
- Return: a warm summary of where they were, and one easy win to restart.
- Variety: tomorrow's session differs ([rotating modifier, new visitor]).
- Good stopping points: clear breaks and saves anywhere.
- Mastery: visible improvement in the player, not only in their numbers.
Don't use: punishing missed days, false urgency, paid random boxes, hidden odds, energy timers that sell relief. Take special care if children play.
Measure: return after 1 and 7 days, alongside "was that time well spent?"
Keep: the core loop, and the player's right to stop without losing anything.
Done when: return rate improves and the satisfaction answer doesn't fall.
```

## "Balance the game" / "Is this balanced?"
*Also: "this weapon is overpowered"*

**Could mean**
- **One dominant option.**
- **Useless options** nobody picks.
- **Feels unfair** though the numbers are fine.
- **Curve problem**: fine early, broken later.

**Check first:** pick rate and win rate if you have them. A popular option isn't always strong, and a strong one isn't always popular.

**Better prompt**
```text
Aim: every option is the right answer to some situation, and no option is the answer to all of them.
1. Table every [weapon]: cost, damage per second, burst, range, risk, effort to use. Work out value against a baseline.
2. Mark outliers beyond [15%], and options that are worse at everything than another.
3. Give each a job in one sentence. Merge or rework any two with the same job.
4. Adjust the weakness first (slower, riskier, shorter range), and raw power last. Prefer lifting weak options to cutting loved ones.
5. Change by [5-10%], one variable at a time, and write down why.
6. Simulate: [1000] automated matches per pairing, reported as a grid.
Keep: each option's personality. Perfectly equal is dull.
Done when: no option wins above [55%] across all situations, each wins at least one, and testers disagree about which is best.
```

## "Better progression" / "Leveling up feels pointless"
*Also: "add progression", "upgrades are boring"*

**Could mean**
- **Numbers only**: +5% nobody feels.
- **The world keeps pace**: enemies scale up, so nothing changes.
- **Wrong spacing**: flood, then drought.
- **No choices.**

**Check first:** after an upgrade, does the player do anything differently?

**Better prompt**
```text
Aim: players feel themselves becoming someone new, and can prove it by going back.
Change:
- Verbs over numbers: at least 1 in 3 upgrades adds or changes an action ([dash passes through enemies]).
- Felt numbers: any stat change is at least [15-20%], or it's merged with another.
- Choices: [2-3] options that suit different styles. No option that is always right. Changing your mind is cheap.
- Spacing: first upgrade within [5 min], then steadily wider gaps. Never more than [20 min] without one.
- Proof: bring back an early enemy or place so the difference shows.
- Tease: let players see one powerful thing they can't have yet.
Cost curve: start at [cost = base x 1.15^level] and check it against income per minute.
Keep: skill still matters more than level.
Done when: two testers with 2 hours played have visibly different builds, and both defend theirs.
```

## "Make it more replayable"
*Also: "there's no reason to play again"*

**Could mean**
- **Different every time**: variation.
- **Different because I chose differently**: paths, builds.
- **Better than last time**: scores, mastery.
- **More to uncover**: secrets, endings.

**Check first:** which suits this game? Randomness doesn't help a story game, and branches don't help a score game.

**Better prompt**
```text
Aim: at the end, the player is already thinking "next time I'll try...".
Choose one main source and do it properly: [builds that change how you play].
- Difference early: the second run differs within [2 min], not at the end.
- Mutually exclusive choices: picking one closes another, visibly.
- End screen: shows what was missed, a personal best, and one suggestion.
- Skip what's known: tutorials, long intros and seen scenes.
- Mastery: medals or times just beyond the player's current result.
- Unlocks widen the options instead of raising power, so later runs aren't simply easier.
Keep: a complete, satisfying first run.
Done when: half of testers start again unprompted, and describe the second run as different, not just better.
```

## "Add more depth"
*Also: "it's too simple", "add more strategy"*

**Could mean**
- **Depth**: few rules, many consequences.
- **Complexity**: more rules. Often asked for by mistake.

**Check first:** can existing elements affect one another? Depth usually hides in missing interactions.

**Better prompt**
```text
Aim: simple to explain, still surprising after ten hours. Same number of buttons.
Change:
- Interaction grid: list existing elements ([fire, water, wind, enemies, crates]) on both axes and fill the empty squares. Add the 5 most interesting as consistent rules.
- Trade-offs: each strong choice gives up something players care about.
- Timing and position: make when and where matter as much as what.
- Counterplay: every strong plan has an answer visible in advance.
- Remove any rule that players forget without it hurting them.
Budget: [0-1] new mechanics. New interactions are free.
Keep: a beginner can still play by instinct.
Done when: testers discover a combination nobody planned, and the rules still fit on one card.
```

## "The pacing is off" / "It's too slow"
*Also: "it drags", "it takes too long to get going"*

**Could mean**
- **Slow start.**
- **Flat middle**: no rises and falls.
- **Dead time**: walking, waiting, menus, long animations.
- **Too fast**: no time to absorb.

**Check first:** record a session and label every 10 seconds: deciding, acting, watching, waiting, travelling.

**Better prompt**
```text
Aim: a session shaped like a good story: a quick hook, rising waves, a peak, a breath, and a reason to continue.
Change:
- Start: playing within [30 s], first real decision within [2 min]. Move explanation to when it's needed.
- Waiting and travelling: under [20%] of the session. Shorten, skip, or put something interesting there.
- Waves: every [5-7 min], a peak followed by 30-60 s of calm. Each peak a little higher.
- Alternate kinds of attention: action, thought, wonder, reward. Never the same kind three times running.
- Long animations: full the first time, half after that.
Keep: quiet moments that do emotional work.
Done when: the labelled timeline shows clear waves, and testers underestimate how long they played.
```

## "The economy is broken"
*Also: "players have too much money", "everything's too expensive"*

**Could mean**
- **Income outruns spending** (inflation).
- **Nothing worth buying.**
- **Grind**: prices are far ahead of income.
- **Exploit**: a loop that prints money.

**Check first:** list every way money comes in and goes out, per hour. The problem usually shows immediately.

**Better prompt**
```text
Aim: the player can always afford something, never everything, and thinks before spending.
1. Sheet: every source and sink, amount per minute, by stage of the game (early, middle, late).
2. Set the target: a meaningful purchase every [8-12 min], with savings rarely above [2] purchases' worth.
3. Close exploits: check buy-sell, craft-sell and respawning rewards for profit loops.
4. Add sinks that players want: [convenience, looks, experiments, risky bets]. Repairs and taxes feel like punishment, so use them lightly.
5. Late game: sinks that grow with wealth.
6. Simulate 10 hours for a careful, an average and a wasteful player.
Keep: what players own now. If values change, convert fairly.
Done when: all three simulated players stay within the target range at hours 1, 5 and 10.
```

## "Make the loot better" / "Make rewards exciting"
*Also: "drops are boring", "chests aren't worth it"*

**Could mean**
- **Not meaningful**: tiny differences.
- **Not special**: rare looks like common.
- **Too much**: sorting is a chore.
- **No anticipation.**

**Check first:** of the last 20 drops, how many changed what the player did?

**Better prompt**
```text
Aim: a small jolt of hope each time something drops, and a real decision when it matters.
Change:
- Fewer, better: cut volume by [50%]. Turn the rest into materials automatically.
- Rare items change rules, not numbers ([arrows return to you]).
- Read at a glance: rarity by beam height, sound and shape as well as colour. The rare sound is heard nowhere else.
- Anticipation: 0.5-1 s of build-up on chests, skippable, and never longer for worse results.
- Luck protection: raise the odds after each miss, and guarantee by [15] tries.
- Compare: show the difference from what's equipped in one line.
Fairness: publish the odds. No paid random rewards.
Keep: overall power gained per hour.
Done when: 1 drop in 5 prompts a real choice, and players recognise a rare drop with their eyes closed.
```

## "Add more content"
*Also: "it's too short", "there's not enough to do"*

**Could mean**
- **Wants more** of a good thing.
- **Runs out too quickly**: consumed faster than intended.
- **Existing content is too alike** to feel like much.

**Check first:** how much of the current content do players see? Unseen content is the cheapest new content.

**Better prompt**
```text
Aim: each addition gives a new reason to use what players already know.
1. Audit: list current [levels, enemies, items], what's unique about each, and what share of players reach it.
2. Surface what's missed: better signposts, earlier placement.
3. Recombine: [6] new situations from existing parts, each with a one-sentence idea unlike the others.
4. New: [2] additions chosen for how many others they multiply ([a grappling hook refreshes every level]).
5. Build tools or data formats so the next ten are cheap.
Order by (hours of play added) / (days to make).
Keep: quality level. No filler to extend length.
Done when: each new piece can be described without the words "another" or "more".
```

## "Make it more unique" / "Make it stand out"
*Also: "it's too similar to other games"*

**Could mean**
- **No hook**: nothing to say in one sentence.
- **Hook exists but is buried.**
- **Familiar look over an original idea**, or the reverse.

**Check first:** say what makes it different in under 15 words. If you need "but with better...", keep looking.

**Better prompt**
```text
Aim: someone describes it to a friend in one sentence, and the friend asks a question.
1. List what the genre always does. Pick the one assumption worth breaking: [time only moves when you spend money].
2. Give 5 hooks built on that, each as "You ___, but ___". Judge them on: clear in a 10-second clip, creates new decisions, affordable to build.
3. Follow the chosen hook through everything: controls, enemies, story, interface, sound. Change whatever would be the same without it.
4. Put it in the first 60 seconds and in the first screenshot.
5. Cut generic systems that dilute it.
Keep: familiar conventions wherever the hook doesn't need a change.
Done when: 4 of 5 people describe the same hook, unprompted, after five minutes.
```

## "Add [crafting / a skill tree / survival / fishing]"
*Also: any big feature named in one or two words*

**Could mean** the feature itself, or the feeling it gave in another game: ownership, planning, a calm break, scarcity.

**Check first:** what would the player do with it, and what is missing today? The answer may be smaller than the feature.

**Better prompt**
```text
Aim: add [crafting] so that players [improvise under pressure], supporting the core loop of [explore, fight, escape].
Purpose: one sentence on what decision it adds. If there isn't one, stop and say so.
Smallest useful version:
- [6] materials, [8] recipes. Every material has at least 2 uses that compete.
- Where: [at campfires only, so it's a planning moment].
- Connects to: [exploration supplies it, combat consumes it].
- Interface: [3] actions or fewer from wanting to having. Show what's missing and where to find it.
Build order: data model, logic with tests, plain interface, one full loop in play, then polish.
Doesn't include: [durability, quality levels, trading]. List them as later ideas.
Keep: balance of existing rewards. Say what gets reduced to make room.
Done when: testers use it unprompted in the first 20 minutes, and removing it would make the game worse.
```
