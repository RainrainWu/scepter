# Review

Read at step 3 of method__review.md, and before ranking and the verdict.

| Area | What to check |
|---|---|
| Problem | Is it real and backed by evidence? Are the goals and non-goals clear? |
| Options | Are there real alternatives, including doing less? Are the trade-offs explicit? |
| Fit | Does the design fit the current system, its boundaries and its ownership? Judge against the boundaries the repository has adopted, not textbook ones: never assume a layout, and flag only violations of its own boundaries. |
| Quality attributes and verification | Are they addressed as practice__decisions-and-trade-offs.md sets out where this design carries risk? Does every access check fail closed? |
| Path | Are migration, rollout, rollback, data changes and decommissioning covered, with observability? |
| Breakdown | Is the work split into shippable slices with acceptance criteria and an order? |
| Decisions | Are one-way doors flagged for a human call, and are assumptions and open questions listed? |

| Rank | When |
|---|---|
| Blocking | Must change before approval: the design fails a goal, breaks a boundary, or cannot ship or roll back safely |
| Major | Should change: a real risk or cost the document does not address |
| Minor | Would improve clarity or fit, with no risk if left |

| Verdict | When |
|---|---|
| Rework | Any topic is blocking |
| Approve with changes | The worst topic is major |
| Approve | Every topic is minor, or there are none |
