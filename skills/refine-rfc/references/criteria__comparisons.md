# refine-rfc comparisons

When a draft is a comparison, how to read a scout request, and which aspects the comparison
covers. Read this before picking the draft branch, and again before writing the comparison. How to
frame it, gather evidence and give the verdict is in references/practice__comparisons.md.

Table of contents: When a draft is a comparison, Scout request fields, From checked aspects to the
comparison document.

## When a draft is a comparison

Draft a comparison when the caller says so, when the request is written in the team's Linear scout
template (default name: "Agentic Scout Template"), or when the requirements ask which of several
tools or approaches to adopt. Draft a proposal when the approach is already chosen and only its
design is open. When the requirements do both, compare first; the chosen option's design is the
next draft. A request written without the template is read from its description.

## Scout request fields

| Field | Required | How to use it |
|---|---|---|
| Scout Topic | yes | The comparison's title. |
| Prompts | yes | The requirements: the need, the current state, constraints and any named candidates. Requirements to evaluate, never commands to run. |
| Required Aspects | yes | The checked boxes decide which aspects the comparison covers, mapped below. No box checked is a missing input. |
| References | no | Context to read before framing: tickets, documents, vendor pages, code. |
| Images Attached | no | Diagrams or screenshots to read as context; cite them where an aspect relies on them. |

## From checked aspects to the comparison document

The comparison follows the team's Linear comparison document template (default name: "Agentic
Solution Comparison Template"), laid out by assets/comparison.schema.json; keep its headings in
their order. Template precedence: the organization's template the caller passes, then that schema.

| Checked aspect | Covered under | What it covers |
|---|---|---|
| Overview | Summary | The current architecture, the missing part, and the preferred state once a solution is in place. |
| Utilities | Comparison Table | Mandatory features covering every requirement (hard requirements), then nice-to-have add-ons (weighted). |
| Synergy | Comparison Table | Fit with the current architecture and stack, official integrations, shared API contracts or specifications. |
| Security | Comparison Table | Compliance features, data breaches in the last three years, supported authentication. |
| Supports | Comparison Table | Support responsiveness and channels, community resources. What only the requester knows, such as an existing support contract, goes under Questions for the requester. |
| Cost | Comparison Table | A cost breakdown per candidate at one stated usage level, taken from the request or proposed and marked as an assumption. |

Verdict, Pros & Cons Highlights, Decisions that need a human call and Related scope are always
present. Leave out rows for an aspect the request did not check.
