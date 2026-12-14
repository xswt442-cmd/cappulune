# Cappulune

Cappulune is a personal, coffee-inspired color palette project. Design decisions belong to the maintainer.

- Preserve approved assets in `logo/` and the license. Do not finalize draft colors, names, roles, formats, or platform support without approval.
- `logo/` is the source for approved artwork. Keep matching sets, use the 1024 px PNG as the resize source, and prefer direct references. Its English `README.md` documents the files.
- Inspect current files before editing. Keep changes focused; do not introduce frameworks, generators, schemas, or CI without a concrete need.
- Use `testplace/` for local experiments, previews, and working notes. Keep secrets and machine-specific files out of Git.
- Check the actual result of each change. For color work, inspect visual appearance and relevant contrast; do not claim unverified accessibility.
- Keep documentation proportional to the work. Brand writing may be expressive; technical claims must be accurate. Use the local skills when relevant.
- Both `dev` and `main` allow direct commits and pushes when authorized for the task. PRs are optional. Use concise Conventional Commits such as `feat(palette): add approved cream colors`; split unrelated changes when useful. Do not commit local experiments, credentials, or unrelated files. Do not change branches or remote state without authorization.

See [engineering notes](.github/engineering/README.md).
