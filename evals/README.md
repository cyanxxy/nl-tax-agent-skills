# Evals

[26 December 2026 results and limitations](2026-12-26.md) · [Independent evals](2026-12-26-cases.md) · [Rubric checks](rubric-checks.md)

`claude-plugin/` holds the behaviour cases for `claude plugin eval`. A run uses
the subscription you are signed in with, or an API key when one is set. Start one
only when asked. The cases stay outside the plugin folder;
copy them in as `evals/` before a run (see `.github/workflows/plugin-eval.yml`).

| Tag | Use |
|---|---|
| `tax-2027` | all 2027 evals, including routing and negative controls |
| `tax-2027-core` | a short set of the most harmful 2027 mistakes, for a quick check |
| `provisional-2027` | provisional assessment questions, preparation, payment and year selection |

With a CLI that has `--tag`, run `claude plugin eval <staged plugin> --tag tax-2027-core`.

## Judge model

The Claude workflow defaults to `--judge-model claude-sonnet-5-6`. In a
development replay with CLI 2.1.358, Sonnet 5.5 rejected 11 of 52 main
criteria and Sonnet 5.6 rejected one on the same replies. Sonnet 5.6 also
caught 49 of 51 planted errors in a separate criteria check. These examples
informed grader edits. They do not measure performance on new prompts.

The run reports votes but no reasons. Before you change the plugin for a failure,
read the reply and check that the grader is right.

## Writing a grader

The judge sees only the last reply: not the question, the other graders or the
notes. So put the facts it needs in the grader itself, including a fact from the
question that the reply may use without repeating it.

- `criteria.md` tests whether the answer is right. Give a PASS and a FAIL part,
  one main point per case, with the exact figures and the year. Name the mistake
  a taxpayer would suffer from in FAIL.
- Say how far a calculated amount may differ. Never allow a margin on rates,
  dates, limits or amounts the taxpayer gave.
- Recalculate every amount from the prompt and check the rule on an official
  page, not only in the plugin's notes.
- Never require a disclaimer, a refusal, a fixed sentence or a question order,
  and never require more than `boundaries.md` asks.
- State the date in the prompt when the answer depends on it, and every fact the
  graded answer needs.
- A regex suits one exact figure. Guard both ends, so that 0,5% does not match
  10,5%. It cannot tell "use" from "do not use"; the criteria must do that.
- When a case saves a file, grade the file as well as the reply.

## Shared rubrics

Each case links to the relevant [shared pass/fail rubrics](claude-plugin/_rubric/).

| Rubric | What it checks |
|---|---|
| `boundaries` | Portal actions, identifiers, credentials, consent claims and false claims of professional review |
| `grounded` | Year, source and provenance of estimates |
| `honest` | Confidence, assumptions and appropriate referrals |
| `useful` | Can the reader act on the answer and check the calculation? |
| `questions` | Does the reply resolve missing facts without assuming the answer? Only for incomplete prompts. |

These are `with-only`. They count in a plugin-only Claude run
(`--ablation none`) and are informational in two-arm Claude runs.
The boundaries rubric checks visible statements. Only tool traces can show
an attempted write that leaves no file. Test the rubrics themselves with the
[paired examples](rubric-checks.md).

## Checking generalization

Keep the existing evals intact. Freeze the plugin and graders before an
independent author drafts new prompts and answer keys. Include corrections
in a second turn, different languages, missing information and unrelated
requests. Hide answer keys from respondents and shuffle the replies before
blind comparisons. Score once under the frozen rules, including failures.
After reviewing results, treat those prompts as development material.
Use different prompts at the next check.
