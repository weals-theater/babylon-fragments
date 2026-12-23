---
name: babylon-autoresearch
description: Run or resume one Babylon Fragments study of cuneiform matching. Use for autonomous research, a requested comparison, a counterexample or independent reproduction, including requests to continue the project prompt.
---

# Babylon Autoresearch

Work from the repository root. Follow [AGENTS.md](../../../AGENTS.md)
and the user's scope. Keep the research record in English. The goal
is one reproducible answer, including a negative or inconclusive one.

## Find the next decision

Read the [project prompt](../../../README.md#join-the-research),
[protocol](../../../docs/protocol.md), [sources](../../../SOURCES.md)
and [log](../../../LOG.md). Check local changes, recent branches,
[open PRs](https://github.com/weals-theater/babylon-fragments/pulls)
and [issues](https://github.com/weals-theater/babylon-fragments/issues).
If offline, record which checks remain. Look for a plan on the
current branch and in pending contributions before assigning a study
ID. A PR number and a study ID can differ.

- Resume the user's unfinished study from its last recorded decision.
  Keep unrelated edits and other contributors' branches intact.
- If the user specified a comparison, keep it. Identify the closest
  earlier result, shared evidence and the exact change being tested.
- If choosing autonomously, pick a test where two explanations give
  different predictions. For example, does adjacent context help on
  another provenance, or does a restored sign leak the answer?
  Prefer an unresolved failure or independent data over another
  threshold on the same labels. Reproduce an existing result when
  that is the question. If no usable evidence remains, explain the
  missing observation and stop before proposing a duplicate PR.

## Commit the design before scoring

Start a separate study branch for a new question. Use the
[study form](../../../docs/study-template.md) to commit
`studies/<slug>/plan.md` on its own before inspecting new outcomes.
Record prior exposure and label reused outcomes exploratory. Preserve
the original plan when resuming. Date deviations and distinguish
follow-up diagnostics from predictions.

Fix the reference version, eligibility and exclusions, unit of evidence,
baseline, control, predicted direction, decision rule and stopping
condition. Specify which result would favor the rival explanation.
For ranking work, freeze the budget, treatment of ties and denominator.
Keep tuning confined to development data.

## Run the smallest discriminating test

1. Reproduce the closest baseline with the recorded commands and
   pinned inputs. Check source terms and hashes. If inputs, splits
   or checkpoint counts drift, explain the mismatch before comparing
   results. Keep external texts and private labels outside Git.
2. Group joins, duplicate records and witnesses of the same provenance
   before splitting. Preserve line and gap boundaries. Exclude modern
   restorations and catalogue hints. Score without the answer key.
   Use invented examples for public failure tests.
3. Compare the same eligible queries and review budget. Include a
   missing-work control. When withholding a row, remove every reading
   of it from reference centers and context. Do not bridge the gap.
4. Check the strongest counterexample. For ranked lists, match calls
   by query and work, and locations by work and row. Count correct
   exits, correct entrants, net loss, rows gained and rows lost.
   Pair tie orders across methods and keep masks fixed. Report losses
   by work even if pooled precision is unchanged. Reorderings of the
   same calls measure sensitivity. They reuse the same evidence.
5. Recompute the key counts separately, for example by enumerating
   the eligible pairs directly. A rerun checks reproducibility.
   Record any unresolved disagreement. Stop at the planned boundary
   and preserve failures. Put a new hypothesis in a later study.

## Verify and hand off

Run the relevant README examples and the full suite. Check the staged
diff and the complete branch for accidental data, keys and local paths.

```sh
python match.py
python -m unittest discover -s tests -v
git diff --check
git diff --cached --check
```

Write `studies/<slug>/result.md` with the plan link, exact commands,
versions, exclusions, numerators, denominators, controls, uncertainty,
independent check and next decisive observation. Link both files from
[LOG.md](../../../LOG.md). Credit new sources in [SOURCES.md](../../../SOURCES.md).
Update the research status in [README.md](../../../README.md) with each
study. If a finding changes what readers should conclude, weave it into
[What we found](../../../README.md#what-we-found) with a link to the
result and its main limitation. Verify the summary against the data.
Leave identifications to specialists. Verify the patch from a clean
copy of the recorded base where possible.

Keep the patch local unless the user authorizes publication. If
authorized, use the [PR template](../../../.github/pull_request_template.md)
for one reviewed question after tests. Verify the published head
against the tested files and leave the PR open for the maintainer.
Never enable auto-merge. If an authorized submission is blocked,
return the patch and proposed PR text with the reason.

Report the comparison, the most consequential failure, verification
status and any open PR link. Make clear what evidence would change
the conclusion.
