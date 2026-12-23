---
name: publish-site
description: Publish the Kitar Tenaga website to Cloudflare. Use only when the team has asked to publish.
---

# Publish the website

1. Confirm the team asked for this change to go live.
2. Open `submission/web/public/index.html` locally. Click through every step at phone and desktop width, and check for browser errors.
3. From `submission/web`, run `wrangler deploy --dry-run`, then `wrangler deploy`.
4. Wait a few seconds, then compare the live page with the local file and click through it again.
5. Note the change and the version id in `submission/draft.md`.

If the live page is wrong, tell the team at once. `wrangler rollback` returns to the previous version.
