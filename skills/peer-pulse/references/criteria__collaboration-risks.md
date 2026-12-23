# peer-pulse collaboration risks

Where working with the person may cost the caller work or time. Read this before the secretary
task, send it with that task, and read it again before rating.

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

Collect each measure in the window, from work artifacts and public channels only. A measure below
its medium bar is low; one whose sample is below its minimum is "not assessable", never low.

| Axis | Measure | High | Medium | Minimum sample | Where it shows |
|---|---|---|---|---|---|
| Execution | Share of implementation: the person's merged pull requests out of those the person and the caller merged in projects they share, only where both write code there | Under 25% | 25% to 40% | 5 merged, in shared projects | Merged pull requests in the shared projects' repositories |
| Execution | Commitments completed: issues done out of those assigned to the person in the window's cycles, leaving out those someone else moved out of the cycle | Under 50% | 50% to 75% | 4 committed | Cycle issues assigned to the person |
| Execution | Stalled work: issues in progress or pull requests open with no commit, review or update for more than 5 working days, leaving out those marked blocked on someone else | 3 or more | 1 or 2 | None | The person's open pull requests and in-progress issues |
| Agency | Questions answerable from the code, documents or earlier threads that existed when asked | Half or more | A quarter to under half | 4 questions | Questions the person asked in public channels and threads |
| Agency | Asks without their own take: requests for input or help that do not give the person's reading of the situation, the option they favour, and the specific help needed from whom | Half or more | A quarter to under half | 4 asks | Requests for input or help the person made in public channels, threads, documents and pull requests |
| Agency | Work without a plan: issues or projects the person owns with no written approach or breakdown (description, sub-issues, design document) before implementation started | Half or more | A quarter to under half | 3 owned | Issues and projects the person owns, and their first commits or pull requests |
| Agency | Blockers without a way forward: blockers the person reported with no proposed fix, workaround or decision needed from someone named | Half or more | A quarter to under half | 2 blockers | Blocked tickets and the threads about them |
| Influence | Asks answered: requests the person made in public for a decision, help, a review or resources, among those that gave their own take, that someone answered or acted on within 3 working days | Under 50% | 50% to 75% | 4 requests | The person's requests in public channels, threads, tickets and pull requests |
| Influence | Proposals backed: proposals, RFCs or discussions the person led that others reviewed or joined and that reached a decision, whichever way it went | Under 50% | 50% to 75% | 2 proposals | Documents, RFCs and threads the person opened, and their outcome |
| Influence | Reach beyond the team: people from teams other than the person's in the issue tracker who reviewed, commented on or joined the person's proposals or projects | None | 1 or 2 | 1 proposal or project led | The same proposals and projects |
| Influence | Priority lost: the person's projects or issues moved out of a cycle, postponed or put on hold by someone else | 2 or more | 1 | 3 issues | Issue and project history in the issue tracker |
| Influence | Escalations resolved: blockers the person raised with their owner or a lead that were acted on within 5 working days | Under 50% | 50% to 75% | 2 escalations | Blocked tickets and the threads about them |
| Reachability | Review response time: median hours, weekends left out, from a review request to the person's first response, with the slowest tenth beside it | Median over 24 | Median 8 to 24 | 3 requests | Review requests to the person |
| Reachability | Reviews left hanging: review requests with no response by merge or after 3 working days | 30% or more | 10% to 29% | 3 requests | The same requests |
| Reachability | Mentions unanswered: public mentions of the person with no reply after 1 working day | 30% or more | 10% to 29% | 5 mentions | Mentions in public channels |

- Give each measure its value with its base ("3 of 15"), its sample and up to two evidence links.
- Never count working hours, time of day, availability, leave or time planning as evidence,
  because they describe the person's life, not their work.
- Read influence only from public traces (who answers, joins and acts), never from private
  messages or guesses about relationships, because those were not shared for this.
- Count a shared item once, on the axis above that owns it: an ask's quality under agency and its
  answer under influence; a blocker's way forward under agency and its escalation under influence;
  work someone else moved out of a cycle under influence, never as unfinished.
- Rate against these bars, never against other people; the share of implementation compares only
  the work the person and the caller share, because that is the work the caller would pick up.

## Risk levels

| Level | When |
|---|---|
| High | Any assessable measure is high |
| Medium | None is high and at least one is medium |
| Low | Every assessable measure is low and at least 2 are assessable |
| Not enough evidence | None is high or medium and fewer than 2 are assessable |

- Give each level its reason in one line, naming the measures behind it.
- Give each axis one line on what to plan for, from the measure that set its level ("Plan to write
  most shared code: 3 of 15 merged are theirs"); low says none, not enough evidence what was thin.
- Never read not enough evidence as low or as a risk, because a thin sample says nothing.
