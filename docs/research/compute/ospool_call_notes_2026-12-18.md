# OSPool consultation: notes for the creator (18 Dec 2026)

Ticket #86147. **Booked: Wed 6 Jan 2027, 1:00-1:45 PM (New York), booking J3NAAUPT.** Booked at osgfacilitation.setmore.com ("Researcher Consultation for OSG Access Point"), or join their
Office Hours. The creator books and talks; these are talking points. Numbers from our own runs (Azure, 18 Dec).

## Say who you are and what you need (30 seconds)
"I'm a student at a community college in New York. I study how an artificial agent learns to survive in a simple simulated world: what it
remembers, what it fears, and whether it can learn from another agent. I run many small, independent simulations, each
on one CPU core, and I need more cores than my laptop has."

## What our jobs look like
- **Many independent jobs**, each on **one core**: a study is about 100-150 jobs (16 random seeds x several conditions).
- **Short jobs:** most take **5-30 minutes** on one core (V2-31: about 6 min each; a "childhood" job: about 26 min).
- **One longer kind:** a standard reinforcement-learning baseline (PyTorch, RecurrentPPO) that runs for days; it saves a
  checkpoint every 100,000 steps and can resume, so it can be split into jobs of a few hours.
- **Memory:** small (a few hundred MB per job). **Files:** a few MB in, a few MB out per job.
- **Software:** Python 3 with numpy (and PyTorch + stable-baselines3 for the baseline), plus a small C++ library we
  compile with g++.
- **No GPU needed.**

## Questions to ask them
1. How long can one job run? (We can checkpoint long jobs.)
2. How do we bring our software: a container (Apptainer/Docker), or their Python?
3. Can we compile our C++ library on the access point and send it with the jobs? (Machines differ, so we would build
   it for generic x86-64, not for one machine.)
4. How many jobs can run at the same time, and how long do they usually wait?
5. Where do input and output files go, and how big can they be?
6. Is a student's own project fine without a faculty supervisor?
7. How should we acknowledge OSPool in a paper? (We are writing one.)

## After the call
Tell Claude the account details that are safe to share (username and the access point's address; never a password),
and Claude will set up the first test jobs.
