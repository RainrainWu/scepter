# peer-pulse collaboration risks

Where working with the person is likely to cost the caller extra work or time, so the caller can
plan for it. Read this before the secretary task, send it with that task, and read it again before
rating.

Table of contents: Risk measures, Risk levels.

## Risk measures

Collect each measure in the window, from work artifacts and public channels only. A measure whose
sample is below its minimum is "not assessable", never low.

| Axis | Measure | High | Medium | Minimum sample | Where it shows |
|---|---|---|---|---|---|
| Execution | Share of implementation: the person's merged pull requests out of those the person and the caller merged in projects they share | Under 25% | 25% to 40% | 5 merged, in shared projects | Merged pull requests in the shared projects' repositories |
| Execution | Commitments completed: issues done out of those assigned to the person in the window's cycles | Under 50% | 50% to 75% | 4 committed | Cycle issues assigned to the person |
| Execution | Stalled work: issues in progress or pull requests open with no commit, review or update for more than 5 working days, leaving out those marked blocked on someone else | 3 or more | 1 or 2 | None | The person's open pull requests and in-progress issues |
| Agency | Questions answerable from the code, documents or earlier threads that existed when asked | Half or more | A quarter to under half | 4 questions | Questions the person asked in public channels and threads |
| Agency | Asks without their own take: requests for input or help that do not give the person's reading of the situation, the option they favour, and the specific help needed from whom | Half or more | A quarter to under half | 4 asks | Requests for input or help the person made in public channels, threads, documents and pull requests |
| Agency | Work without a plan: issues or projects the person owns with no written approach or breakdown (description, sub-issues, design document) before implementation started | Half or more | A quarter to under half | 3 owned | Issues and projects the person owns, and their first commits or pull requests |
| Agency | Blockers without a way forward: blockers the person reported with no proposed fix, workaround or decision needed from someone named | Half or more | A quarter to under half | 2 blockers | Blocked tickets and the threads about them |
| Drive | Decisions reached: discussions the person led (a design document, an RFC, a thread opened to decide) that recorded a decision | Under 50% | 50% to 75% | 2 discussions | Documents, RFCs and threads the person opened |
| Drive | Status updates: the longest gap between updates on a project the person leads | More than 3 weeks | 2 to 3 weeks | 1 project led | Project status updates in the issue tracker |
| Drive | Blockers not raised: blockers older than 2 working days not raised with their owner or in the team's channel | 2 or more | 1 | 1 blocker | Blocked tickets and the threads about them |
| Drive | Decisions reopened: decisions the person led that were reopened later in the window | 2 or more | 1 | 1 decision | The same discussions and later threads |
| Reachability | Review response time: median hours, weekends left out, from a review request to the person's first response, with the slowest tenth beside it | Median over 24 | Median 8 to 24 | 3 requests | Review requests to the person |
| Reachability | Reviews left hanging: review requests with no response by merge or after 3 working days | 30% or more | 10% to 29% | 3 requests | The same requests |
| Reachability | Mentions unanswered: public mentions of the person with no reply after 1 working day | 30% or more | 10% to 29% | 5 mentions | Mentions in public channels |

- A measure below its medium bar is low.
- Give each measure its value with its base ("3 of 15"), its sample and up to two evidence links.
- Never count working hours, time of day, availability, leave or time planning as evidence,
  because they describe the person's life, not their work.
- Rate against these bars, never against other people; the share of implementation compares only
  the work the person and the caller share, because that is the work the caller would pick up.

## Risk levels

Give each axis one level from its assessable measures.

| Level | When |
|---|---|
| High | Any assessable measure is high |
| Medium | None is high and at least one is medium |
| Low | Every assessable measure is low and at least 2 are assessable |
| Not enough evidence | None is high or medium and fewer than 2 are assessable |

- Give each level its reason in one line, naming the measures behind it.
- Give each high or medium axis one line on what the caller should plan for, from the measure that
  set the level ("Plan to write most of the shared implementation: 3 of 15 merged pull requests are
  theirs"); a low axis says there is nothing to plan for, and not enough evidence what was thin.
- Never read not enough evidence as low or as a risk, because a thin sample says nothing.
