# AC215 Student Projects

A [Quarto](https://quarto.org) website that shows the final projects from AC215 and
CSCI E-115. Each team adds its project page with a pull request. GitHub Actions checks
every pull request, and publishes the site to GitHub Pages after each merge to `main`.

Site: <https://harvard-iacs.github.io/ac215-projects/>

**Prototype:** every project in `projects/` is a fictional sample, and a `noindex` tag
keeps search engines out.

Students: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Preview on your computer

```bash
quarto preview                      # builds the site, opens it, reloads on save
python3 scripts/check_projects.py   # the pull-request check (needs PyYAML)
```

Any Quarto from 1.8 on works. The workflows pin 1.11.9.

## Folder structure

```
_quarto.yml                  site settings; navbar has one entry per course and term
index.qmd                    home page: latest term's projects, then past terms
about.qmd                    About page
submit.qmd                   "How to submit" page; shows CONTRIBUTING.md
theme.scss                   colors, fonts, card and project-header styles
_partials/title-metadata.html  project header: team with GitHub/LinkedIn icons, course, date, cover
projects/
  ac215-fall-2025/           one folder per course and term
    _metadata.yml            term name and showcase date, shared by every page in the folder
    index.qmd                term page: project cards with a tag filter
    docket/                  one folder per project
      index.qmd              the write-up (front matter + text)
      cover.jpg              card and header image
      architecture.png       other images used by the page
_template/                   what students copy: index.qmd, cover.png, architecture.png
CONTRIBUTING.md              student instructions
.github/
  pull_request_template.md   checklist on every pull request
  workflows/check.yml        pull requests: check script, render, attach the built site
  workflows/publish.yml      merge to main: render, deploy to GitHub Pages
scripts/
  check_projects.py          checks folders, front matter, placeholders, image paths and sizes
  check_pull_request.py      checks that a student pull request changes one project folder
  make_sample_images.py      draws the sample images; delete it with the samples
```

## Deployment

The repository is `Harvard-IACS/ac215-projects` (public). GitHub Pages builds from
GitHub Actions (*Settings → Pages → Source: GitHub Actions*): every push to `main` runs
*Publish site*, which renders the site and deploys it. To deploy again without a
change, run `gh workflow run publish.yml`.

Two repository settings are worth knowing:

- To require the check before merging: *Settings → Rules → Rulesets → New branch
  ruleset*, target the default branch, turn on *Require a pull request before merging*
  and *Require status checks to pass*, and add the check named `check`.
- GitHub does not run workflows on a first-time contributor's pull request until a
  maintainer selects *Approve and run workflows* on it. The setting is under
  *Settings → Actions → General → Approval for running fork pull request workflows from contributors*.

## Review a submission

- The *Check pull request* run must pass.
- A student pull request may change files in only one project folder. When two open pull
  requests change the same folder, the check fails on the newer one. Close the newer one,
  or ask the team to push its changes to the older one. If you close the older one
  instead, re-run the newer one's check (*Re-run all jobs*).
- To see the page before merging, either run `gh pr checkout <number>` and `quarto preview`,
  or download the `site-preview` artifact from the run's summary page and open `index.html`.
- Confirm the checklist in the pull request, then merge. The site updates in a few minutes.

## Start a new term

1. Create `projects/<course>-<term>/` (for example `ac215-fall-2026`) with an
   `index.qmd` and a `_metadata.yml`: copy both from an earlier term, then change the
   title, description, term name, showcase date and `course-url` (the course website,
   linked from the credit line on every project page).
2. Add the term at the top of the *Projects* menu in `_quarto.yml`.
3. In the home page `index.qmd`, change the three lines marked `# latest`.

## Remove the samples

Delete the eight sample project folders under `projects/`, the `announcement` block and
the robots `noindex` line in `_quarto.yml`, and `scripts/make_sample_images.py`. Keep the
term folders you will use.

## Why it is built this way

- Project links use Quarto's `other-links` field, because Quarto keeps those URLs as
  written. Other front-matter fields go through Pandoc's Markdown reader, which turns
  `--` in a URL into an en dash and `@name` into a citation.
- On phones, Quarto hides the right margin, where the project links are. A rule in
  `theme.scss` shows them as buttons at the end of the page.
- Only `.qmd` files are rendered (`project: render` in `_quarto.yml`), so README.md and
  CONTRIBUTING.md stay GitHub-only. `submit.qmd` includes CONTRIBUTING.md, so the
  student instructions exist in one place.
