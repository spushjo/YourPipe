# Step 5: build from the pilot and see what it is worth

Branch: `spike/pilot-trial` from `origin/main`. This code is thrown away and never merged.

You are an engineer who joined today. Build the app that the pilot specification describes. Start at `docs/spec/README.md` and read what the map marks as new, what that links to, `docs/design/` and `docs/adr/`. Leave the research method, these prompts, the history of the repository and the parts of the spec that are not marked as new unread until the app is finished. Otherwise you would fill holes in the text from what you happen to know, and the trial would hide them.

Be ambitious about the journey and strict about everything else: the whole way from file to sent journal and correction has to work in the browser, with the real sample files, and look like the approved screens. No sign-up, payment, deployment or second organisation. A simple test setup is enough.

While you build, keep `docs/research/trial-notes.md`. Each time the text does not tell you something, write down what you were missing, what you chose and why, and go on. Don't ask, and don't improve the spec on the way: the list is what this session is for.

## Check it as its user

1. Compare the app's figures for both journals with `tools/reference/expected/`, by script, and show the output.
2. Go through both journeys in the browser as the keeper, using only what the pages say. Write down where you hesitated.
3. Do what real people do: the same file twice, a file of another meter, a file with a broken line, a typed day that a file later contradicts, the page left while a period is closing.
4. Give the owner the command that starts it, the sample file to drop in, and three things to try. Ask what annoyed them, and add the answers to the notes.

## Judge the text, not the app

Now read `docs/prompts/spec-rebuild/brief.md`, and sort the notes:

- **Harm:** the guess was wrong, or could have been, in something fixed. The spec needs a rule.
- **Poor:** the page works and is no good for its job. The goal, the measure or the research was too weak. Say which.
- **Fine:** the guess was as good as any. The spec stays as it is. Expect most to be here.
- **Unused:** what stood in the text and never changed what you did. Propose to remove it.

Then answer plainly, in ten lines at the head of the notes: can the rest be written this way? What has to change in the method first?

Push the spike. Then open a pull request from `spec/pilot-after-trial` with the notes and only those changes to the pilot that a note under "Harm", "Poor" or "Unused" calls for. A change of the method goes into its Handover, under "Rule proposals".
