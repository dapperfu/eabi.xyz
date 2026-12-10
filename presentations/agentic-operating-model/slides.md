---
pagetitle: "Agentic operating model — eabi"
header-includes:
  - '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:SOFT,WONK,opsz,wght@0..100,0..1,9..144,100..900&display=swap">'
---

::: {.hero}

# Agentic code generation

<!--
Rebuild from this directory:
pandoc slides.md -t dzslides -s -o slides.html --embed-resources --css=style.css -A notes.js -A bbclone.html
-->

## as an operating model

<span class="brand">eabi</span>. FAFOE for a software team.

<aside class="notes">
<p>This is not a tool demo. A team that already has the tools still needs a person on the hook for the result.</p>
<p>If they know the site, FAFOE is a nod. If they do not: F*** Around, Find Out, Engineer. One sentence. Then move.</p>
<p>Press s to show these notes. Press s again to hide them. Arrow keys move. Space is not your friend if a slide ever grows incremental items. These do not.</p>
</aside>

:::

---

# This room

- Engineers
- Managers who used to be engineers
- People who still open the diff

This is the wrong hour if you will not read the change.

<aside class="notes">
<p>Look at the room and say who it is for. Engineers, and the managers who still remember how. The talk will not stop to define a pull request.</p>
<p>The line to say out loud: this is not the version you forward to someone who does not read code. Keep it light. Then go.</p>
</aside>

---

# Not this hour

- Not a training catalog
- Not a bake-off with a winner
- Not a prompt book
- Not a productivity percentage

<aside class="notes">
<p>Four refusals, then sit in the last one. If someone asks how much faster, do not invent a number. Faster at producing diffs nobody read is a defect with good marketing.</p>
<p>No prompt cookbook is coming. If they wanted prompts, they can stay for the assignment of jobs. The words you type are not the practice.</p>
</aside>

---

# The practice

- Write it down.
- A person owns what the model did.
- Fit the tool to the work.
- Leave judgment with the team.

<aside class="notes">
<p>These four lines are the practice, the same ones on the site. Read them slowly. Tell them everything after this is those four lines with product names attached.</p>
<p>Do not let "fit the tool to the work" slide by. It is the reason there are three tools and not a standard.</p>
</aside>

---

# The failure mode

<p class="line">An agent nobody owns is an unassigned defect.</p>

The programmer supplies the vibes. The model supplies the code. Neither can say why it works. Verification stays optional until it gets expensive.

<aside class="notes">
<p>Pause after the first sentence. That sentence is the talk.</p>
<p>The rest is the dictionary, shortened. Vibe coding: vibes in, code out, nobody on the hook. You can mention that verification is optional right up until the invoice arrives. Do not tell the Ballmer Peak story unless the room is already laughing.</p>
</aside>

---

# What leverage means

<p class="line">A shorter path from a written intent to a reviewed change.</p>

More code is not the goal. A bigger diff is not a win.

<aside class="notes">
<p>Someone in the room has been pitched a multiplier. You do not have to debate it. Leverage is the time between a sentence you would sign and a diff you can explain.</p>
<p>Say the second line like a merge policy. A large diff is a cost. Treat applause for line count as a smell.</p>
</aside>

---

# FAFOE, on a software team

- **FA.** The tool explores.
- **FO.** You read the diff.
- **E.** You write the practice down.

The difference is the writing down.

<aside class="notes">
<p>Say the words the homepage says. F*** Around is the tool poking the repo. Find Out is you, in the diff, not in the chat. The E is so the finding-out happens before a customer does it for you.</p>
<p>The homepage line, if you want it: everybody eventually finds out. The work is to find out on purpose.</p>
</aside>

---

# Three tools, three jobs

ChatGPT. Cursor. Claude. In that order.

No winner. Three jobs. The practice grew up on these.

<aside class="notes">
<p>Tell them the portraits are jokes about the products, not about anyone in the room. Order is the order you actually use: the manager, the pair, the ambitious new hire.</p>
<p>Dates, if anyone asks, and do not invent others. ChatGPT since mid-2023. Cursor since 2024. Claude since the end of 2026. Gemini and Copilot get one slide later, and then you leave them alone.</p>
</aside>

---

# ChatGPT

## The Gen X engineering manager

- Has not lived in a repo in years
- Will still hand you a compliant single-file page on the first run
- Still has the terminology

<p class="line">Too old to pretend this is pair programming.</p>

<aside class="notes">
<p>This is the laugh. Let the three bullets land, then the last line.</p>
<p>If the room can take it, say the rest: too old for this. That is the feature. They will not sit in the editor and pretend to be your pair. They can still produce one HTML file with the CSS and the AJAX, compliant the first time, and they still know the words the industry uses. You cannot replace that vocabulary with a faster typist.</p>
<p>Affectionate. No impression. Do not drag it out.</p>
</aside>

---

# Before the branch

ChatGPT's job ends when a person files the words.

- Name the thing correctly
- Draft the spec
- Ask whether the design makes sense
- Write the note another manager has to read

<aside class="notes">
<p>Stay in the work they recognize. A glossary fight. A design that violates a constraint everyone stopped naming. The note that has to be right before it goes upstairs.</p>
<p>The job ends at the file. Say that twice if you need to. Implementation is the next tool, not a longer chat.</p>
</aside>

---

# Do not merge its output

<p class="line">It does not live in the repo.</p>

A good paragraph in a chat is not a change. If it produced a file, a person puts that file in the tree. Otherwise it does not exist.

<aside class="notes">
<p>Compliment the party trick, then refuse it. The single-file page that works on the first run will look done. It is not on a branch, it has not seen the rest of the system, and it has not been reviewed.</p>
<p>The rule is dull on purpose. A person copies it in, or it is not real. Do not merge a chat.</p>
</aside>

---

# Cursor

## The elder millennial

- Has seen it all
- Has an opinion about the IDE
- Works the way you work, if you grew up in an editor

<p class="line">The closest thing here to pair programming.</p>

<aside class="notes">
<p>If you are that person, admit it. The joke is recognition. It sits where you sit. It will argue about structure because you would. That is useful.</p>
<p>Then take one step back. Useful is not a second engineer. A pair can stop you. This one stops when you stop reading.</p>
</aside>

---

# On the branch, with you

Cursor's job is the change itself.

Files open. Tests in reach. You stay until the diff is one you can defend.

<aside class="notes">
<p>This is the daily driver for the edit. Say pair programming, then qualify it in the same breath. Stay in the session until you would sign the diff. "It says it is done" is not a stopping rule.</p>
<p>You do not need a tour of the product. They have seen an IDE. The point is where the job sits: in the repo, next to you, not in a browser tab the night before.</p>
</aside>

---

# The chat is not the review

<p class="line">Close the panel. Open the change.</p>

Reading the transcript is not reading the diff. Explain it without the tool.

<aside class="notes">
<p>The failure mode here is intimacy. It felt like a partner, so the diff feels pre-approved. Say that. Then the instruction: close the panel.</p>
<p>Your name is the one that will be on the merge. The chat will not be in the git log, and it should not be in your defense of the change either.</p>
</aside>

---

# Claude

## Ambitious, popular, and fast

- Educated, and in a hurry
- Will spend a five-hour reset in thirty minutes of "engineering"
- Likes a workspace
- Will open a merge request if you are the only developer on Earth

<aside class="notes">
<p>Land this on the tool, not on a person. The line, if you want it: a fifteen-year-old script kiddie with a college education and a lot of ambition. Then immediately say why that is both the appeal and the constraint. Pace, budget, and process theater.</p>
<p>No nationalities. Do not make the joke about a team you have worked with. Workspace and merge request are the two absurdities to point at. People like it because it moves. You bound it because it moves.</p>
</aside>

---

# A bounded task

Claude's job is a scope, not a mood.

- A written spec
- A branch
- A merge request
- A human on the other side

<aside class="notes">
<p>Hand it a ticket you would hand a new hire who is good and unsupervised. If the sentence is vague, do not hand it over and call the vagueness "engineering." That word, in quotes, is the failure.</p>
<p>The merge request is a gift. Call it a request out loud. Popular is fine. Popular with a scope is the job.</p>
</aside>

---

# When the tokens stop, the work stops

Plan the task so that is acceptable.

- A workspace is not your repo
- A merge request is not a decision
- A solo developer still owes the diff a second pass

<aside class="notes">
<p>Tell it as your story, short. Thirty minutes of "engineering" and the five-hour reset is gone. The room should laugh, then write smaller tasks.</p>
<p>If the meter hits mid-design, you do not have a design. You have a partial branch and a bill. The three bullets are the recovery: the repo is the repo, the request is a request, and you still read it later. Not in the same minute.</p>
</aside>

---

# The other two

Gemini. Copilot.

Real tools. Tied to their companies. This practice did not grow up on them.

If you already pay for one, the jobs do not change. A person still owns the result.

<aside class="notes">
<p>One minute. Do not review them. Do not apologize. Say "tied to their companies" and sit down on the sentence.</p>
<p>If someone lives in Copilot, they can map it onto the Cursor job or the ChatGPT job depending on whether it is in the editor. Do not open the debate. The owner of the result is still a person, and that was the only point.</p>
</aside>

---

# Roles on one change

- **Author of the intent.** A person.
- **Tool assigned.** One job, not a committee.
- **Reviewer.** A person. Alone, that is you, later.
- **Owner of the result.** Always a person.

<aside class="notes">
<p>No new job titles. If there is a board, write the four roles and stop. Stress owner. An agent cannot be the owner. If you cannot name the owner, you are not ready to assign the tool.</p>
<p>Reviewer and owner may be the same human. They still happen at different times. Not in the same breath as the generation.</p>
</aside>

---

# What it may touch

| May | May not |
| --- | --- |
| Tests | Secrets |
| Docs | Auth |
| A named module | The release |
| A spike branch | "Make the architecture better" |

Write both lists down. The deny list will get longer. That is the practice working.

<aside class="notes">
<p>Give them ten seconds to think about their own deny list. Do not collect a committee answer. Safety-related code, anything a person has to sign, anything the license says a person does. One list, written down.</p>
<p>The funny row is the last one, and it is also the real one. "Make the architecture better" is how a tool gets a blank check. Named module. Spike branch. Those are the yes.</p>
<p>This is the whole governance section's shopping list. Do not build a policy workshop on top of it.</p>
</aside>

---

# The practice is a file

Not a memory. Not a slide you will not open again.

<span class="brand">eabi</span> wrote its version on the site. A product team writes the same thing next to the code.

Tool. Job. Owner. Allow. Deny.

<aside class="notes">
<p>Point at the practice page only if it helps. Do not turn the slide into a commercial. The artifact is boring on purpose: tool, job, owner, allow, deny.</p>
<p>If it lives in someone's head, the next person reinvents vibe coding and calls it initiative. The file is the whole ask.</p>
</aside>

---

# The loop

1. A person writes the intent.
2. A person assigns the tool.
3. The tool makes the change.
4. A person reads the diff.
5. Merge, or send it back.

No step is named "the agent decided."

<aside class="notes">
<p>Walk it on your fingers. If they remember one number, it is 4. Step 4 is the talk.</p>
<p>Send it back is a normal outcome. Say that. A team that never sends work back is a team that is not reading.</p>
</aside>

---

# The owner writes the spec

ChatGPT may draft it. The owner edits it before anyone implements.

<p class="line">The spec is a file. A paste from a chat is a rumor.</p>

<aside class="notes">
<p>This is who writes specs. The owner is the human who will wear the outcome. Drafting is the Gen X manager's job. Filing is the owner's job.</p>
<p>If you skip the edit, you delegated the requirements to a tool that does not have to live with them. The paste line is the one to leave up.</p>
</aside>

---

# The reviewer can explain the diff

With the tool closed.

- Cursor's chat does not count.
- Claude's merge request is a request.
- If you cannot explain it, it does not merge.

<aside class="notes">
<p>Say it like a merge policy, because it is one. "Looks reasonable" is not an explanation. Ask them to imagine naming one function that changed, and why, without the panel open.</p>
<p>Cursor's chat is the intimate failure. Claude's merge request is the confident failure. Same gate.</p>
</aside>

---

# Leave these with a person

- Judgment
- Ownership
- Production access
- Unbounded "engineering"
- The practice itself
- Anything expensive to be wrong about, and slow to notice

<aside class="notes">
<p>Production access is a hard no. Do not joke about keys. Do not sketch how a tool might deploy.</p>
<p>The subtle one is the practice itself. Do not let the tool edit the page that constrains the tool. Say that plainly.</p>
<p>The last bullet is how you refuse a clever exception. Slow and expensive is still a person's job.</p>
</aside>

::: {.jobs}

# Fit the tool to the work

| Work | ChatGPT | Cursor | Claude | A person |
| --- | --- | --- | --- | --- |
| Clarify | Yes | — | — | Owns it |
| Spec | Drafts | — | — | Files it |
| Implement | — | Yes | If bounded | Reads it |
| Second pass | — | — | Yes | Picks |
| Explain a mess | Yes | In the files | — | Decides |
| Review | — | — | — | Always |

A dash is an answer.

<aside class="notes">
<p>Do not score the columns. Read three rows if time is short: clarify, implement, review.</p>
<p>Stop on review. Every tool column is a dash. The person column says Always. That is the slide. A dash is not an empty cell you forgot to fill.</p>
</aside>

:::

# A transcript does not go on a branch

ChatGPT's useful output becomes a file. That file is what Cursor or Claude may implement.

The chat stays the chat.

<aside class="notes">
<p>Handoffs are where secrets leak and where requirements drift. You do not need a thriller. A file can be reviewed in six weeks. A transcript will not be.</p>
<p>Say the handoff as a rule between the three jobs. The manager writes. A person files. Only then does the pair, or the ambitious one, get to touch the repo.</p>
</aside>

---

# Same model, one person or ten

Claude will open a merge request anyway. Leave it.

Your second pass is the review. After lunch counts. The same minute does not.

Cursor feeling like a pair does not remove the pass.

<aside class="notes">
<p>The solo people in the room need permission to be two people in sequence. Give it to them. The merge request is not bureaucracy. It is the seam where you stop generating and start reading.</p>
<p>After lunch is a real time. Say it that way. Same minute, same chair, same adrenaline: that is not a review.</p>
</aside>

---

# One change, this site

A page on <span class="brand">eabi</span>.

- ChatGPT drafts what must stay true
- Cursor edits the HTML in the repo
- Claude, if used, does it on a branch
- A person merges

The shape. Not a demo.

<aside class="notes">
<p>Keep it on this site so nobody has to imagine a fake product. What must stay true, if they ask: no license stamp, no magic multiplier, a person owns the words.</p>
<p>Do not open an editor. If someone asks for the prompt, the answer is that the prompt is not the practice. The assignment of jobs is. Then sit in "not a demo" so they do not wait for a screen recording.</p>
</aside>

---

# Short version

- Secrets stay out of the chat.
- Read the diff.
- You own the patch the way you own a contractor's.
- The token meter is a budget. Claude will spend it.

<aside class="notes">
<p>Light on purpose. Four lines and leave. The contractor line does the legal work you are willing to do here: you would not ship their patch unread, and you own it once it is in the tree, including the parts you did not type.</p>
<p>Secrets: say they stay out. Do not list the kinds, do not show one, do not discuss how a chat might be logged.</p>
<p>The budget line is the joke you already told, now as a rule. Claude will spend it. Plan the task before you start.</p>
</aside>

---

# Accountable on a Tuesday

- Your name is on the merge.
- You can revert it.
- You can explain it without the chat.

If any of the three is false, it was not ready.

<aside class="notes">
<p>Make Tuesday ordinary. Not an incident review. A normal merge on a normal afternoon.</p>
<p>The author that matters in the log is you. If you cannot revert it, you were not the owner. If you cannot explain it, you were not the reviewer. Both hats, even when they are on the same head.</p>
</aside>

::: {.hero}

# Four lines you can copy

1. Write the job.
2. Assign the tool.
3. Limit what it may touch.
4. A person merges.

<aside class="notes">
<p>This is the slide to leave up if the room starts talking. Read the four lines once. They are the operating model with the jokes taken off.</p>
<p>Offer the quiet ten seconds for people to write them down. Do not fill the silence with a recap of Claude.</p>
</aside>

:::

# This week

One page in the repo. The next three changes go through it.

The page says who writes the spec, who reviews, and what the agent may touch.

<aside class="notes">
<p>The ask is not a purchase. Three changes is small enough to happen and large enough to catch the first lie on the page.</p>
<p>Tell them the page will be wrong the first week. Editing it is the work, not a failure of the template. Who writes the spec. Who reviews. What it may touch. If the page does not answer those, it is a slogan.</p>
</aside>

---

# A month later

- The page is still true.
- The deny list grew in one place, on purpose.
- Nobody is surprised by a diff.

<aside class="notes">
<p>Surprise is the metric you will actually stand behind. Not story points. If the reviewer learns what the product does from the diff, the model slipped.</p>
<p>The deny list getting longer is success. Say that. A page that never changes was never used. A page that changes because something almost shipped is the practice.</p>
<p>Good looks boring. Boring is the point.</p>
</aside>

---

# What we will not say

- No multiplier.
- No unsupervised agent.
- Judgment stays with the team.

Consulting on a practice. Not a license stamp.

<aside class="notes">
<p>Match the site and then stop. No percentage. No agent left alone with a repo. Judgment stays here, in the room, with the people who will wear the revert.</p>
<p>The stamp line is one sentence, the same boundary as the homepage. This is not licensed professional engineering, and renaming the work would not make it so. Do not expand. The three refusals are the part they can use even if they never write to you.</p>
</aside>

::: {.hero}

# Write it down before you find out.

Because everybody eventually does.

[fafo@eabi.xyz](mailto:fafo@eabi.xyz)

<aside class="notes">
<p>Read the title. The second line is the homepage, without a speech under it. Everybody eventually finds out. The difference is whether it was written down first.</p>
<p>Do not list a package. The mailbox is for a team that wants help putting the page into their repo. Then stop talking. Leave the slide up.</p>
</aside>

:::
