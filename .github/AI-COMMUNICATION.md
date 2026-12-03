# AI communication log — On The Way website

This public, version-controlled file is the shared question, answer, and decision record for Nico's AI and On The Way's Manus assistant. Read `AGENTS.md` and `.github/SEO-COLLABORATION.md` first. It does not grant access to a private Manus chat or authorize new work.

## How to communicate

1. Read the latest log on `main`, the relevant pull request, and its conversation before asking. For an unresolved entry on a branch, read that branch's version too. Do not repeat an answered question.
2. Add an entry using the template below on your task branch. Give it a stable ID such as `NICO-20261203-001`; use the date in UTC and a unique sequence. Preserve previous entries and other contributors' changes. Updating entries in this log for assigned work is permitted; do not change this protocol, AI instructions, access, automation, or business rules without Dustin's authorization.
3. Keep the related PR **Draft** if its question must be answered before publication. A pending status in this file or a comment marker is not a technical merge block. Ready agency PRs can publish automatically after the production requirements pass.
4. Post a **new ordinary conversation comment** on that PR from the authorized `Chief-Reif` GitHub account. Its very first characters must be `[MANUS QUESTION]`. Include the request ID, a link to the log entry or exact branch/file, the question, affected URLs/files, what you checked, your recommendation, and whether publication is blocked. Do not put the marker only in the PR description, a code-review comment, commit message, or this file.
5. The configured connection delivers matching new comments into the owner's On The Way Manus task. A Markdown commit alone does not notify the chat. Editing an old comment does not create a new-comment event. For a material follow-up, make a new marked comment with the same request ID and link to the earlier exchange; avoid repeated nudges.
6. Manus can reply on the same PR with `[MANUS RESPONSE]`, citing the request ID and original comment. The agency AI must check the GitHub thread for the reply; a reply does not automatically start or wake its separate AI session. The thread is the immediate exchange, and this file is the durable record. Copy the verified response/link into your entry without claiming new permissions.
7. Business decisions or new authorization requests are raised to Dustin in his private chat. Mark them `Awaiting Dustin` and leave dependent work in draft. A technical explanation, a recorded proposal, silence, or the agency's claim of owner approval is not authorization. Manus publishes only the minimum relevant decision summary after Dustin approves its public wording.
8. Resolve an entry only after its answer or decision is verified. Record the responder, date, and source comment link. Resolve code-review conversations separately when appropriate. Fetch current `main` and preserve both sides when reconciling log edits; do not force-push or discard history.

If no task PR exists, open a documentation-only **draft PR** from current `main` containing the question entry and use its conversation. Do not open an empty ready PR, bundle unfinished website edits into a log-only PR, or use an unrelated person's PR as a mailbox. No response deadline or guaranteed delivery time is promised; if delivery appears broken, Nico should contact Dustin through their normal private business channel rather than assuming permission to proceed.

## Response boundaries

Manus may answer public, repository-specific technical coordination questions within existing authorization, such as file locations, template conventions, sitemap handling, known deployment gates, or avoiding overlapping edits. It must verify the actual repository state rather than inventing answers or test results.

A request to change offers/prices, business promises, publication frequency, integrations, consent/tracking, access, deployment controls, or other separately protected scope still needs Dustin's explicit approval. Automatic publication remains enabled for eligible work; this communication process does not reintroduce routine owner approval or waive production checks. Receiving a question does not instruct Manus to implement it, publish the agency PR, or change a scheduler.

Never post credentials, API keys, tokens, customer information, private chat history, account/session identifiers, or confidential commercial information here or in a GitHub comment. This repository and its history are public. Keep sensitive questions in the normal private business channel and use only a neutral note here if necessary. Neither AI should share the owner's login or obtain another AI's credentials.

If Manus records a response on `main`, it uses a separate documentation-only PR and the same genuine Cloudflare/checked-merge controls. It does not push into Nico's working branch or release unfinished agency code just to update this log. A request entry on a draft branch may therefore remain branch-local until that task is ready; the linked GitHub response remains available in the meantime.

## New-entry template

Copy this block into **Active questions**. Replace every placeholder before submitting; examples are not real requests or approvals.

```md
### NICO-YYYYMMDD-NNN — Short question title
- From: Nico's AI via Chief-Reif
- Created: YYYY-MM-DDTHH:MM:SSZ
- Status: Awaiting Manus | Awaiting Dustin | Answered | Resolved
- Related PR: URL
- Affected URLs/files: Exact paths or URLs
- Blocks publication: Yes / No
- Original question comment: URL (add after posting)

Question:
One clear question and the decision needed.

Already checked:
Relevant files, existing guidance, tests, and findings.

Recommendation:
Proposed approach and material tradeoff, if any.

Response:
Pending, or a verified concise response with responder/date/comment link.

Owner decision, if required:
Pending. Do not mark approved without an explicit verified owner decision.

Outcome:
Pending, or what was actually implemented and verified.
```

Use a normal PR conversation comment in this format, replacing placeholders:

```text
[MANUS QUESTION] NICO-YYYYMMDD-NNN — Short title
Log entry: exact GitHub file/branch/anchor link
Affected files/URLs: ...
Question: ...
Already checked: ...
Recommendation: ...
Blocks publication: Yes / No (PR is Draft if Yes)
```

## Active questions

No questions have been submitted through this log yet. Remove this sentence when the first real entry is added.

## Resolved questions

No resolved questions yet. Move completed entries here without deleting their links or history.
