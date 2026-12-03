# Website collaboration

Production repository: `Dunkens/callontheway-website`.
Production website: https://www.callontheway.com.
Production branch: `main`, deployed by the existing Cloudflare Pages integration.

## Agency changes: automatic publication

On December 2, 2026, Dustin authorized Nico's website changes to publish automatically without waiting for an owner approval. Nico's accepted GitHub account is `Chief-Reif` (user ID `271337796`). Use that authorized account, start each change from current `main`, create a separate branch, and open a pull request into `main`. Do not push directly to `main`.

Keep a pull request in draft while work or validation is incomplete. A non-draft, same-repository `Chief-Reif` pull request targeting `main` is eligible for automatic squash merging once the production requirements pass. Opening it as ready, or marking it ready for review, is a publication request: there is no manual owner-approval waiting period. Describe the purpose, affected URLs/files, validation results, and any remaining limitations before doing so. To withdraw a release, return the PR to draft or close it before it merges.

The workflow `.github/workflows/nico-auto-publish.yml` handles eligible requests using GitHub's built-in temporary workflow token, not an owner's credential or a stored personal token. It refreshes eligible branches after `main` changes without force-pushing. Conflicts, missing/failed Cloudflare checks, stale branches, and unresolved conversations remain blockers. The owner can disable this workflow and re-enable the retained owner-review ruleset to restore manual approval.

Review the Cloudflare branch preview and validate content, desktop/mobile layout, links, canonical URLs, metadata, schema, redirects, sitemap behavior, and affected integrations before marking a PR ready. A successful Cloudflare build is required, but is not editorial or integration QA. Preview deployments should remain excluded from search indexing. Do not submit real customer forms or trigger live leads/marketing events during preview checks.

`@Dunkens` remains the code owner for every file. CODEOWNERS may generate optional review requests, but owner approval is no longer a merge requirement. The previous owner-review ruleset is retained disabled; there is no need for its old owner-only review bypass. The separate production-gates ruleset remains active with no bypass actors: it requires a PR, the Cloudflare Pages check from the designated Cloudflare GitHub App, an up-to-date branch, resolved conversations, and blocks force pushes and deletion of `main`. Never manufacture checks or weaken these gates to get a release through.

After merging, the existing Cloudflare production deployment publishes the updated `main`. Verify the affected production URLs and assets after deployment; do not claim a PR check proves the production deployment or live form works. Completed same-repository PR branches are deleted automatically when GitHub permits deletion.

## Scope and coordination

Automatic publication removes the manual approval step; it does not authorize unrelated work or override the assigned task. Routine agency SEO work may cover assigned page copy, headings, titles/descriptions, contextual internal links, structured data, and agreed technical SEO improvements. Collaborator access is not file-scoped. These operating boundaries are instructions, not a technical file-level approval gate.

Obtain separate owner authorization for changes to lead forms, secure submission endpoints, consent, tracking tags/events, backend integrations, navigation/design, deployment settings, DNS, access, automation, or business offers. Do not add secrets to source code, workflow files, pull requests, or logs. GitHub write access does not authorize obtaining or sharing credentials. GitHub, Cloudflare, domain, and billing ownership remain with On The Way.

Preserve the existing static HTML/CSS architecture and current header/footer/navigation. Coordinate blog and Learning Center topics with the existing weekday blog and Monday guide publication process to avoid duplicated intent and concurrent edits. New or changed indexable URLs need appropriate canonical and sitemap handling; redirects and removals need separately assigned scope.

## AI questions and shared record

Use `.github/AI-COMMUNICATION.md` for public questions, verified replies, decision summaries, and status. Follow its request-ID/template instructions. A new ordinary PR conversation comment from `Chief-Reif` beginning `[MANUS QUESTION]` notifies the owner's Manus task; Markdown edits alone do not. Manus replies with `[MANUS RESPONSE]` in the same thread, which Nico's AI must check. Keep a PR in draft if the answer is required before publication. This communication route does not grant new authorization, change the content schedule, or pause ready PRs automatically. Keep secrets, customer data, private chat history, and confidential business information out of the public log and comments.

## Owner-operated daily publication

The existing owner-authorized scheduled content process continues to publish its own narrowly scoped content PRs after its editorial, source, image, exact-scope, QA, Cloudflare, and production-verification gates. Its weekday blog and Monday Learning Center cadence is unchanged. The agency auto-publish workflow is author-scoped and does not take over these owner-generated PRs.

Owner-operated publication no longer needs the old human-review exception. Use an ordinary checked squash merge of the exact reviewed head, preserve agency work when updating from latest `main`, and never use `--admin`, alter rules, force-push, or fabricate checks to bypass a production blocker. If provenance or final scope is ambiguous, leave the PR open and report the blocker.
