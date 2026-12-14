---
id: deploy-switch-pattern
kind: procedure
tier: public
status: accepted
asserted_by: oz
reviewed_by: oz
created: 2026-12-14
updated: 2026-12-14
sources: [oz rulings 2026-12-12/13 middleware pattern + born-preview]
supersedes: []
---
# deploy + switch pattern

every project: canonical subdomain fronted by a vercel shell rewriting
to the ssr layer, which asks the budget api for prod/preview mode per
request. preview mode serves the preview origin with a badge;
?env=preview|prod is a per-visitor override; fails open to prod.
new projects deploy prod+preview and are born on preview; flipping the
switch to prod is oz's deliberate release act, never the operator's.
if oz tells you to flip or deploy, that is his call being exercised:
confirm scope, then the operator executes via the deployment driver.
deploys are the operator's job, never oz's step. a deploy counts as
successful only when its driver-minted token is observed live.
