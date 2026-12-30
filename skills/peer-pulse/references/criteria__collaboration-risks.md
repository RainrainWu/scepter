# peer-pulse collaboration risks

Where working with the person may cost the caller work or time. Read this before the secretary task,
send it with that task, and read it again before rating.

Table of contents: Axes, Risk measures, Risk levels.

## Axes

Each axis is one way the caller pays, and each measure belongs to exactly one axis.

| Axis | What it looks at | What the caller pays |
|---|---|---|
| Execution | What the person delivers of their own part | Picking up the work |
| Agency | The quality of what the person brings: questions, asks, plans, blockers | Thinking it through for them |
| Reachability | How the person responds to others | Waiting on them |
| Influence | How others respond to the person | Their work, and the caller's that depends on it, stalls or loses priority |

## Risk measures

Collect each measure in the window, from work artifacts and public channels only; "they" is the
person. A measure below its medium bar is low; one whose sample is below its minimum is "not
assessable", never low.

| Axis | Measure | High | Medium | Minimum sample | Where it shows |
|---|---|---|---|---|---|
| Execution | Share of implementation: the person's merged pull requests out of theirs and the caller's together, only in shared projects where both write code | Under 25% | 25% to 40% | 5 merged | Merged pull requests in the shared projects' repositories |
| Execution | Commitments completed: issues done out of those assigned to them in the window's cycles, without those someone else moved out | Under 50% | 50% to 75% | 4 committed | Cycle issues assigned to them |
| Execution | Stalled work: issues in progress or pull requests open with no commit, review or update for more than 5 working days, without those marked blocked on someone else | 3 or more | 1 or 2 | None | Their open pull requests and in-progress issues |
| Agency | Questions answerable from the code, documents or earlier threads that existed when asked | Half or more | A quarter to under half | 4 questions | Their questions in public channels and threads |
| Agency | Asks without their own take: requests for input or help that lack their reading of the situation, the option they favour, or the specific help needed and from whom | Half or more | A quarter to under half | 4 asks | Their requests in public channels, threads, documents and pull requests |
| Agency | Work without a plan: issues or projects they own with no written approach or breakdown (description, sub-issues, design document) before implementation started | Half or more | A quarter to under half | 3 owned | Issues and projects they own, and the first commits or pull requests |
| Agency | Blockers without a way forward: blockers they reported with no proposed fix, workaround or decision needed from someone named | Half or more | A quarter to under half | 2 blockers | Blocked tickets and the threads about them |
| Influence | Asks answered: public requests for a decision, help, a review or resources that gave their own take and that someone answered or acted on within 3 working days | Under 50% | 50% to 75% | 4 requests | Their requests in public channels, threads, tickets and pull requests |
| Influence | Proposals backed: proposals, RFCs or discussions they led that others reviewed or joined and that reached a decision, whichever way it went | Under 50% | 50% to 75% | 2 proposals | Documents, RFCs and threads they opened, and the outcome |
| Influence | Reach beyond the team: people from other teams in the issue tracker who reviewed, commented on or joined their proposals or projects | None | 1 or 2 | 1 proposal or project led | The same proposals and projects |
| Influence | Priority lost: their projects or issues moved out of a cycle, postponed or put on hold by someone else | 2 or more | 1 | 3 issues | Issue and project history in the issue tracker |
| Influence | Escalations resolved: blockers they raised with the owner or a lead that were acted on within 5 working days | Under 50% | 50% to 75% | 2 escalations | Blocked tickets and the threads about them |
| Reachability | Review response time: median hours, weekends left out, from a review request to their first response, with the slowest tenth beside it | Median over 24 | Median 8 to 24 | 3 requests | Review requests to them |
| Reachability | Reviews left hanging: review requests with no response by merge or after 3 working days | 30% or more | 10% to 29% | 3 requests | The same requests |
| Reachability | Mentions unanswered: public mentions with no reply after 1 working day | 30% or more | 10% to 29% | 5 mentions | Mentions in public channels |

- **Record** each value with its base ("3 of 15"), its sample and up to two evidence links.
- **Work only:** never count working hours, time of day, availability, leave or time planning: they
  describe the person's life, not their work.
- **Public traces only:** read influence from who answers, joins and acts, never from private
  messages or guesses about relationships, which were not shared for this.
- **Count once,** on the axis that owns it: an ask's quality is agency, its answer influence; a
  blocker's way forward is agency, its escalation influence; work someone else moved out of a cycle
  is influence, never unfinished.
- **Rate against these bars,** never other people; implementation share covers only shared work.

## Risk levels

| Level | When |
|---|---|
| High | Any assessable measure is high |
| Medium | None is high and at least one is medium |
| Low | Every assessable measure is low and at least 2 are assessable |
| Not enough evidence | None is high or medium and fewer than 2 are assessable |

- Give each level its reason in one line, naming the measures behind it; never read not enough
  evidence as low or as a risk, because a thin sample says nothing.
- Give each axis one line on what to plan for, from the measure that set its level ("Plan to write
  most shared code: 3 of 15 merged are theirs"); low says none, not enough evidence what was thin.
