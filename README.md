# Raj Homes Website

Production-ready static site for deployment on Netlify or Vercel directly from GitHub.

## Included Production Setup

- `index.html` as root entrypoint for static hosting
- SEO and social tags (Open Graph, Twitter, canonical)
- JSON-LD business schema
- Accessibility improvements (skip link, menu button semantics)
- Resilient JS fallback for browsers without `IntersectionObserver`
- Host configs:
  - `netlify.toml`
  - `vercel.json`
- Crawl and metadata files:
  - `robots.txt`
  - `sitemap.xml`
  - `site.webmanifest`
  - `favicon.svg`
- Custom `404.html`

## Deploy to Netlify (via GitHub)

1. Push this repo to GitHub.
2. In Netlify, choose **Add new site** > **Import an existing project**.
3. Select your GitHub repo.
4. Build settings:
   - Build command: *(leave empty)*
   - Publish directory: `.`
5. Deploy.

Netlify will automatically use `netlify.toml`.

## Deploy to Vercel (via GitHub)

1. Push this repo to GitHub.
2. In Vercel, choose **Add New...** > **Project**.
3. Import the GitHub repo.
4. Framework preset: **Other**.
5. Build and output settings:
   - Build Command: *(leave empty)*
   - Output Directory: *(leave empty)*
6. Deploy.

Vercel will automatically use `vercel.json`.

## Before Go-Live

Update these values to your final production domain if different:

- Canonical and OG URLs in `index.html`
- `Sitemap:` line in `robots.txt`
- `<loc>` entry in `sitemap.xml`

## Local Preview

Open `index.html` directly, or run any static file server from repo root.

Example:

```bash
python3 -m http.server 8080
```

Then open `http://localhost:8080`.
