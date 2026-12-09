# srs bsns page

Add [srs-bsns.html](../srs-bsns.html) at the site root. Leave [presentations/agentic-operating-model/slides.md](../presentations/agentic-operating-model/slides.md) unchanged. Do not add a nav item on [index.html](../index.html), [about.html](../about.html), [agentic.html](../agentic.html), or [dictionary.html](../dictionary.html).

The new page uses the same header, Fraunces brand, and dark theme as [agentic.html](../agentic.html). Its nav matches the other pages and has no current-page item. One sentence on [agentic.html](../agentic.html), after the lede, links here.

## Title

- `h1` is exactly italic *srs bsns* (`<em>`).
- Subtitle under it: agentic coding for requirements-driven engineers, including those in functional safety.
- Document title can be plain text: `srs bsns — eabi`.

## Voice and claims

House voice: short paragraphs, specific, dry. The only joke that stays sharp is the Claude line.

Opening states that eabi specializes in agentic coding for engineers, with the focus on functional safety and requirements-driven work. It does not name ISO 26262 there. ISO 26262 appears only in the Claude paragraph.

Closing note, stronger than the one-liner on the agentic page: this is consulting on a practice. It is not safety certification, not a functional-safety assessment, and not licensed professional engineering. Mailbox stays [fafo@eabi.xyz](mailto:fafo@eabi.xyz).

## Body, in talk order

Walk the talk as sections, not as a slide-for-slide dump. Later slides fold into these sections.

- **Who it is for.** Engineers and managers who still read the diff. Not a training catalog, bake-off, prompt book, or productivity number.
- **The practice.** Write it down. A person owns what the model did. Fit the tool to the work. Leave judgment with the team. Fold in leverage (a shorter path from written intent to a reviewed change) and FAFOE: the tool explores, you read the diff, you write the practice down.
- **The failure mode.** An agent nobody owns is an unassigned defect.
- **ChatGPT.** One paragraph. Best at resource manuals and at plans for Cursor. Also names the thing, drafts the spec, and stops when a person files the words. The spec is a file; a paste from a chat is a rumor. Do not merge chat output.
- **Cursor.** One paragraph. Sounding board, and it implements what you can describe in English, on the branch with you. Closest thing here to pair programming. Close the panel and read the diff; the chat is not the review.
- **Claude.** One paragraph. Keep a cleaned barrel-of-monkeys line: it will get the work done, and the cost lands on an ISO 26262 certification (a change you cannot trace, a requirement nobody filed, evidence that will not survive the assessment). Its job is still a bounded task: written spec, branch, merge request, a person on the other side. The token meter is a budget.
- **Fit the tool.** The talk’s jobs table, as an HTML table: clarify, spec, implement, second pass, explain a mess, review. A dash is an answer. Review is always a person. Fold in the handoff rule: ChatGPT’s useful output becomes a file before Cursor or Claude touches the repo.
- **Roles on one change.** Author of the intent, tool assigned, reviewer, owner of the result. Owner and reviewer are people. The reviewer can explain the diff with the tool closed. Judgment, ownership, production access, unbounded work, and the practice itself stay with a person.
- **What it may touch.** May: tests, docs, a named module, a spike branch. May not: secrets, auth, the release, “make the architecture better.” The deny list is written down and expected to grow. No how-to for secrets or deploy keys.
- **The loop.** Person writes the intent, person assigns the tool, tool makes the change, person reads the diff, merge or send it back. No step named “the agent decided.” A second pass is later, not the same minute. Close with the four lines: write the job, assign the tool, limit what it may touch, a person merges. One page in the repo; the next changes go through it.

## Check

Open the new page and the agentic page in the browser. Confirm the italic title, the subtitle, the three tool paragraphs, the ISO 26262 mention only beside Claude, the disclaimer, and that the new link works while the global nav is unchanged.
