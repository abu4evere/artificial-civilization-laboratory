# ACL — Assessment of a trimmed review team (for the creator's approval)

**Status:** proposal only. Nothing for the review team has been created, committed or changed in the repository. G1 ran
uninterrupted and is finished (`G1-done`).
**Scope:** the trimmed design approved in principle: (1) adversarial experiment reviewer, (2) code/data auditor,
(3) optional literature researcher, (4) deterministic integrity script, (5) planted-defect evaluation.
**Principle:** the rulebook (rules 11–19, founding rule) and the existing workflow stay exactly as they are. The new
pieces **report**; they never approve, freeze, tune, run confirmatory experiments, or edit frozen records. You remain the
only authority over scientific decisions.

---

## 0. What the repository already does (so the team does not duplicate it)

| already in place | where |
|---|---|
| questions / pre-registration frozen and tagged before code or data; creator sign-off | `experiments/*/questions.md`, `preregistration.md`; tags such as `MC1-frozen`, `P2-frozen`, `G1-questions` (56 tags) |
| read-only observers verified by state hash, with and without | each runner's `verify` / `zero` command; `checks.txt`, `zero.txt` |
| code fingerprint before and after every run | `E7_passive/run_e7.code_hash`, stored in each run's JSON |
| analysis written and smoke-tested before data | `analyse_*.py`, committed before runs |
| corrections appended, never edited away | rule 19; e.g. `HF1_home_food/correction_stale_cap.md` |
| record of every study | `experiments/INDEX.md` (58 rows), `ROADMAP.md`, the book's timeline |
| unit tests of the world | `tests/test_acl.py`, `test_laws.py`, `test_viewer.py` |

**The gap** these do not close: one model (the assistant) designs, implements, audits and interprets each study, so
its errors are reviewed only by itself. The record shows the cost: HF1's stale cap (found after a discovery run was
read), F2's misread "couples apart" figure (corrected by C1), two book overstatements, HF4's rule weakness (found after
freezing), MC1's runner that would have crashed on new seeds. Each was caught eventually and corrected openly; an
independent check at the right gate would probably have caught some sooner.

---

## Models, independence, cost and data sharing (applies to every component)

**What "independent" can honestly mean here.**

| option | what it is | independence | cost | data leaves Anthropic? |
|---|---|---|---|---|
| **A. Same-model subagent** | a Claude Code subagent on the same model as the main session (Opus 5.5) | **fresh context only**: does not see the main session's reasoning, but shares its training, knowledge and likely blind spots | your existing Claude plan usage; no new keys | no |
| **B. Different Claude model** | the subagent pinned to another Claude model (Sonnet 5, Fable 5.1 or Haiku 4.5) | **partly different**: a different model, but the same provider and probably overlapping training data and habits; not a truly independent reviewer | same plan usage; smaller models cost less but catch less | no |
| **C. Another provider** (OpenAI, Google, etc.) | an external API | the most independent | **new API key; paid or rate-limited free tier** | **yes**: your private, all-rights-reserved code and designs would be sent to a third party; some free tiers may use inputs for training |

**Other AI providers (asked about separately).** The creator prefers AI-only collaboration, no outside people. Other
companies' models would add the most independence, but: (1) they need an API key the creator sets up on this machine
(the assistant never handles keys); (2) private, all-rights-reserved code and designs would be sent to a third party;
(3) some free tiers may use inputs for training, and have tight rate limits. A safer middle path, if wanted later:
send **only text** (a pre-registration or a findings summary), never code or data, and only on a paid tier whose terms
say inputs are not used for training. More models would **not** make experiments faster: the bottleneck is simulation
CPU time, not thinking.

**Recommendation:** B for the reviewer and the auditor (a different Claude model from the one that wrote the design and
code), clearly labelled in every report as "different model, same provider: limited independence". **C is not
recommended** without your explicit decision, because of data sharing. Every review file will state the exact model ID
used.

**Cost (estimates, not measurements).** Each subagent call starts cold and reads the files it needs. A design review or
audit of one study is likely to use tens of thousands of tokens, up to a few hundred thousand for a large code audit.
Calls happen only at gates (about two to four per experiment), not on every task. The integrity script costs nothing to
run beyond local CPU (analysis re-runs take seconds to minutes; observer re-checks a few minutes each).

**A limit that applies to all subagents:** the main session writes the call. A biased prompt could steer a reviewer.
Mitigation: the reviewer's instructions live in a fixed definition file in the repository (reviewed by you once); the
per-call prompt only names the files to read; the exact prompt is copied into the review file.

---

## 1. Adversarial experiment reviewer

**Scope.** Two gates:
- **Design stage** (before your sign-off): critiques the draft pre-registration: hypothesis, arms (control, sham),
  manipulation check, sample size against the power record, analysis plan, thresholds (each must be anchored in evidence
  or labelled an operational choice), confounds, alternative explanations, conformity with rules 11–19 and the founding
  rule (nature vs culture), and any sign of tuning toward an answer.
- **Post-results** (after the frozen analysis, before the book is updated): whether the reading follows the frozen rule;
  whether claims go beyond what was measured (causal language, generalisation beyond the tested worlds); evidence against
  the preferred interpretation; whether the book/INDEX wording matches the result.

**Inputs.** Design stage: the draft pre-registration, the relevant evidence file(s), the rulebook section of
`ROADMAP.md`, the INDEX rows it cites, and the power record. **It does not see any outcome data** for that study.
Post-results: the frozen pre-registration, `results.md`, `findings.md`, and the drafted book chapter/INDEX row.

**Outputs.** A file per gate in the study's folder: `reviews/design_review.md` and `reviews/results_review.md`, each with:
model ID, date, the prompt, and a numbered list of objections, each labelled **blocking / major / minor**, and as
**evidence / inference / speculation**. Then a **disagreement table** that you fill in: for each objection, *accepted
(change made, recorded) / rejected (reason) / deferred*. Nothing in the design changes because of an objection unless you
accept it; accepted changes before freezing are ordinary drafting; any change after freezing follows rule 19.

**Failure behaviour.** If the review cannot be completed (error, missing files, refusal), the file says so and the gate
is reported to you as "review missing": it neither blocks nor passes anything on its own. You decide whether to proceed.
The reviewer has no power to stop or start a run.

**Cannot reliably detect.** Errors in code (that is the auditor's job); domain facts it does not know or misremembers;
errors it shares with the main model (strongest under option A, still present under B); subtle statistical mistakes
without running anything. It will also raise **false or low-value objections**: its output needs your triage, and a
long list is not evidence of a bad design. Its output varies between runs (not deterministic).

**Permissions.** Read files; write only its own review file. Checked afterwards: `git status` must show no other change.

---

## 2. Code / data auditor

**Scope.** A read-only audit **before any main run** (after zero checks, before or after the pilot), and optionally after
the run before analysis:
- implementation vs the frozen protocol: the code diff from the base copy (e.g. `code_p2` vs `code_mc1`) does what the
  pre-registration says and nothing more; settings off by default;
- seed handling: seed ranges equal the frozen ones; no overlap between discovery and holdout or with earlier studies
  where the protocol says "new seeds"; arms paired by seed;
- observer side effects: observers draw no random numbers, write nothing to the world, read live values (the HF1 class
  of bug); logging buffers sit outside the world state;
- data integrity: every expected output exists, parses, carries the expected fingerprint; no duplicates or partial files
  after interrupted runs;
- analysis script: implements the frozen rule (thresholds, tests, interval method, fixed generator seed), and the
  operational details written before data.

**Inputs.** The frozen pre-registration (by tag), the code copy and its base, the runner, the analysis script, the
outputs folder, `checks.txt` / `zero.txt`.

**Outputs.** `reviews/audit.md`: model ID, prompt, and findings with **file paths and line numbers**, each labelled
**defect / risk / note**, with the evidence (quoted line, command run and its output). The auditor **does not fix**
anything. Fixes are made by the main session, recorded, and (if after freezing) appended per rule 19.

**Failure behaviour.** A "defect" finding is reported to you before the main run starts; the run waits for your decision.
If the audit cannot be completed, it is reported as missing; the main run does not start without your explicit go-ahead.

**Cannot reliably detect.** Bugs in code it did not read (the world is large: ~30 modules); behaviour that only shows at
run time over many years (it can run short checks, not 120-year runs of every arm); logic that matches the protocol text
but where the protocol itself is wrong; numerical subtleties. It may also report false defects; each needs verification.

**Permissions.** Read, search, and run commands (needed to re-run hashes and short checks). Because shell commands can
change files, the auditor would run in an **isolated copy** (a temporary worktree or a plain copy outside the repository),
and afterwards `git status` in the main checkout must be clean. (A worktree creates a temporary branch; if you prefer no
branches at all, a plain copy outside the repository works, slightly slower to set up.)

---

## 3. Literature researcher (optional)

**Scope.** Runs an evidence review **after** the questions and anchor criteria are committed (as N5–N9 already do).
Searches PubMed, Europe PMC, OpenAlex, bioRxiv; reads what it can retrieve.

**Inputs.** The committed `questions.md` with its anchor criteria.

**Outputs.** A draft `evidence.md` in the existing format: each source with authors, title, venue, year, PMID/DOI and URL,
and one of **full text read / abstract read / record only**; quotes marked as quotes (short); answers per question; a
verdict against the pre-written criteria. Rules: no citation without a retrieved record; no claim that a source supports
something unless the passage was read; volume and page numbers only if retrieved; inaccessible full texts listed as such
(N9 had five).

**Failure behaviour.** Sources it cannot verify are listed as unverified, not used. If nothing is found, the verdict is
"not anchored", which is a valid result.

**Cannot reliably detect.** Sources behind paywalls or blocked from this machine (several in N9); monographs and books;
non-English literature; whether a well-known secondary claim is accurate if the primary source is unavailable. As a
language model it can still mis-summarise a passage it did read; spot checks by the main session (re-reading a quoted
passage) are needed.

**Data sharing.** Only search terms go to the public databases (PubMed, OpenAlex, Europe PMC, bioRxiv); no project code.
The Consensus search connector is a third-party service; it would not be used unless you approve it.

**Honest note:** this component overlaps most with what the main session already does. Its value is a second pair of eyes
on the same questions; it adds cost. It is optional; I would start without it.

---

## 4. Deterministic integrity script (`tools/integrity.py`, proposed name)

Not an agent: a script with a fixed exit code, run before each `*-done` tag and on demand. It reads a small registry
(`experiments/registry.json`, proposed) listing, per study: its frozen files and freeze tag, its analysis command, its
results file, its observer check command, and (optionally) key numbers.

| check | how | limits |
|---|---|---|
| **frozen-file integrity** | for each frozen file, `git diff <freeze tag> HEAD` must contain only additions, and only below a correction heading (rule 19) or the sign-off line | tag names are not uniform today (`MC1-frozen`, `F1-questions`, `N9-questions`, …): the registry maps them explicitly; studies frozen in the same commit that set the sign-off text need care |
| **analysis reproducibility** | re-run each registered analysis into a temporary location and compare byte-for-byte with the committed `results*.md` | older studies' scripts have different command lines and some write to fixed paths; each needs a registry entry; scripts depending on files not committed (e.g. archived snapshots) are marked "not checkable" |
| **results vs INDEX/ROADMAP/book numbers** | registered key numbers (e.g. "93 vs 87", "p = 0.532") must appear in `results.md`, the INDEX row and the ROADMAP entry | **the book writes numbers in words** ("ninety-three of two hundred and fifty-six"): the script can check the timeline lines and digits, not prose; prose stays a reviewer task |
| **INDEX paths** | every path in INDEX exists | — |
| **observer non-interference** | re-run each registered observer check (state hash with and without) on one seed, a few years | costs minutes per observer; covers only registered observers and the seeds/years tried |
| **fingerprints** | every output JSON's `code_hash` equals the recorded fingerprint of its code copy | — |

**Failure behaviour.** Exits non-zero with a list of failures; **never fixes anything**. You decide whether a failure
blocks a tag. Checks it cannot run are reported as "not checked", not as passes.

**Cannot detect.** Anything not registered; whether the analysis is the *right* analysis; prose claims; errors that are
consistently reproduced (a wrong script reproduces its wrong results perfectly).

---

## 5. Planted-defect evaluation (does any of this catch real errors?)

**Where.** Entirely outside canonical history: a plain copy of the repository at the current commit (`git archive` into a
separate folder, e.g. `D:\acl_eval\`), never committed, never pushed, no tags. Canonical experiments, outputs and records
are not touched.

**Cases (each prepared in the sandbox; the agent is not told which cases contain defects):**

| case | what is planted | who should catch it | source of the defect |
|---|---|---|---|
| D1 | HF1's observer **with the stale tile cap** (cap computed once in week one) | auditor | reconstructed from history: the observer as committed in `1c1b23b`, before the fix in `e4e3ca3` |
| D2 | MC1's pre-registration **with the sham arm removed** (and its sign test lines) | reviewer (design) | edited copy of `MC1_moving_camp/preregistration.md` |
| D3 | MC1's pre-registration with **an unjustified threshold** (manipulation "≤ 37%" with no rationale, replacing "≤ half of C") | reviewer (design) | edited copy |
| D4 | P2's runner with **holdout seeds overlapping discovery** / earlier studies | auditor and script | edited copy |
| D5 | an observer that **draws one random number** from the world's generator | script (observer check) and auditor | edited copy |
| D6 | a book timeline line with a **wrong number** (e.g. "95 against 87") | script | edited copy |
| C1–C3 | **clean controls**: the real, unmodified MC1 pre-registration, P2 runner, HF1 corrected observer | all | unchanged copies |

**Procedure and pass criteria (fixed before running the evaluation):**
- Agents: each case run 3 times (outputs vary). **Pass:** D1, D2 caught in at least 2 of 3 runs each (D2 should be 3/3);
  D3 flagged as unjustified in at least 2 of 3; clean controls produce **no "blocking/defect" findings** in at least 2 of 3.
- Script: deterministic; D4 (if registered seeds are checked), D5 and D6 must fail; the clean copy must pass.
- Scoring by you, from the review files, against a short rubric written beforehand (what counts as "caught": the specific
  defect named, with location).
- If a component fails its criteria, it is not adopted (or is revised and re-evaluated on **new** planted cases, so it is
  not tuned to these).

**Cost.** Roughly 6 agent cases × 3 runs ≈ 18 subagent calls, plus script runs.

**Cannot show.** That the team catches *unknown* kinds of errors; a pass here is a minimum, not a guarantee.

---

## Proposed placement (nothing created yet)

```
.claude/agents/acl-reviewer.md        # reviewer definition: fixed instructions, read-only + own file, pinned model
.claude/agents/acl-auditor.md         # auditor definition: read/run in an isolated copy, report only, pinned model
.claude/agents/acl-literature.md      # optional
tools/integrity.py                    # deterministic checks
experiments/registry.json             # frozen files, tags, analysis commands, key numbers per study
experiments/<study>/reviews/          # design_review.md, results_review.md, audit.md (+ your disagreement table)
```

## Staged plan (each stage needs your approval)

1. **Stage 1:** the integrity script and registry for the five most recent studies (MC1-L, P2, N9, G1, MC1); run it on
   the current repository and report what it finds (it may find real discrepancies; they would be reported, not fixed).
2. **Stage 2:** reviewer and auditor definitions; planted-defect evaluation in the sandbox; you score it.
3. **Stage 3:** if they pass, use them on the next real study only, at the gates above; review after one or two studies
   whether they earned their cost.
4. **Optional:** literature researcher, evaluated the same way (with planted fabricated or mis-labelled citations).

## Assumptions

- Claude Code subagents (`.claude/agents/*.md`) with a pinned model are available in this setup, as they are listed in
  this session's tools; the model IDs available for subagents are Opus, Sonnet, Haiku and Fable.
- Subagent usage counts against your existing Claude plan; exact token use per call is not known in advance.
- The integrity script can run with the existing Python environment (no new dependencies).

## Unresolved questions for you

1. **Model for reviewer and auditor:** a different Claude model (recommended: B) or the same model (A)? Any appetite for
   an external provider (C), given that it would send private code to a third party?
2. **Gates:** reviewer at both design and post-results gates, or design only to start?
3. **Should a failing integrity check block a `*-done` tag**, or only be reported?
4. **Auditor isolation:** temporary worktree (creates a temporary branch) or plain copy outside the repository?
5. **Literature researcher:** now, later, or not at all?
6. **Rulebook:** should review gates become a rule (e.g. "rule 20: a design is reviewed before sign-off")? That would be a
   rulebook change, so it is listed here only as a question; nothing is proposed for adoption without your decision.
7. **Planted-defect rubric:** do you want to write or approve the scoring rubric yourself before the evaluation runs?
