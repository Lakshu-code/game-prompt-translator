# Game Prompt Translator

A Claude skill that turns "make it more realistic" into something Claude can actually build.

![Animated illustration. The request "make it more realistic" on a pixel-art farm. The usual guess adds bloom, a brown filter and a lens flare. The skill reads the game first, so it rains and the hens run in, the soil gets wet and the crops grow, and at night the lamps come on. The pixel art stays the same.](assets/demo.webp)

<sub>An illustration of one phrase on one kind of game, not a screen recording.</sub>

Game developers describe problems by feeling: *floaty*, *flat*, *boring*, *not epic enough*. Claude then has to guess, and it usually guesses the most common meaning of the word rather than the right one for your game. This skill makes Claude look at your game first, work out what you mean, and write itself a detailed brief before it changes anything.

It covers **95 prompts** across graphics, controls, combat, levels, difficulty, UI, audio, story and production. It works with any engine.

## Before and after

You type:

> the jump feels floaty

The skill reads your project and turns that into:

> **Reading:** The jump rises and falls at the same rate, and drops presses that are a few frames early or late.
>
> **Aim:** A crisp, confident leap: quick off the ground, a brief hang at the peak, then a decisive drop.
>
> **Change:** In `player.gd`, keep the 5-tile jump height but reach the peak in 0.38 s. Fall gravity 1.8x. Half gravity near the peak while jump is held. Early release cuts upward speed to 40%. Add 0.10 s of coyote time and a 0.12 s jump buffer.
>
> **Keep:** Run speed and jump height. The jump covers about half a tile less ground, so check it against the widest gap.
>
> **Done when:** Tap and hold give clearly different heights, no fair-looking jump is refused, and every gap in level 1 can still be cleared.

Then Claude makes the change and tells you which value to tune first.

### The same words, different games

"Make it more realistic" means:

| Game | What the skill goes for |
|---|---|
| First-person horror | Physically plausible materials and light with a visible source |
| Cosy pixel-art farm | Seasons, routines and crops that respond to weather, with the pixel art left alone |
| Arcade racer | Weight transfer and tyres that let go gradually, without becoming a simulator |
| Story game | Characters who notice, remember and have somewhere to be |

## Install

**Claude Code, as a plugin**

```
/plugin marketplace add Lakshu-code/game-prompt-translator
/plugin install game-prompt-translator@game-prompt-translator
```

**Claude Code, as a personal skill**

```bash
git clone https://github.com/Lakshu-code/game-prompt-translator.git
mkdir -p ~/.claude/skills
cp -r game-prompt-translator/skills/game-prompt-translator ~/.claude/skills/
```

**Claude apps:** zip the `skills/game-prompt-translator` folder and upload it where you manage your skills.

## Use

Talk about your game the way you already do. The skill is written to start by itself on requests like:

- "make the enemies smarter"
- "it looks flat"
- "players keep getting lost in level 2"

To get only the improved prompt, for pasting somewhere else, ask for it: "give me a better prompt for *make it scary*, it's a first-person game in Unreal".

You get better results if Claude can see the game. A short README or `CLAUDE.md` with the genre, engine, art style and intended feeling helps a lot.

## Every phrase it covers

<!-- phrases:start -->
**[Animation and effects](skills/game-prompt-translator/references/animation-and-effects.md)** (6)  
"Make the animations smoother" · "The animations look stiff" / "Robotic" · "Make the explosions better" / "Bigger explosions" · "Make the magic look cool" / "Cooler abilities" · "Add particles" / "Add more effects" · "Make deaths more satisfying"

**[Audio and story](skills/game-prompt-translator/references/audio-and-story.md)** (8)  
"Make it sound better" / "Better sound effects" · "The sounds are repetitive" · "Make the music better" / "Add epic music" · "Write a better story" · "Make the dialogue more natural" · "Make the characters more interesting" · "Make choices matter" · "Make it more emotional"

**[Combat and AI](skills/game-prompt-translator/references/combat-and-ai.md)** (11)  
"Make the combat better" / "Make combat fun" · "Make the hits feel powerful" / "Hits have no impact" · "Make the guns feel better" / "Better gunplay" · "Make the enemies smarter" · "Add more enemy variety" · "The enemies are unfair" / "It feels cheap" · "Make a better boss fight" · "Make it more epic" · "Make it more intense" · "Make the stealth better" · "Make the NPCs more realistic"

**[Feel and controls](skills/game-prompt-translator/references/feel-and-controls.md)** (11)  
"Make the controls feel better" · "It feels floaty" · "It feels unresponsive" / "The controls are laggy" · "Make the movement smoother" · "Make it faster" / "Give it a sense of speed" · "Make it feel heavier" / "It needs more weight" · "Add juice" / "Make it juicy" · "Make it more satisfying" · "Fix the camera" / "Better camera" · "The driving feels wrong" / "Better car physics" · "Make it more immersive"

**[Interface and onboarding](skills/game-prompt-translator/references/interface-and-onboarding.md)** (9)  
"Make the UI look better" · "The HUD is cluttered" / "Clean up the screen" · "Make the menus look professional" · "Make a better tutorial" / "Add a tutorial" · "Players don't understand what's happening" · "The text is hard to read" · "Make it more accessible" · "The inventory is annoying" · "Make it work with a controller"

**[Production](skills/game-prompt-translator/references/production.md)** (9)  
"Optimise it" / "Make it run faster" · "Make it work on mobile" · "Add multiplayer" · "Polish it" · "Fix the bugs" / "It's broken" · "Make the physics better" / "More realistic physics" · "Make me a game like [X]" · "Finish the game" / "Get it ready for release" · "Clean up the code" / "Make the code better"

**[Systems and balance](skills/game-prompt-translator/references/systems-and-balance.md)** (15)  
"Make it fun" / "Make it more fun" · "It's boring" / "It gets repetitive" · "It's too hard" · "It's too easy" / "Make it harder" · "Make it addictive" · "Balance the game" / "Is this balanced?" · "Better progression" / "Leveling up feels pointless" · "Make it more replayable" · "Add more depth" · "The pacing is off" / "It's too slow" · "The economy is broken" · "Make the loot better" / "Make rewards exciting" · "Add more content" · "Make it more unique" / "Make it stand out" · "Add [crafting / a skill tree / survival / fishing]"

**[Visuals](skills/game-prompt-translator/references/visuals.md)** (14)  
"Make it more realistic" · "Make it look better" / "Better graphics" · "Make it look AAA" / "Next-gen graphics" · "It looks flat" · "It looks generic" / "It looks AI-made" · "Better lighting" · "Make it more cinematic" · "Make it more colourful" / "More vibrant" · "Make it darker" / "Make it gritty" · "Make it cuter" / "Make it cosy" · "Make it look retro" · "The art doesn't match" / "Make the style consistent" · "Better textures" / "Better materials" · "Make the character look cooler"

**[Worlds and levels](skills/game-prompt-translator/references/worlds-and-levels.md)** (12)  
"Make the world feel alive" · "It feels empty" · "Make the level more interesting" · "Make the map bigger" · "Players get lost" / "Players don't know where to go" · "Make it scary" / "Make it scarier" · "Make it more atmospheric" · "The open world is boring" / "Make exploring fun" · "The random levels all feel the same" · "Make better puzzles" · "Make the environment look more natural" · "Tell the story through the environment"
<!-- phrases:end -->

Anything else goes through a general method in [SKILL.md](skills/game-prompt-translator/SKILL.md).

## How it works

Each entry has four parts:

1. **Could mean:** the different things people mean by the phrase, with clues for telling them apart.
2. **Check first:** what to look at or measure, because the complaint often has a different cause.
3. **Better prompt:** a detailed template with an aim, specific changes, what to protect, and `[slots]` filled from your game.
4. **Done when:** how to tell that it worked.

The wording is rich on purpose, but each term points to something Claude can build. "Rim light" and "coyote time" change the result. "Stunning" and "next-gen" don't, so they are left out.

The numbers are starting points to tune. [sources.md](skills/game-prompt-translator/references/sources.md) lists what the advice is based on.

## Contributing

Add an entry to the matching file in `skills/game-prompt-translator/references/`, using the same four parts. Then run:

```bash
python3 scripts/check.py --write
```

It checks the format and updates the phrase list above. Test cases are in `skills/game-prompt-translator/evals/`.

## License

[MIT](LICENSE)

This is an unofficial, community-made project. It isn't affiliated with or endorsed by Anthropic. Claude, and the engines and other products named here, are trademarks of their owners.
