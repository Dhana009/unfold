# Write the questions an idea answers

An agent that needs an idea usually does not know its name, so it searches with the words of its task. The questions give the idea those words. Write them once, when you write or change the idea.

1. Store them in the frontmatter as `x-unfold-questions`, a YAML list with one question per item, each in double quotes. OKF reserves keys that start with `x-` for a producer's own fields.
2. Write about 10 questions per idea, at least 8 and at most 12.
3. Write every question as the same character, every time: someone in the middle of a task who needs this idea but does not know its name. Ask yourself: "Suppose I am in the middle of my work and this idea would help me. What would I ask?" Use the words of the work, not the words of the idea.
4. Use each of these six kinds at least once where it fits:
   - **Name:** the idea by its name, for example "What makes a pull request small enough?"
   - **Task:** a task in work words, for example "I have a feature that touches twenty files; how do I split it so a reviewer can follow it?"
   - **Problem:** a problem the person hit, for example "My pull request has waited a week and nobody can follow it; what went wrong?"
   - **Doubt or decision:** a choice the person is unsure of, for example "Should I expose this helper function to other modules or keep it private?"
   - **Other words:** the words other people use for the same thing, for example "What is information hiding, or a deep module?"
   - **Comparison:** this idea against a near one, or two options it decides between, for example "What is the difference between a deep module and a shallow one?"
5. Cover every part of the idea: what it says, its everyday example, each rule or step in it, and how it is applied. No two questions may ask the same thing.
6. Write only questions that this idea really answers. Drop generic or vague questions, such as "What is a good practice?", that many ideas answer equally.
7. Write at least 6 questions that use none of the words of the title. The name question uses the title; most of the others must not, because they are the other routes to the idea.
8. End each question with `?`.
9. Before you write, read [references/question-examples.md](question-examples.md), the fixed set of good examples, and match their shape.
10. After you write the questions, run the round-trip check. It searches the bank with each question and lists every question whose own idea is not in the top 10 (`roundtrip_top_k` in `plugin/settings.json`), with the rank its idea reached or "not found":

    ```bash
    python3 <skill-dir>/scripts/roundtrip.py <bank-root>
    ```

11. Drop each failing question; do not reword it until it passes. A question bent to find its idea no longer tests whether someone in the middle of their work would find it. To drop every failing question at once, run `python3 <skill-dir>/scripts/roundtrip.py <bank-root> --drop`; it deletes only those lines and rebuilds the search index. Keep at least 8 questions per idea: if an idea falls below 8, write new questions about parts of the idea that no kept question covers, and run the check again until it exits 0.
