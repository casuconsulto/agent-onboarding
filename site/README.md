# agent-onboarding

the front door for an ai agent working with oz inside casuconsulto.click. the system owns its knowledge; agents are replaceable participants.

live: https://agent.casuconsulto.click/
preview: https://agent.preview.casuconsulto.click/

type: static · tier: personal-canonical · hosting: cloudzy-generic-preview

static site, no build step unless a build script sits beside this file.
deployments go through the casu deploy driver (deploy-budget registry,
manifest slug `agent-onboarding`); success = driver token observed live, never a
hand copy. agents: read `index.md` first where present — it carries the
registry facts and directory map. casu plug-in declaration: `casu-plugin.js`
where present; embed identity: `casu.json` where present.

this directory is the generated static site face; the repo root (`../README.md`, `../SPEC.md`) carries the system docs, content, and tests.

## files

```
WELCOME.md
WELCOME.txt
audit
authority.json
authority.txt
casu-plugin.js
casu.json
exports
favicon.svg
icon-192.png
icon-512.png
index.html
index.md
knowledge
manifest.txt
manifest.webmanifest
map.json
og-image.png
packs
projects
proposals
search-index.json
state
vercel.json
welcome.json
```

readme generated 2026-12-21 (casu doctor missing-docs batch) from
verified registry + index.md facts; edit freely, facts over prose.
