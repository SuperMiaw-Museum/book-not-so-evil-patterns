# Website agent instructions

Scope: website/ and the authorized GitHub Pages workflow only. Root editorial rules remain binding for source inputs. Treat ../patterns/, ../README.md, ../assets/, ../LICENSE and ../PROMPT.md as read-only. Never edit or normalize Markdown sources, dates, ordering or jokes. Do not initialize Git, run Git commands, commit, push, publish, activate Pages, modify DNS or install system packages.

## Python
- Use uv for environment, dependencies and lockfile, uv_build for packaging, argparse and a project script notsoevil-site. Keep source in src/notsoevil_site/ and tests in tests/. Use a stable supported Python version and minimal compatible dependencies; no database, no server framework.
- Use uv run for checks: ruff check ., ruff format --check ., ty check, pytest. Ruff line length 120. Keep code, comments, UI, logs and documentation in English. Use focused tests, no speculative layers. Include uv.lock and concise README with actual prerequisites and commands. Do not install system tools; uv dependency resolution/sync for this project is authorized.
- Build output is disposable dist/ at repository root; do not touch unrelated paths. No Git operations. Distinct from persistent data. Build from read-only source, with useful errors.
- Follow specs/web-publication.md. Preserve source text semantically and render HTML server-side at build time. Prefer no external runtime dependencies, self-hosted CSS/JS and the original cover mascot without an additional logo or seal. If using Lucide, use an appropriate icon with attribution/license as needed; no CDN runtime.
- GitHub Actions official actions and official Astral uv action only where feasible; least privileges. Prepare workflow but do not deploy.
