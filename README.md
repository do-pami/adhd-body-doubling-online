# ADHD body doubling online

Body doubling is doing your task while someone else does theirs, in the same room or online. They do not help, coach or check on you. For many adults with ADHD, that company is what makes starting possible.

- [session-template.md](session-template.md): run your own 25-minute session with friends, on any voice or video app
- [make_invite.py](make_invite.py): create a weekly calendar invite for your group
- Full guide with FAQ: [ADHD body doubling online](https://www.do-pami.com/adhd-body-doubling-online)

## What the research says so far

Not much yet, so be careful with anyone who calls it proven.

| Source | What it is | What it tells us |
| --- | --- | --- |
| [Eagle & Ringland, 2024](https://doi.org/10.1145/3689648) | Survey of 220 people, most of them neurodivergent | The practice is widely used and grew out of neurodivergent communities |
| [Body doubling in VR, 2025](https://arxiv.org/abs/2509.12153) | Lab study with 12 adults with ADHD, preprint | Controlled studies are only starting |
| [Bond & Titus, 1983](https://pubmed.ncbi.nlm.nih.gov/6356198/) | Meta-analysis of 241 studies on the presence of others (not about ADHD) | Company tends to speed up simple tasks and can get in the way of complex ones |

That last point fits how people use it: chores, tidying and admin, more than hard thinking.

## How a session works

1. **Join** a few minutes early.
2. **Say one thing** you will do, small enough to start now.
3. **Work.** Camera off is fine, silence is fine.
4. **Check out.** Say what you did, even if it was less than planned.

## Making it stick

- Choose the task before you join. Deciding is part of the friction.
- Make it very small: one drawer, one email, one load of laundry.
- Keep the same slot every week.
- Count partial wins.

## Where to try it

- **With people you know**, using the template in this repository.
- **On a dedicated service** that matches you with a stranger for a timed session. Some are free, some are paid.
- **In a community.** We run [The Doom Pile Club](https://www.do-pami.com/community/), a free ADHD Discord with a silent 25-minute session on Wednesdays and a 30-minute tidy on Sundays.

## Create the calendar invite

```sh
python make_invite.py --day wed --time 18:30 --weeks 8 --where "https://example.com/room"
```

This writes `body-doubling.ics`, which Google, Apple and Outlook calendars can import, with a reminder 10 minutes before. Python 3.9 or later, no dependencies.

## About

Written by the [Dopami](https://www.do-pami.com/) team. This is not medical advice. If you know of a study we missed, open an issue with the link.
