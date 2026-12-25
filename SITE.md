# Searchable Awesome Tesla directory

The companion website is a dependency-free, static directory built from the same canonical catalog as the README. It supports full-text search, category, platform, price, access, open-source, reviewed and recently-added filters; all entries render without JavaScript. No Tesla account, cookies, analytics code or other third-party script is used by the site. Hosting providers and linked sites may have their own logging and policies.

## Publishing on GitHub Pages

The static site and deployment workflow are in this repository. GitHub Pages must be enabled by a repository administrator before the workflow can publish publicly.

1. Open [Settings → Pages](https://github.com/rjohnson3/awesome-tesla/settings/pages).
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Open [Actions → Publish directory](https://github.com/rjohnson3/awesome-tesla/actions/workflows/pages.yml) and choose **Run workflow** on the default branch.
4. Confirm the deployment succeeded. The expected project URL is https://rjohnson3.github.io/awesome-tesla/ (GitHub may report a different configured URL).

Subsequent default-branch changes deploy automatically when Pages is enabled. See [GitHub's Pages instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Local preview

From a checkout of the repository:

```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/ in a browser. The website's JSON download is generated from `data/resources.json`; the site can also be served by any static web host.

Only modify the canonical catalog and site source files; the build regenerates `README.md`, `docs/index.html`, and `docs/resources.json`.
