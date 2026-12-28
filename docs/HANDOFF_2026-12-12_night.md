# Full handoff for the next Claude account, 12 December 2026 (night)

The creator is switching Claude accounts. This file is complete on its own: read `CLAUDE.md` first (the rules), then
this, then the tail of `WORKLOG.md` and the creator's inbox `notes/for_claude.md`. The day's earlier handoff
(`HANDOFF_2026-12-12.md`) and the ones before it are history; this one supersedes them for "where things are now".

## 0. In one minute
- **The brain line is the main work** (Mind Lab, `D:\mindlab\brain_v2`). ACL's world stays frozen at nature v17.
- **Big news today: V2-17 worked.** With a slow memory of his own hunger that is felt *and hurts*, Bob fills up before
  a warned winter and survives it far more often (past both winters 0.44 of lives vs 0.05 untrained). First time Bob
  prepared for tomorrow. Final, blind recompute matches, tag `V217-done`.
- **V2-20 is RUNNING right now** on both clouds: does that ability hold up, untrained, in worlds it has not met
  (longer winters, three winters, scarcer food; a shorter warning reported separately)? Tests only, no training.
  Your first job: **finish V2-20** (section 2).
- The website is published with V2-17 (the creator's OK). Next website update needs their OK again.
- Cloud credits end about **19-20 Dec: download everything by about 15 Dec.** Never GitHub Actions.

## 1. How to work with the creator (from this session; all still in force)
- **"Bro you do not have to ask for permission just go ahead with everything"** (10 Dec, in CLAUDE.md). Choose the
  next step, do it, report it in a line. Exceptions that still need them: a new brain plan's sign-off (their yes on the
  frozen plan), publishing (website, social), money, credentials, deleting data, tuning nature.
- **Talk simply**: big picture first, short sentences, plain words. Technical detail stays in the files.
- **Reports by email** (Gmail connector), not Telegram. Only if they're away; in chat when they're here.
- **Their ideas go into the book notes automatically**, in their exact words:
  `drafts/book_rewrite/part2/notes_for_book_<date>.md` (local only, never commit). Today's: `..._2026-12-12.md`.
- **Council = GPT, Gemini, DeepSeek, Grok** via Claude in Chrome, round-table format (CLAUDE.md). **After switching
  accounts, the Chrome extension must be signed into the new Claude account by the creator**; ask them if the browser
  tools don't connect. Grok: "Fast" mode only (never buy). ChatGPT: insert text with JavaScript into
  `div.ProseMirror[contenteditable="true"]`, one paragraph, then click the send button.
- **Every time written in a record comes from `date`** (or git log, or a machine's log), never estimated.
- **Line endings:** repos are byte-for-byte. Never let Python `read_text`/`write_text` flip CRLF files; check with bytes.
- **Never write Windows paths inside Python strings with backslashes** (`D:\mindlab\brain_v2` became
  "mindlab<backspace>rain_v2" five times today; all repaired). Use forward slashes or the Edit tool.
- **Commits:** no "Claude" and no Co-Authored-By lines (the creator's rule overrides any tool reminder).
- **Launching on the clouds:** an ssh that starts a `setsid nohup` job can still hang the local shell. Wrap the launch in
  `timeout 40 ssh ...`, then check with a second ssh (`pgrep -fc "v220.py job"`). The remote jobs survive the timeout.

## 2. V2-20: finish it (the first job)
**Plan:** `D:\mindlab\brain_v2\V220\questions.md` (tag `V220-frozen`, commit bf1bde1a; the creator's sign-off: "before
you launched it write full handoff ... so first run it then write everything"). Round-table: `roundtable_v220_2026-12-12.md`
(all four "run with changes"; the changes are in the frozen plan).

**What it tests:** five saved brains (FROZEN = untrained BEST; RULE = FROZEN + a written "walk to food while warned"
rule; FREE = V2-15 plain learning; ANTIC2 = V2-17 felt hunger memory; ANTIC2R = V2-17 felt-and-hurts memory), 16 seeds,
50 new lives each, in LONG (winters 180), THREE (three winters), SPARSE (regrowth x1.5: R 200 -> 300), SHORT (100-step
warning) and SHORT-AO / SHORT-WO (its probes). **HOLDS = for ANTIC2R, P1 (onset energy vs FROZEN), P2 (onset energy vs
FREE) and P3 (survival past the last winter vs FROZEN) all have lower ends above 0 in LONG, THREE and SPARSE.**
Predictions (before data): LONG 80%, THREE 75%, SPARSE 60%, HOLDS 40%; SHORT fill-up 55%, SHORT anticipation 45%.

**Code (Mind Lab commit 55a6cb5f, before any data):** `v220.py` (imports V2-17's `v217`, which imports V2-15's `v215`;
conditions are set by patching `v215.SEASON["L"]`, `v215.AUT`, `v215.schedule`, `R3.regrowth`), `checks_v220.py` and
`checks_v220.log` (ALL PASS on the laptop: with world W's settings it reproduces saved V2-15 and V2-17 test rows exactly;
also ALL PASS on Oracle and Google), `analyse_v220.py` (frozen), `run_main.sh`, `jobs_oracle.txt` (54 jobs),
`jobs_google.txt` (26 jobs), `recompute_prompt.md` (written before data).

**Running (launched 12 Dec; Oracle about 22:13 EST, Google 22:27 EST by the clock):**
- Oracle `ubuntu@129.80.176.86`, 16 at once: ANTIC2 and ANTIC2R seeds 1-12, FROZEN/RULE/FREE seeds 1-10.
- Google `mindlab-cloud@35.221.60.73`, 8 at once: ANTIC2 and ANTIC2R seeds 13-16, FROZEN/RULE/FREE seeds 11-16.
- ssh key `~/.ssh/mindlab_cloud`; folder `~/mindlab/brain_v2/V220/output/` on each. One job = one arm and seed, all six
  conditions (300 lives). At 22:27 Oracle had written 2,673 lives in about 14 minutes; my rough guess (not a record)
  is that both finish around midnight to 1 am EST on 13 Dec.

**Steps to finish:**
1. Check: `ssh -i ~/.ssh/mindlab_cloud <host> 'tail -2 ~/mindlab/brain_v2/V220/output/jobs.log; grep -c FAILED
   ~/mindlab/brain_v2/V220/output/jobs.log'` until both end with "all finished" (Oracle 54 "done", Google 26).
   A failed job can be rerun with `bash run_main.sh ARM SEED` (files resume where they stopped).
2. Download both `output/test/` folders into `D:\mindlab\brain_v2\V220\output\test\` (the two machines hold different
   jobs, no clashes); keep each machine's `jobs.log` as `jobs_oracle.log` / `jobs_google.log`, and the `job_*.out`
   files. Expect 480 files x 50 lines (5 arms x 16 seeds x 6 conditions).
3. `cd D:\mindlab\brain_v2\V220 && python analyse_v220.py` -> `output/analysis.md`, `analysis.json`.
4. **Blind recompute:** a fresh subagent gets `recompute_prompt.md` **unchanged** (it must not see `analyse_v220.py` or
   the analysis files). Save its reply as `recompute_v220_blind.md`, its script as `recompute_v220_blind.py`, its
   printed output as `recompute_v220_blind_output.txt`. Compare the primary numbers; any mismatch -> find the cause
   and append it before findings are final.
5. `findings.md` (as V2-17's: question, answer in one line, the primary table per condition, HOLDS, predictions scored,
   secondaries, what it means, limits: zero-shot transfer of frozen brains, not the learner's robustness; machines
   Oracle and Google, both Linux). Commit outputs, tag `V220-done`, push.
6. Then: one dated line in `D:\acl\WORKLOG.md`; update `D:\mindlab\README.md`, `D:\mindlab\brain_v2_roadmap_draft.md`
   (append), `D:\acl\README.md` (the "building the mind" section), book Chapter 25 (local, see section 5); tell the
   creator simply (email if they are away). Website (`site/bob.html`) only after their OK.

## 3. The brain line so far (all in `D:\mindlab\brain_v2`, each with questions, findings, blind recompute, tags)
- Bob = **MoveVIN**: a tiny learned planner (learned passability + 30 rounds of value iteration over a remembered 15x15
  map; about 280 numbers), actor-critic, reflexes, bump lessons. BEST (V2-8) = the kept copies, seeds 1-16. Body
  levels in [0,1]: hunger s, fatigue f, curiosity c, season sense a (V2-15+). The numbers in his brain came from his
  own experience (learning), not from us; we write the body, the world and the learning rule.
- **V2-14:** plateau about 0.68 of the oracle. **V2-15 the tomorrow test:** winters after an autumn felt by a season
  sense; plain learning ate more everywhere, not because of the warning; the wall is credit over time. **V2-16:** a slow
  hunger memory felt as hunger: no effect (build faults). **V2-17:** the fixed memory (death = the worst hunger, slow
  traces, felt above its baseline); ANTIC2R (felt and hurts) YES on all four primaries (fill-up +28.6 vs FROZEN;
  signature vs U +0.094; past the last winter +0.387; beats plain learning +17.4); ANTIC2 (felt only) misses one
  (P2 +0.012). Cost: A5s -0.10 vs FROZEN (some home skill lost with reflexes off). The creator's question that led here:
  hunger should hurt ("For humans pain was the most valuable lesson to grow").
- **Drafts, not frozen:** `V218/questions_draft.md` (a body that must turn to pass a narrow gap; the creator's
  "squeeze through a small door" idea; human measure 1.3 shoulder widths, Warren and Whang 1987);
  `V219/questions_draft.md` (look-back credit, after Temporal Value Transport and RUDDER; a backup route).
- **Next options memo for the creator:** `D:\acl\docs\brain_next_options_2026-12-12.md` (A look back, B evolution,
  C a sense of time, D the turning body; updated after V2-17: test it harder (V2-20), then D, then toward ACL).
  "Preparing with no warning at all" was set aside by the council as its own later study, with a slow body rhythm.
- **Toward ACL:** `D:\acl\docs\acl_body_scoping_2026-12-12.md` (read-only scoping of an adapter that gives Bob an ACL
  body; stage S1 = one Bob among ACL's old minds). Nothing built; the world review choice is still the creator's.
- The creator's target (memory note): Bob Profile 60+/100, each of five abilities 10+.

## 4. Website and Google (done, published with the creator's OK)
- `D:\acl\site\make_site.py` builds `index.html`, `bob.html` (Bob's brain), `about.html` (the creator, every spelling
  of the name). Pushing `site/` to master publishes (Pages workflow). Last: commit ac07460a, V2-17 as a green
  "Bob prepared for tomorrow" card; green = can do, rust = not yet, slate blue = next; `style.css?v=39`.
- Search Console (the creator's account): indexing requested for home, bob.html, about.html; sitemap resubmitted.
- `gh` CLI is at `C:\Users\User\gh\bin\gh.exe`.

## 5. Book (local only; never commit or upload)
- `D:\acl\drafts\book_rewrite\one_book\04_part_four_and_epilogue.md`: Chapter 25 "The Road Keeps Moving" (curiosity,
  the ceiling, the plateau, the tomorrow test, the creator's pain question, V2-16's no, V2-17's yes; the creator's
  reflections "brain needs body and body needs world" and "the mission stays, the pathway keeps changing").
  Backup before the chapter: `...before_ch25.md`. Whole book: `The_World_That_Nobody_Wrote_one_volume_draft5.md`
  (joined from parts 01-04 with a blank line between; rebuild after edits). 10 [YOUR WORDS] gaps remain for the creator.
- Add V2-20's result to Chapter 25 when it is final (their words only where they said them).

## 6. People and outside
- **Dr. Odaelys Pollard** (the college's Director of Research) introduced the creator to Professors Azhar and Tang for spring
  research. A reply was drafted in chat on 10 Dec; the creator said they'd send it later. Ask whether they did.
- Compute after the credits: the PC, the second PC (`selim@100.97.127.29`, low priority; Celtale uses it), maybe
  college machines (memory note `user-student-compute`).

## 7. Other projects (not touched in this session's brain work)
- **Celtale** (was ContentForge): start with `D:/jarvis-desktop/ContentForge/HANDOFF_2026-12-06.md`; render PC notes in memory.
- **Cradle** (`D:\cradle`): idle since 18 Nov (C2-P, pain as a teacher helped).
- **ACL nature:** v17, frozen; tests `python -m pytest -q tests` (72 pass).

## 8. Memory notes
`C:\Users\User\.claude\projects\D--acl\memory\` (index `MEMORY.md`). If the new account's memory folder is empty,
read that folder directly; key notes: no-asking-next-steps, simple-messages, line-endings, clock-times, reference-cloud-runs,
project-website-pages, project-bob-profile-goal. The older assistant's notes: `research/local/assistant_memory_2026-11-13/`.
