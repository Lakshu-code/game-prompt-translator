# Interface and onboarding: menus, HUD, tutorials, readability, accessibility

Templates to adapt. Sizes are at 1920x1080 unless stated.

**In this file:** better UI · cluttered HUD · professional menus · better tutorial · nobody understands what's happening · hard to read · more accessible · annoying inventory · controller support

## "Make the UI look better"
*Also: "the UI is ugly", "improve the interface"*

**Could mean**
- **Weak hierarchy**: everything shouts at the same volume.
- **Doesn't belong**: looks like a website on top of a game.
- **Inconsistent**: mixed fonts, spacing and corners.
- **Lifeless**: no states or movement.

**Check first:** squint at a screenshot. The first thing you notice should be what the player needs most.

**Better prompt**
```text
Aim: an interface that looks as if it was made inside the world of [game], and is understood in half a second.
Change:
- Hierarchy: rank everything on screen 1-3. Level 1 gets size and contrast, level 3 gets quiet. One primary action per screen.
- Material: draw from the world: [stamped tin, ledger paper, brass switches]. Choose one material idea and stay with it.
- System: spacing in steps of 8 px, 2 typefaces, 4 text sizes, 1 corner style, and set colours for [health, danger, currency, selected].
- States: normal, focused, pressed, disabled, loading, all clearly different and not by colour alone.
- Motion: enter in 150-250 ms with ease-out, leave faster. Pressed responds within 1 frame. Nothing blocks input.
- Sound: hover, confirm, back, error as one family.
Leave out: gradients and glow as decoration, borders around borders, default engine widgets.
Keep: where things are, unless hierarchy demands a move.
Done when: new players find [play, inventory, settings] in under 3 s each, and one screen placed beside another clearly belongs with it.
```

## "The HUD is cluttered" / "Clean up the screen"
*Also: "too much on screen"*

**Could mean**
- **Too many permanent elements.**
- **Everything has equal weight.**
- **Information far from where it's needed.**

**Check first:** for each element: how often is it used, and what happens if it's missing for 10 seconds?

**Better prompt**
```text
Aim: a screen that belongs to the game world, with information arriving just when it matters.
1. List every HUD element with: how often it's needed, how urgent, and current position.
2. Sort: always (at most [3]), when changed, when asked for, remove.
3. Move urgent information near the player's focus: [ammo by the crosshair, low health at the edges of view].
4. Group the rest in two corners, inside a 5% safe margin.
5. "When changed" items fade in within 100 ms, stay 3 s, fade out over 400 ms.
6. Replace numbers with shapes where exact values don't matter.
Options: HUD size, opacity, always-on mode.
Keep: anything needed for a split-second decision.
Done when: at rest the HUD covers under [5%] of the screen, and testers answer "how much health do you have?" correctly without searching.
```

## "Make the menus look professional"
*Also: "better main menu", "better title screen"*

**Could mean**
- **First impression**: the title screen sets no mood.
- **Navigation**: too deep, unclear focus, no way back.
- **Missing basics**: settings, pause, confirmations.

**Check first:** time from launch to playing, in seconds and in button presses.

**Better prompt**
```text
Aim: the title screen is the first scene of the game: [the diner at night, rain, one light on], alive and inviting.
Change:
- Living background from the real game, with slow movement and room for the menu. Theme music begins within 1 s.
- One clear first option: Continue if there's a save, otherwise Play. At most [5] entries.
- From launch to playing: [2] presses, under [15 s].
- Focus is always visible. Back always goes back. The menu remembers where it was.
- Transitions: 200-300 ms, connected in direction, skippable.
- Settings: display, sound (separate sliders), controls (remapping), accessibility, language. Preview changes live.
- Confirm only what destroys something.
Works with: mouse, keyboard, controller, [touch].
Keep: existing saves and settings.
Done when: a tester starts, changes the volume, and is in the game in under 30 s without asking anything.
```

## "Make a better tutorial" / "Add a tutorial"
*Also: "players skip the tutorial", "nobody reads the instructions"*

**Could mean**
- **Wall of text.**
- **Everything at once**, before it's useful.
- **No practice.**
- **Not needed**: the first level could teach it.

**Check first:** list what a player needs in the first five minutes. It's usually 3 things, not 12.

**Better prompt**
```text
Aim: players learn by doing something they'd want to do anyway, and never feel they're being taught.
1. List every skill, when it is first needed, and the one before it.
2. For each: show it, let them try it safely, then ask for it for real. One new thing at a time.
3. Teach through the space: a low wall that must be jumped, before a gap that matters.
4. Words last: under [8] words, shown next to the thing, with the right button icon for the current device.
5. Adaptive: show a prompt only if the player hasn't done it within [6 s]. Never explain what they've already done.
6. A real win within [2 min].
7. Later: explain advanced moves when they'd help, not up front. A list of controls is always in the pause menu.
Keep: skippable, never repeated after the first time.
Done when: 4 of 5 newcomers use every core skill within [5 min], with nobody helping and no text over one line.
```

## "Players don't understand what's happening"
*Also: "it's confusing", "make it clearer"*

**Could mean**
- **Cause isn't shown**: things happen without visible reasons.
- **State is hidden**: is it ready, broken, locked?
- **Goal is unclear.**
- **Overload**: too much at once.

**Check first:** pause at a confusing moment and ask: what's my goal, what can I do, what just happened? The one they can't answer is the problem.

**Better prompt**
```text
Aim: at any moment, a player can answer three questions: what am I trying to do, what can I do now, and what just happened?
Change:
- Goal: one short line, available at a button press, and shown again after a break or [2 min] without progress.
- Possible: things you can use look usable (shared colour, shape or outline within [3 m]). Things you can't use yet say why.
- Cause: every change of state gets a visible source, a link (line, projectile, flash) and a result, in that order, at least 100 ms apart.
- Refusal: a failed action explains itself: "Needs a key", with a sound that isn't harsh.
- One thing at a time: queue simultaneous messages by importance. Pause the less important ones during danger.
Keep: mysteries that are meant to be mysteries. Unclear rules are not mystery.
Done when: at 5 random pauses, testers answer all three questions correctly.
```

## "The text is hard to read"
*Also: "the font is too small", "I can't read the UI on TV"*

**Could mean** size, contrast, typeface, line length, or too little time on screen.

**Check first:** view it on the smallest supported screen, or from the sofa.

**Better prompt**
```text
Aim: text that is read without being noticed.
Change:
- Minimum size at 1080p: [26 px on console, 18 px on PC]. Scale up to 200% without cutting anything off.
- Contrast at least 4.5:1 against the worst background it appears on. Over gameplay, add a solid or strongly dimmed panel, not only a shadow.
- Typeface: plain and open for anything longer than a title. Decorative faces for names and headings only.
- Lines of [40-60] characters, line height 1.3-1.5, left-aligned. No long passages in capitals.
- Time: player advances text themselves. If timed, at least 1 s per 12-15 characters.
- Room for translation: allow 35% more length.
- Pixel fonts at whole-number scales only, with a plain alternative.
Keep: the game's voice and the character of its headings.
Done when: every screen passes the contrast check, and it reads easily at 3 m on a TV or at arm's length on a phone.
```

## "Make it more accessible"
*Also: "add accessibility options"*

**Could mean** help with seeing, hearing, moving, thinking or remembering, or comfort.

**Check first:** which core action would shut someone out? Start there, not with a long options menu.

**Better prompt**
```text
Aim: more people can play this game, their way, with nothing taken away from anyone else.
First batch (most effect for the work):
- Controls: full remapping, hold-or-toggle for every held button, no compulsory button mashing.
- Sight: text size, high-contrast mode for player, enemies and pickups, nothing told by colour alone.
- Hearing: subtitles on by default, with speaker names and important sounds, plus separate volume sliders.
- Comfort: sliders for shake, flash, blur, field of view and camera bob. No more than 3 flashes a second.
- Challenge: separate settings for speed, timing windows and damage. Neutral wording, no lost rewards.
- Memory: current goal and controls at a button press, recap on return.
Offer these before the first scene, and allow changes at any time.
Keep: the default experience unchanged.
Done when: the core loop can be finished with sound off, in greyscale, and with one hand on remapped controls. Test each one.
```

## "The inventory is annoying"
*Also: "inventory management is a chore"*

**Could mean**
- **Friction**: too many steps for common actions.
- **Limits that don't matter**: tidying without deciding.
- **Hard to compare or find.**

**Check first:** count the presses for the 3 most common tasks. Then ask whether limited space creates interesting choices here. If not, remove the limit.

**Better prompt**
```text
Aim: the player thinks about what to bring, never about where to put it.
Change:
- Common tasks ([use potion, equip, sell junk]): 2 presses or fewer. Quick slots for the top 4.
- Sort automatically by type, with manual pins. New items marked until looked at.
- Compare: hovering shows the difference from what's equipped, better and worse by icon as well as colour.
- Stack, auto-collect materials, "mark as junk" and sell all.
- Limits: only on things worth choosing between ([4 weapons]). Materials and quest items take no space.
- Same positions and shortcuts in shops, chests and crafting.
Keep: any limit that creates planning. Say which and why.
Done when: common tasks take half the presses, and time in the inventory falls by [40%].
```

## "Make it work with a controller"
*Also: "add gamepad support"*

**Could mean** gameplay, menus, or both. Menus are what usually gets forgotten.

**Check first:** unplug the mouse and try to get from launch to quitting.

**Better prompt**
```text
Aim: it feels designed for the pad in your hands, not adapted to it.
Change:
- Gameplay: most-used actions on the triggers and face buttons, reachable without lifting the thumb from the camera stick.
- Sticks: radial dead zone 0.12-0.18, adjustable. Response curve and sensitivity options per axis.
- Aiming: slowdown near targets and slight pull while moving. Adjustable and can be turned off.
- Menus: full focus navigation, sensible first focus on every screen, shoulder buttons for tabs, repeat after 400 ms when held.
- Icons: match the connected device and switch instantly when input changes.
- Rumble: 3 strengths tied to importance, with a slider.
- Disconnecting pauses the game. Reconnecting resumes with the same player.
Keep: mouse and keyboard exactly as they are.
Done when: launch, play, change settings, save and quit all work with no keyboard or mouse connected.
```
