# refine-rfc review writing

How each review topic reads, so the caller understands the point fast and can comment on it.
Read this before writing the review from architect's result.

Table of contents: Topics, Comment drafts.

## Topics

- Title each topic as the point to discuss, never as a verdict on the author ("Retries are not
  bounded", not "The author forgot retries"), because the caller decides how to raise it.
- Keep the passage quote short and exact, so the caller can find it with a search in the document.
- Write the causal chain as a sequence a reader can follow from the root cause to the passage, one
  link per line, and keep inferred links marked, because the caller argues from the chain.
- Write considerations as the factors that decide the point, not as more concerns.
- Write the view as the position the caller can take and why, then the suggestion as the change
  that would settle it; keep them apart, because the caller may share the view but not the fix.
- Keep each topic's evidence where the reader needs it: in the chain and the references, never
  only in a closing list.

## Comment drafts

- Write each draft as the caller would post it on the passage: the point, why it matters in one or
  two sentences, and a question or a suggestion the author can act on.
- Keep it courteous and specific, address the design and never the person, and name no one.
- For a point already raised, add to that thread with what it lacks, never repeat it.
- Leave out internal ranks, the verdict and anything about the caller's own priorities, because the
  draft is read by the author.
