# Website collaboration

Production repository: `Dunkens/callontheway-website`.
Production website: https://www.callontheway.com.
Production branch: `main`, deployed by the existing Cloudflare Pages integration.

## Agency changes

Use your own GitHub account. Start each change from current `main`, create a separate branch (for example `seo/page-title-update`), and open a pull request into `main`. Describe the affected URLs, purpose, changed files, and validation results. Do not push directly to `main`.

Review the Cloudflare Pages branch preview before requesting approval. A successful Cloudflare deployment is required, but it is not a substitute for checking content, layout, mobile behavior, links, canonical URLs, metadata, schema, redirects, and sitemap behavior as applicable. Preview deployments should remain excluded from search indexing. Do not submit real customer forms or trigger live lead/marketing events during preview checks.

The repository owner (`@Dunkens`) is the code owner for every file. Agency changes require the owner's approving review. New reviewable commits dismiss stale approvals, and the latest push requires a separate approver. Resolve review conversations before merging. Use a squash merge after the reviewed head and checks are confirmed, delete the completed branch, and verify the affected production URLs after deployment.

## Scope and coordination

Routine SEO work may cover approved page copy, headings, titles/descriptions, contextual internal links, structured data, and other agreed technical SEO improvements. Repository collaborator access is not limited to these files: this scope is an operating agreement, while the owner review gate protects publication to `main`.

Obtain separate owner authorization for changes to lead forms, secure submission endpoints, consent, tracking tags/events, backend integrations, navigation/design, deployment settings, DNS, or business offers. Do not add secrets to source code, workflow files, pull requests, or logs. GitHub write access does not authorize obtaining or sharing credentials. GitHub, Cloudflare, domain, and billing ownership remain with On The Way.

Preserve the existing static HTML/CSS architecture and current header/footer/navigation. Coordinate blog and Learning Center topics with On The Way's existing weekday blog and Monday guide publication process to avoid duplicated intent and concurrent edits. New or changed indexable URLs must have appropriate canonical and sitemap handling; redirects and removals require review.

## Owner-operated daily publication

The existing owner-authorized scheduled content process remains permitted to publish its own narrowly scoped content pull requests after all established editorial, image, exact-scope, QA, Cloudflare, and live-verification gates. The owner has a pull-request-only bypass of the human-review ruleset because GitHub does not allow authors to approve their own pull requests.

This exception is not granted to agency collaborators and must never be used to publish an agency-authored or agency-modified pull request without owner review. Verify author and all PR commit authors before using it. If provenance is ambiguous, stop. If the GitHub CLI requires `--admin` to use this owner review exception, use it only for the verified owner-generated scheduled content PR after every gate passes; never use it to bypass a failed or missing Cloudflare check.

A separate production-gates ruleset has no bypass actors. It continues to require pull requests, the current Cloudflare Pages check from the Cloudflare GitHub App, an up-to-date branch, resolved review conversations, and blocks force pushes and deletion of `main` for everyone. Do not weaken either ruleset to get a release through.
