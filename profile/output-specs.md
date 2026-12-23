# Output specs

How a session fills and renders a skill's or a sub-agent's output spec, and publishes a page. Read it
before writing such an output or any HTML page.

- A skill's or a sub-agent's output format is a JSON Schema at `assets/<artifact>.schema.json`.
  Read it only when writing that output, to keep context small. It holds structure only; the
  SKILL.md or agent definition and its references hold the rules.
- Fill the fields, honouring `required`, `enum`, `const`, `oneOf`, `minItems`, `maxItems` and each
  field's `description`; an emoji in an enum value is part of the value. `examples` show the shape
  and tone, never content to copy.
- Render Markdown from the filled fields. Where the schema or the chosen `oneOf` branch has
  `x-render`, a Mustache template, follow it exactly, inserting values as written, HTML-escaped
  only in a page (below). Otherwise each top-level property becomes a `## <title>` section in
  schema order, an object becomes `- **<title>:** <value>` lines, and an array a bulleted list.
- Either way, keep one blank line between blocks, so a paragraph, list, table or heading never runs
  into the one before it. An empty array renders as "none"; an optional property left out of the
  instance, such as a mode-only section, is left out of the output.
- An `x-render` that starts with `<!doctype html>` is a page, not Markdown: render it as standard
  Mustache does, escaping every value (`&`, `<`, `>`, `"`, `'`), and give links only `http` or
  `https` addresses, because the values come from documents and messages anyone can write.
- Always publish a page, and any other HTML page a session makes, with the Artifact tool as a
  private Artifact (to its earlier link when there is one), because only that keeps it private with
  its fixed layout, themes and scripts:
  - the HTML file itself, never a document in Claude Docs or another document connector, even when
    it reads like notes or a report;
  - never on another host (a file share, a bucket, a gist, a chat upload), and never shared or its
    link sent to anyone but the caller;
  - from a temporary file deleted once the publish returns, whether it succeeded or not, never a
    local copy, because a page can hold what only its reader may see;
  - when the Artifact tool is unavailable or the publish fails, return the summary without a page
    and say why.
- Headless Claude Code (`-p`, stream-json, Agent SDK), as in Orca bot chats and workers, has no
  Artifact tool and no setting enables it (https://code.claude.com/docs/en/artifacts.md).
