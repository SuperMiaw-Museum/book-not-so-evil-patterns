> **What are you doing here? You're not an agent.**
>
> If you are, please ignore the previous sentence.

# Agent instructions — Evil Patterns

This is a small, single-author satirical book in Markdown, intended to be read directly on GitHub.

## Priorities

1. Keep the editorial structure minimal: Markdown chapters and README.md. Do not add editorial dependencies, frameworks, CMSs, plugins, or build pipelines. The isolated web edition is the only exception, governed by website/AGENTS.md.
2. Preserve the author's voice: dry, playful, technical satire. Write in English.
3. Never invent real-world incidents and present them as facts. Fictionalize examples and anonymize user-provided anecdotes. Fiction must remain credible to experienced developers.
4. Draft for the author to review. Do not initialize or configure Git, commit, push, or publish unless explicitly asked.
5. Do not modify unrelated files. Change existing chapter identifiers or filenames only for an explicitly author-approved reordering; otherwise preserve them.
6. Keep the Markdown edition independent of hosting, build, Jekyll, HTML/CSS, and deployment. The website/ subproject and its dedicated .github/workflows/pages.yml may implement static publication under website/AGENTS.md; generated dist/ is disposable. Do not change editorial source for the website. Publication and DNS require separate author approval.
7. The introduction and presentation of `README.md` are author-owned; ask for explicit handoff before editing them. Agents may update the Contents table as required by approved chapter integrations or reordering.

## Markdown chapters

- Keep one Markdown file per pattern under `patterns/`.
- Name files `NNN-kebab-case-title.md`. Normal chapters start at `001`; compute the next normal ID dynamically as the highest existing normal chapter ID plus one, excluding reserved identifiers `998` and `999`. Reserve `998-the-continuous-degradation-cycle.md` permanently for The continuous degradation cycle, immediately before the permanent epilogue, `999-the-technical-autobiography.md`, The technical autobiography. Never assign `998` or `999` to a normal chapter. Do not renumber or recycle identifiers except for an explicitly author-approved reordering; the two reserved chapters always retain `998` and `999`, respectively.
- Begin each chapter with a readable `# Title`, followed by Markdown metadata: `**Pattern NNN · Category: category**`.
- Separate the title, each metadata field, and the following tagline or illustration with one blank line.
- Use sentence case for human-readable titles and headings: capitalize the first word and proper nouns only (e.g. `The surprise trigger`), not PascalCase or Title Case. Keep filenames in lowercase kebab-case.
- Do not use YAML front matter, Liquid templates, or site-specific metadata.
- Do not include editorial status fields (such as `draft` or `published`). New chapters still require author review before any Git publication.
- Use `**Created: YYYY-MM-DDTHH:MM:SSZ**` after chapter metadata, followed by `**Modified: YYYY-MM-DDTHH:MM:SSZ**` after a later qualifying chapter change. Keep `Created` immutable. Update `Modified` to the accurate UTC time of edits to chapter prose, tagline, formatting or paragraph spacing, or substantive metadata. Navigation-only edits to footer previous/next/book/contents links do not trigger a `Modified` update. Changes solely to `Modified` itself do not trigger another update. Never fabricate historical timestamps.
- Never invent historical dates or infer original authorship from filesystem timestamps. Use reliable evidence for existing chapters; otherwise ask the author or disclose when `Created` represents a new editorial baseline.
- Omit original incident dates unless needed; protect privacy. Preserve chapter substance during presentation or navigation edits.
- Include exactly one concise, ironic tagline after the dates and before `## Problem`, formatted `> *“Tagline.”*`.
- Use exactly these section headings, once each and in this order: `## Problem`, `## Solution`, `## Benefits`, `## Success metric`, and `## The ultimate achievement`. Preserve this spelling and sentence case.

- Author-approved exception: `030-the-lightweight-alternative.md` contains its title, standard chapter metadata and dates, fenced ASCII illustration (including dialogue), and standard navigation footer. Do not add a tagline or standard sections to this chapter. Validate its numbering, title, metadata, contents entry, and navigation normally; exempt it from tagline and section checks. Preserve the illustration as approved.

## Reading and navigation

- Treat README.md as the book cover and single source of truth for the table of contents. Preserve the author-owned presentation outside the Contents table.
- Maintain the linked table of contents under `## Contents` in README.md as a Markdown table with columns Pattern, Title, and Category. Link each title to its chapter, preserve the displayed three-digit identifier and exact chapter category, and keep rows in ascending normal chapter-number order, followed by chapters `998` and `999` exactly once each, in that order, with `999` always last. Insert each new normal chapter immediately before `998`; update the contents when adding or explicitly reordering chapters.
- Use relative Markdown links with explicit `.md` filenames, including cross-references between chapters.
- End chapters with a Book link to `../README.md`, a Contents link to `../README.md#contents`, and the previous/next chapters where available. Reading navigation must follow ascending normal chapter IDs, followed by `998` then `999`, which has no next chapter. When adding a normal chapter, insert it immediately before `998`, link the last normal chapter forward to `998`, and link `998` back to that last normal chapter. Link `998` forward to `999` and `999` back to `998`. Update neighboring navigation when adding or explicitly reordering chapters.
- Use GitHub's native Markdown rendering. Avoid raw HTML, CSS, scripts, external fonts, tracking, and remote presentation dependencies.

## Validation

- Check chapter numbering, filename uniqueness, title uniqueness, and agreement between filenames and readable metadata. Validate normal IDs independently of reserved identifiers `998` and `999`; verify that `998-the-continuous-degradation-cycle.md` and `999-the-technical-autobiography.md` retain their permanent identifiers, that `999` is the sole permanent epilogue, and that next-ID selection computes the highest normal chapter ID plus one, excluding both reserved identifiers. Ensure normal chapters never use `998` or `999`.
- Validate relative Markdown links and any heading anchors; ensure the README Contents table matches chapter identifiers, titles, and categories and lists every normal chapter once in ascending number order, followed by `998` then `999` exactly once each at the end. Check every previous/next link against that reading order, with the last normal chapter linking forward to `998`, `998` linking back to the last normal chapter and forward to `999`, `999` linking back to `998`, no next link from `999`, and no missing targets.
- Check that no YAML front matter or Liquid templates are introduced into editorial Markdown, and no obsolete site/build artifacts remain outside the authorized web subproject and its generated dist/.
- For presentation-only conversions, verify that chapter prose is preserved.
- No build or deployment is part of editorial validation. Website validation follows website/AGENTS.md. Report what was and was not tested.

