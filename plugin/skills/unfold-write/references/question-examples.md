# Example questions

<!-- Unfold, 2026-11-30. Fixed examples for the writer skill's questions (references/questions.md, "Write the questions an idea answers"). After Promptagator (Dai et al., ICLR 2023), which steers its question writer with 8 examples. Do not change them for each run; a change is a new version of this file. -->

Read these before you write the questions for an idea. They come from three ideas in the author's knowledge map that are not in the sample bank. Each question is labelled with its kind. Each is written by someone in the middle of a task who needs the idea but does not know its name. In each idea, at least 6 questions use none of the title's words.

## Small PRs

**Use when:** splitting work into changes for review, or writing a change's first line. A change does one thing, works alone with its tests, is small enough to follow in one sitting, and its first line says what changed.

- **Name:** What makes a small PR?
- **Task:** I have a feature that touches twenty files; how do I split it so a reviewer can follow it?
- **Problem:** My pull request has waited a week in review and nobody can follow it; what went wrong?
- **Doubt or decision:** Should I put the clean-up and the new feature in the same change?
- **Other words:** How big should a changelist or a merge request be?
- **Comparison:** One big change or a chain of little ones: which gets reviewed and merged sooner?
- **Task:** What goes in the first line of a change description, and what goes in the body?
- **Doubt or decision:** Don't the CI tests rerun after every merge if I send many changes?
- **Task:** How do I line up several changes so each is tested once against the latest main?

## Front door

**Use when:** deciding what other code may call in a module, or what to keep private. Others use a part only through one small door; everything else stays inside, so the inside can change freely.

- **Name:** What is a front door in module design?
- **Task:** Other code needs one answer from my module; how much of it should they be able to call?
- **Problem:** I can't change my module's internals because other parts reach into them; how do I stop that?
- **Doubt or decision:** Should I expose this helper function to other modules or keep it private?
- **Other words:** What is information hiding, or a deep module?
- **Comparison:** What is the difference between a deep module and a shallow one?
- **Task:** Which decisions should a module hide from the code that uses it?
- **Doubt or decision:** Why should a module's public interface stay small when callers keep asking for more?

## Boiled frog

**Use when:** a problem may grow slowly with no moment that raises an alarm. Watch the slow numbers on purpose, because by the time you notice, the problem is big and expensive.

- **Name:** What is the boiled frog problem in software?
- **Task:** Which numbers should I watch each week so that a slow problem doesn't surprise us?
- **Problem:** Our tool quietly stopped working weeks ago and nothing warned us; how do we catch that next time?
- **Doubt or decision:** Our guard reports zero blocks every day; is that good news or a sign that it is broken?
- **Other words:** How do we spot slow decay, creeping growth or gradual drift before it gets expensive?
- **Comparison:** Which is harder to catch, a sudden failure or a slow one?
- **Problem:** Why did no single moment warn us before this grew so big?

## Not like this

- "What is a good practice for code?": generic; many ideas answer it equally.
- "Tell me about modules.": vague, and not a question someone asks in the middle of a task.
- "What is Ousterhout's 2018 rule number 4?": the idea does not answer it; never invent what the note does not say.
