# Not so evil patterns web edition

Use uv with Python 3.12 or newer. From this directory, run

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked ty check
uv run --locked pytest
```

## Local preview

From `website/`, build into the repository's `dist/` directory and serve it on loopback.

```sh
uv run --locked notsoevil-site build
uv run --locked python -m http.server 8000 --bind 127.0.0.1 --directory ../dist
```

Open http://127.0.0.1:8000/. For an existing local Nginx installation, place this block
inside `http` and use the absolute path printed by the build. Load Nginx's `mime.types`
in `http` so CSS and JavaScript get the correct content types.

```nginx
server {
    listen 127.0.0.1:8080;
    server_name localhost;
    root /home/supermiaw/book-not-so-evil-patterns/dist;
    index index.html;
    location / {
        try_files $uri $uri/ =404;
    }
}
```

Check the configuration with `nginx -t`, start Nginx or reload it with `nginx -s reload`,
then open http://127.0.0.1:8080/.

The CLI defaults to the parent repository and its dist directory. Use --source to choose another book.
Each build requires a new or empty output directory. The generator validates the Contents table,
chapter metadata, reading order and internal links before writing files.

For another preview, use `uv run --locked notsoevil-site build --output "$(mktemp -d ./preview.XXXXXXXX)"`.

## GitHub Pages after author approval

1. Review the local edition and the workflow. Once the workflow is on `main`, choose
   **Settings → Pages → Build and deployment → Source → GitHub Actions**.
2. In **Settings → Environments**, restrict `github-pages` to `main` and configure any required reviewers.
3. Push a commit to `main` to trigger the build and deployment. The workflow does not run
   lint or unit tests, and does not use tags or manual dispatch.
4. Open the deployment URL and verify the cover, chapter links and sitemap.

The workflow passes the checked-out commit timestamp as `--updated-at` for the cover.
The same relative-time display as the chapters is used, with a UTC timestamp on hover.
Local previews omit the date unless it is explicitly supplied; in a local Git checkout,
use `uv run --locked notsoevil-site build --updated-at "$(git log -1 --format=%cI)"`.

The workflow passes the full Pages base URL as --site-url, including any project
path. This enables canonical links and the sitemap reference in robots.txt. Local builds use relative
links and omit public URLs. The footer assumes https://github.com/SuperMiaw/book-not-so-evil-patterns
and the main branch. Override the repository with --repository.

For a future custom domain, verify ownership in the account's Pages settings and set
the repository's **Pages → Custom domain**. At the DNS provider, point a subdomain
with a CNAME to the account's `github.io` hostname without a project path. For an apex
domain, use the [current GitHub Pages address records](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).
After the DNS check and certificate issuance, enable **Enforce HTTPS** and push a commit to `main` to refresh canonical URLs and the sitemap.
