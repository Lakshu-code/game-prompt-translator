# Sources

What this skill draws on, and how far to trust the numbers.

## How to treat the numbers

Values in the prompts are starting points from common practice. Only the ones listed below come directly from a source. Frame counts, percentages and timings vary by genre, camera, scale and taste, so tune them in the game.

## Pages read for this skill

**Turning vague words into causes**
- [Collecting Feedback on Your Game Feel and Controls](https://bugnet.io/blog/collecting-feedback-on-your-game-feel-and-controls), Bugnet. Maps sensations ("floaty", "mushy") to mechanisms, and advises measuring before tuning, one factor at a time. Source of the "check first" step.
- [Demystifying Misleading Game Feedback](https://www.wayline.io/blog/demystifying-misleading-game-feedback), Wayline. "Too hard" often turns out to mean unclear.
- [MDA framework](https://en.wikipedia.org/wiki/MDA_framework), Wikipedia. Eight kinds of fun, and why designers can only reach feelings through mechanics. The article also covers criticism of the list.

**Prompting**
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-4-best-practices), Anthropic. Be explicit, give context and reasons, define the output.
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), Anthropic. Why the library is split into files that load only when needed.
- [How to Prompt AI for Game Code That Works](https://www.abratabia.com/ai-coding-assistants/prompting-for-game-code.php), Abratabia. Name engine and version, use exact parameters and domain terms, say what to keep.
- [How to Vibe Code a Video Game](https://www.mindstudio.ai/blog/how-to-vibe-code-game-ai-prompts), MindStudio. Concrete references beat adjectives.
- [The Dumbest-Looking AI Prompt...](https://decrypt.co/374560/dumbest-ai-prompt-claude-beat-careful-game-design?amp=1), Decrypt. Evidence against over-specifying: a short prompt with an inspectable bar and a critic loop did very well. This is why broad quality requests here use a comparison loop instead of a longer checklist.

**Feel, animation, camera**
- [Celeste and Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html), Maddy Thorson. Coyote time, jump buffering, half gravity at the peak, corner correction.
- [Designing Game Feel: A Survey](https://ar5iv.labs.arxiv.org/html/2011.09201). Tuning, juicing and streamlining as separate jobs, from over 200 sources.
- [Game Feel: Input Buffering, Grace Windows, Hitstop and Juice](https://kindatechnical.com/game-development/input-buffering-coyote-time-and-game-feel.html), kindatechnical. Example values: 3 steps of hit stop, about 5 steps of coyote time.
- [Hitstop](https://critpoints.net/2017/05/17/hitstophitfreezehitlaghitpausehitshit/), CritPoints. Why freezing on contact sells a hit, and how it affects cancel windows.
- [6 Mistakes That'll Drain the Juice Out of Your Game](https://www.gamedeveloper.com/design/6-mistakes-that-ll-drain-the-juice-out-of-your-game), Game Developer.
- [The 12 Principles of Animation in Video Games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games), Game Developer. Short windups for players, long ones for enemies.
- [Scroll Back: The Theory and Practice of Cameras in Side-Scrollers](https://icewyrmgames.github.io/research/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers), Itay Keren.

**Visuals**
- [Physically Based Rendering in Filament](https://google.github.io/filament/Filament.md.html), Google. Base colour ranges for non-metals (sRGB 50-240) and metals (170-255).
- [Physically Based Materials](https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine), Epic Games. Measured material values.
- [Finding a visual style for your game](https://unity.com/blog/game-art-styles-guide), Unity. Consistency beats detail.

**Combat, AI, levels, horror**
- [7 Ways to Make Your AI Smarter](https://www.gamedeveloper.com/design/7-ways-to-make-your-ai-smarter), Game Developer. Spoken intentions, lifetime, robustness before cleverness.
- [Combat design](https://gamedesignskills.com/game-design/combat-design/), [boss design](https://gamedesignskills.com/game-design/game-boss-design/) and [game balance](https://gamedesignskills.com/game-design/game-balance/), Game Design Skills.
- [Level design basics](https://unity.com/blog/level-design-basics), Unity. Light, landmarks, leading lines, breadcrumbs, one new thing at a time.
- [The Balancing Act of Tension in Horror Game Design](https://www.gamedeveloper.com/design/the-balancing-act-of-tension-in-horror-game-design), Game Developer. Build-up needs release.
- [Designing a balanced in-game economy](https://unity.com/how-to/design-balanced-in-game-economy-guide-part-3), Unity. Sources and sinks.

**Accessibility and technical**
- [Xbox Accessibility Guideline 101: Text display](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101), Microsoft. 26 px on console and 18 px on PC at 1080p, scalable to 200%.
- [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/full-list/).
- [Client-Side Prediction and Server Reconciliation](https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html), Gabriel Gambetta.
- [Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/), Glenn Fiedler.

## From general knowledge, not from the pages above

Contrast of 4.5:1 and the three-flashes limit (WCAG), 44 pt and 48 dp touch targets (Apple and Google guidance), loudness targets of -24 and -18 LUFS (Sony's ASWG recommendation), and the jump formulas (standard projectile motion). Check the current originals if you need to comply with them formally.
