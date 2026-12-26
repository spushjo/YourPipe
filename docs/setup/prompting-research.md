# How the prompts here were made

What Claude's own documentation recommends in December 2026, and where this kit uses it. Read on 26 December 2026, for Claude Opus 5.6 and Claude Code 2.1.358. Read it again when the model changes: advice for an older model is the most common fault in a prompt. Read `/release-notes` after an update of Claude Code, too. In 2.1.347, for example, `/code-review` stopped printing "Important", a word that a prompt here had told sessions to look for.

## What the documentation says, and what was done with it

| Advice | In this kit |
| --- | --- |
| Write for a capable newcomer who doesn't know your situation, and give the reason behind an instruction, because the model carries a reason over to cases you didn't list. [1] | Every stage opens with who depends on the result and what goes wrong if it is poor. Rules carry their reason. |
| Let Claude interview you, have it write down the result, and build from that in a new session. [2] | `/discover` asks, decisions and spec are files, `/feature` starts fresh from them. |
| Give Claude something to run that says pass or fail, and ask for the output as evidence. [2] | `make verify`, the reference numbers, and a record of the commit that passed. |
| Text guides, configuration enforces. A rule without exceptions belongs in a hook or a deny rule; keep those few. [2] | One hook for protected files, one for how a turn ends, a short deny list. Everything else is text. |
| Keep `CLAUDE.md` short and limited to what can't be found in the repository. Rules for one area go into `.claude/rules/`, procedures into skills. [2] | `CLAUDE.md` has under 40 lines and loads always. The rest loads when it is needed. |
| A skill with side effects should only start when a person types it. [2][3] | All seven stages are marked that way. |
| Have work reviewed by an agent that has not seen how it was made, and tell it what not to report, or it will always find something. [2] | Four reviewers get files, not explanations. Each may answer "nothing to report", and says when a finding counts. |
| Separate the agent that makes from the agent that judges, and turn "is it good?" into criteria that can be scored. [9] | The reviewers have fixed verdicts, and the design has eight scores with a pass mark. |
| Good examples steer more reliably than description. Use a few that resemble the real case. [1] | Each reviewer has a pair, one useful finding and one useless one. `/retro` adds real misses, which teach more than invented ones. |
| Choose effort by the kind of work: medium for clear tasks, higher where something is easily overlooked. The highest level tends to overthink ordinary work. [2][4] | Set in one file, `.claude/models.toml`, together with the model: per stage, per reviewer, and for features by risk. |
| A new session remembers nothing, so each one has to leave clear records for the next. [10] | Lasting knowledge goes into the documents, which every stage reads. The Handover of a pull request holds only what is unfinished. |
| Keep state that a program reads in a structured file, and use git as the history. [1] | The backlog is JSON with a schema; progress is the merged pull requests. |
| Before a run without you: it must know what done means, be able to check itself, be limited in what it may touch, have something that stops it, and hand its result to a person. [2] | The five parts of `tools/kit/night_run.py` and of `docs/setup/first-steps.md`, "The first night". |
| Opus 5.6 keeps visual work simple unless asked, and one plain sentence asking for better visuals helps. [4] | The last sentence of the design brief in `/screens`. |
| Opus 5.6 can stop to ask more often than necessary. Say when it may go on and when it must ask. [4] | "Settle it yourself" and "it is a blocker" are defined in every stage. |
| Give Claude Design your real design system, real content and existing components by name, and correct single elements with comments. [6][7] | `/screens` opens DTF itself, fills screens with rows from the sample files and names the components. |

## Old habits left out

Capital letters and "very important" to make a rule stick, "think hard" and "be thorough", reminders not to stop early, a description of the file tree in the guide, and a separate agent for every small task. The documentation lists all of these as no longer useful [2]. WTrain's prompts were already mostly free of them.

## Considered and not used

- **Dynamic workflows** [8], scripts that direct dozens of agents. They take no answers while they run, and here a person decides between stages. They will be the right tool for one thing: checking many customer journals at once. Then ask for it in a sentence: "use a workflow to run journal_check on every file in this folder and group what is new".
- **A separate agent for each role**, such as backend developer or tester. The documentation is clear that handing the same task to another agent does not improve the answer; only a fresh look at finished work does [2].
- **Agent teams.** Sessions in separate modules don't need to talk to each other. That is what the modules are for.

## Changing a prompt

1. Describe what went wrong, with the pull request where it happened.
2. Add it as a case in `.claude/evals/`: the situation, and what a good answer contains. Add a second case where the prompt should stay quiet.
3. Change the prompt. Run `make prompt-tests` before and after, and compare. It uses your plan. `ARMS=with-without` also runs each case without the kit, at twice the usage, to show whether a reviewer is worth having at all.
4. Keep the change if the score rises and the quiet case stays quiet. `/retro` does all of this for you.

If a prompt gets longer and the score does not move, take the addition out again.

## Sources

1. [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
2. [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
3. [Skills](https://code.claude.com/docs/en/skills), [subagents](https://code.claude.com/docs/en/sub-agents), [hooks](https://code.claude.com/docs/en/hooks), [running without a terminal](https://code.claude.com/docs/en/headless), [permission modes](https://code.claude.com/docs/en/permission-modes)
4. [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6). It is written for the API; the points used here are about the model's behaviour.
5. [Customize Code Review](https://code.claude.com/docs/en/code-review-customize), [testing reviews with /eval-builder](https://code.claude.com/docs/en/eval-builder)
6. [Get started with Claude Design](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)
7. [Artifacts and /design in Claude Code](https://code.claude.com/docs/en/artifacts)
8. [Dynamic workflows](https://code.claude.com/docs/en/workflows)
9. [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)
10. [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
11. The release notes of 2.1.346 to 2.1.353, as they come with Claude Code (`/release-notes`), for what changed in runs without a terminal, `/code-review` and automatic mode

9 and 10 were read as search excerpts only, not in full.
