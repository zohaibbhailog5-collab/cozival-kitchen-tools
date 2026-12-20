# Cozival Free Kitchen Tools

Seven original, free tools for everyday kitchens, designed for US visitors. No server,
API key, dependencies, tracking scripts or account needed to use the tools.

## What's included

- Weekly meal planner: editable 7-day, 3-meal plan, browser saving, print and clear.
- Grocery list generator: categorized, deduplicated checklist, browser saving and print.
- Cups to grams converter: estimates using seven common ingredient densities.
- Recipe serving calculator: rescales numeric, decimal and fractional quantities.
- Kitchen measurement converter: US customary and metric volume, weight and °F/°C.
- Food storage guide: selected entries from FoodSafety.gov; refrigerator guidance and freezer quality guidance.
- Kitchen cleaning checklist: daily, weekly and monthly tasks, browser saving and print.

Each tool has its own crawlable HTML page and description. The site uses native HTML,
CSS and JavaScript, US English, relative asset paths, responsive styles, and contextual
links to https://cozival.com/. No third-party ads, tracking or libraries are loaded.
Saving uses localStorage, which depends on browser permissions; printing is an alternative.

## Publish on GitHub Pages (no command line needed)

1. Create a free GitHub account at https://github.com/signup. Verify your email.
2. Go to https://github.com/new and create a **Public** repository called
   **cozival-kitchen-tools**. Select Add a README file so the main branch is created.
3. Extract the ZIP file on your computer. Open the extracted folder. It contains
   `site/`, `build.py`, `generate.py`, `README.md`, `tests/`, and `.github/`.
4. In your repository, click **Add file → Upload files**. Drag the contents
   (not the ZIP and not an enclosing folder) into the upload area and commit to main.
   The workflow must be at `.github/workflows/pages.yml`. If hidden folders are not
   included, show hidden files in Windows File Explorer or use Add file → Create
   new file and type that full path, then paste the workflow contents and commit.
   If prompted about replacing README.md, keep the one included here.
5. Go to **Settings → Pages**. Under Build and deployment, set Source to
   **GitHub Actions** (not Deploy from a branch).
6. Open the **Actions** tab, select **Publish Cozival Kitchen Tools**, and choose
   **Run workflow** on main. The workflow builds the site and publishes it.
   If the initial push run failed because Pages was not yet configured, rerun
   after completing step 5. Check the green checkmark for the latest run.
7. Open **Settings → Pages** and use the published URL. It should look like
   `https://YOUR-USERNAME.github.io/cozival-kitchen-tools/`.

Official instructions: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

## Verify after publishing

- Open the site on desktop and mobile; try all seven tools.
- Open the published URL ending in `/sitemap.xml`; there should be eight absolute URLs.
- Inspect a page's HTML and confirm its canonical points to the actual GitHub Pages
  URL, not a placeholder or Cozival's main domain.
- If desired, verify a URL-prefix property in Google Search Console for the exact
  GitHub Pages project URL and submit its sitemap. A project site's own robots.txt
  is not the host-level robots.txt; the sitemap can be submitted directly.
- Keep the site useful and maintained. The links to Cozival are attribution and
  relevant navigation, not a guarantee of increased rankings or indexed backlinks.

## Preview or build locally

Double-click `site/index.html` for a basic preview. Local file URL storage behavior
varies by browser; for a more reliable preview, run:

    python -m http.server 8000 --directory site

Then open http://localhost:8000/.

The workflow calls `build.py` using the real base URL returned by GitHub's Pages
configuration action. It copies the static site to a fresh output directory and
generates its canonical and Open Graph URL metadata, sitemap.xml and robots.txt.
No identity or domain placeholders go into published pages.

To test a build yourself with a URL you control:

    python build.py --base-url https://YOUR-USERNAME.github.io/cozival-kitchen-tools/ --output _site

Open `_site/index.html` or serve it using the command above with `--directory _site`.
Do not publish the example address. The output directory must not already exist.

## Maintenance

Edit individual HTML pages in site/, shared CSS and JS in site/assets/, or change
generate.py and run it to regenerate all HTML pages. Regeneration overwrites
manual HTML edits. Every push to main triggers deployment.

## Tests

Run `node tests/calculations.cjs` for dependency-free numerical tests.
Run `node tests/smoke.cjs` with Playwright installed and a working Chromium binary
(set CHROMIUM_PATH if needed) for browser-level integration checks.

## Accuracy and privacy

Ingredient weights are approximations, not laboratory measurements. For food safety,
the guide assumes proper handling and the temperatures specified on the page.
Consult the original government resource:
https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts

There is no application server or account; saved content remains in local browser
storage and can be cleared. Hosting-provider logging is outside the tool's control.

Brand: Cozival. The code does not include external artwork, commercial assets or
third-party analytics. No license is asserted for the Cozival brand.
