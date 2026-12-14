# paradox-ai-modding (Magistairs fork)

Adds Europa Universalis V to JDeffner's paradox-ai-modding plugin and contributes it upstream. Design: [docs/design/product.md](docs/design/product.md), stack: [docs/design/stack.md](docs/design/stack.md).

## Rules

- Be critical: say plainly when a better option exists, and point out what the user forgot.
- Talk to the user in the language they write in, question and button text included. Write documents, issues and PRs in `en`.
- Keep features inside the current milestone.
- Every change goes through an issue and a PR. Never push to `main`.
- Follow CONTRIBUTING.md: every technical claim is verified against an installed build's files or dumps, with path, build and date. Never from memory or the wiki.
- EU5 evidence lives in `~/paradox-evidence/eu5/<build>/`, read-only, never committed (the repository is public). Missing evidence: stop and name the file the user must copy.
- `gh` must target `Magistairs/paradox-ai-modding` (`gh repo set-default`), never the `upstream` remote. Upstream PRs are opened only by the user.
- Keep upstream-bound changes free of tgma files (`.tgma/`, `docs/design/`, this file).
