# Compute after the clouds stop: the advisers' round (16 Dec 2026)

The creator: "do we have another options to get cloud machines discuss this theme with council". Question:
`council_compute_q1.txt` (no personal details; the project's rules stated: no duplicate trial accounts, no GitHub
Actions, no spending without the creator). Sent to GPT, Gemini, DeepSeek and Grok (Fast) through the creator's
Chrome. Opinions only; every claim below marked "checked" was read at its source by the assistant.

## What they proposed (summary)
| route | cores / hours | who can get it | time to access | catch | named by |
|---|---|---|---|---|---|
| **OSPool** (Open Science Pool, OSG) | many concurrent single-core jobs (opportunistic) | US-affiliated academic research projects; account via a facilitator meeting | days-weeks | jobs can be interrupted; built for many small jobs | GPT (rank 1) |
| **University HPCC** | shared cluster; 11,540 free CPU-hours per PI project to start (MAP B/C colleges) | students need a faculty sponsor (PI) and project | days-2 weeks | cost-recovery beyond the free hours (about $0.015 per core-hour); queues | all four (rank 1-2) |
| **NSF ACCESS Explore** | national clusters; up to 400,000 credits | a US faculty PI (undergraduates as users) | 1-2 business days after the request | one-page abstract and the PI's CV; batch system | GPT, Gemini, DeepSeek |
| **Oracle Always Free** (existing account) | 2 ARM cores, 12 GB, for good | the account holder | now | ARM build, capacity shortages, idle reclamation | all four |
| **Azure for Students** | $100 credit for 12 months, no card | full-time students with a college email | about a day | finite; budget it | GPT, Gemini, DeepSeek, Grok |
| Google Cloud / AWS research credits | $1,000-5,000 | faculty or PhD students (undergraduates need a faculty PI) | weeks-months | competitive | Gemini, DeepSeek, Grok |
| Colab, Kaggle, Codespaces | 2-4 cores per session | anyone | now | session limits; not for unattended batch runs (terms) | all |
| BOINC / volunteer computing | many, unreliable | open-source scientific projects | months | overhead far too high for 100 core-hours | all |
| A used workstation | 24-32 threads for about $250-800 | - | - | heat (the PC already overheats), noise, electricity, no warranty; later, only if other routes fail | all |

## Checked by the assistant
- OSPool's own page: open to "US-affiliated academic, government, and non-profit research projects"; it fits "numerous
  independent tasks requiring single cores, under 10 hours" (our jobs: 1 hour, one core); access starts by signing up
  and talking with a Research Computing Facilitator. Whether an undergraduate needs a faculty sponsor there: not stated;
  ask in the meeting.
- The university's HPCC wiki: undergraduate research accounts need a faculty sponsor; projects at MAP B or C colleges get 11,540
  free CPU-hours to start, per PI project. Whether the college is MAP B or C: unknown; ask.
- Oracle Always Free in 2026: 2 ARM OCPUs and 12 GB (sources earlier today).

## The assistant's reading
1. **OSPool** and the **university's HPCC** are made for exactly this work and are free or nearly free; both take a few days to
   weeks, so start now. The university's HPCC (and ACCESS) need a faculty sponsor; OSPool may not.
2. Bridge in between: the PC, the Uzbekistan PC, Oracle's 2 free cores, and Azure for Students ($100, no card).
3. Ask a faculty member (the research office contacts) to be the **sponsor (PI) for computing only**: authorship and
   the work stay the creator's.
4. Avoid: duplicate accounts, unattended batch runs on notebook services, upgrading any trial to pay-as-you-go, GitHub
   Actions; download everything before a trial ends.
