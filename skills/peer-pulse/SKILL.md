---
name: peer-pulse
description: Gives an overall, measured picture of one person's work (their primary scope, most active areas, activity metrics and how their systems meet the caller's), and rates four collaboration risks (execution, agency, reachability, influence) as high, medium or low against fixed thresholds so the caller knows what to plan for when working with them; has secretary collect the work and the measures and architect map those systems to the caller's, publishes the report as a private claude.ai Artifact page for the caller alone, and keeps a dated work-context note about the person in the caller's memory.
disable-model-invocation: true
effort: high
argument-hint: "<person> [time-window] [focus]"
---

# peer-pulse

## Goal
A factual picture of one person's work, how it touches the caller's systems and where working with
them may cost the caller time, so the caller plans for it. A risk level without evidence, or low on
a thin sample, or a leak is worse than a gap in the picture.

## Invariants
- Never share the page, or send the report or its link to anyone but the caller (no post, no
  message to the person, no shared Artifact), because it describes and scores a person.
- Never infer private matters, explain a gap in their activity, label a trait, or rate anything but
  the measures in references/criteria__collaboration-risks.md, in the page or the note, because the
  reason may be private and the work is the topic.
- Never read direct messages, private channels, calendars or email, because the person did not
  share them for this; work artifacts and public channels only.
- Never quote or store a message, because it was written for its audience; describe it in your own
  words and link it.
- Never refer to the person by a gendered pronoun, because a guess can be wrong; use their name.
- Never write a secret, sensitive personal data, or a claim or level without its source link,
  because the page and the note outlive the run.
- Never keep a note about the person outside the caller's memory, because only the caller asked;
  agents keep their own memory rules.

## Contract
Inputs, from the caller: the person; a time window (default: the last four weeks); an optional
focus; the caller's own systems or projects, for the relationship mapping.

Output: the page assets/report.schema.json renders, published with the Artifact tool as a private
HTML page, never a Claude Docs document, to the link in the person's note when there is one; its
link and summary returned only to the caller; a dated work-context note in the caller's memory, kept
by references/practice__person-notes.md and updated when follow-up answers add or correct facts.

User gates: stop and return to the caller when
- the person cannot be identified, or more than one person matches: list the candidates;
- the caller's own systems are not provided: skip the mapping, publish the rest and say what is
  missing in its relation section;
- the request asks for personality judgments: return the work facts and risks instead, say why;
- the Artifact tool is unavailable or publishing fails: return the summary only, with no page.

## Process
1. Read the caller's note about the person, if one exists and has not expired, and start from it.
2. Send secretary one task in work mode at high effort on Sonnet, limited to work artifacts and
   public channels, with the person, the window as start and end dates, the focus, the note's
   accounts and open questions, the caller's identity for shared work, and, for what to collect,
   references/criteria__activity.md and references/criteria__collaboration-risks.md.
3. With the caller's systems, send architect one task at medium effort on Sonnet in map mode with
   theirs and secretary's, asking for the mapping in references/practice__relationship-mapping.md.
4. Rate each risk with references/criteria__collaboration-risks.md, apply
   references/communication__fair-description.md to all returned, then write and publish the page.
5. Save the note and apply its expiry rule, then invite follow-up questions.

## Heuristics
None of its own: references/criteria__collaboration-risks.md sets the levels and their thresholds.

## References
- references/practice__person-notes.md: before reading, saving or updating a note. Layout, content,
  expiry.
- references/criteria__activity.md: before the secretary task, passed with it. Counts, areas.
- references/criteria__collaboration-risks.md: before the secretary task, passed with it, and
  before rating. Measures, thresholds, levels.
- references/practice__relationship-mapping.md: before the architect task. What to map and show.
- references/communication__fair-description.md: before writing the report. Progress, numbers,
  interpretation, risks.
- assets/report.schema.json: before writing the page. The output format and its HTML template.
