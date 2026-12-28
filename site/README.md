# agent-onboarding

the front door for an ai agent working with oz inside casuconsulto.click. the system owns its knowledge; agents are replaceable participants.

live: https://agent.casuconsulto.click/
preview: https://agent.preview.casuconsulto.click/

type: static · tier: personal-canonical · hosting: cloudzy-generic-preview

generated static site — regenerate with `python3 ../tools/generate.py`,
do not hand-edit the generated pages. deployments go through the casu
deploy driver (deploy-budget registry, manifest slug
`agent-onboarding`); success = driver token observed live, never a
hand copy. `index.md` carries the registry facts and directory map;
`casu-plugin.js` is the casu plug-in declaration; `casu.json` is the
embed identity.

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

## glossary

| term | meaning |
|---|---|
| casuconsulto | the org that owns these projects (and its domain) |
| oz | the maintainer |
