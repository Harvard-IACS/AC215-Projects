# AC215 Student Projects

A [Quarto](https://quarto.org) website that shows the final projects from AC215 and
CSCI E-115. Each team adds its project page with a pull request. GitHub Actions checks
every pull request, and publishes the site to GitHub Pages after each merge to `main`.

Site: <https://harvard-iacs.github.io/AC215-Projects/>

The site starts with Fall 2026. Projects from 2021 to 2025 stay on the IACS publication
on Medium, linked from the *Projects* menu and the home page. A `noindex` tag keeps
search engines out until launch (see *Launch*).

Students: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Preview on your computer

```bash
quarto preview                      # builds the site, opens it, reloads on save
python3 scripts/check_projects.py   # the pull-request check (needs PyYAML)
```

Any Quarto from 1.8 on works. The workflows pin 1.11.9.

## Folder structure

```
_quarto.yml                  site settings; Projects menu: this site's terms, then Medium links
index.qmd                    home page: featured projects, the latest term's projects, earlier years
about.qmd                    About page
submit.qmd                   "How to submit" page; shows CONTRIBUTING.md
theme.scss                   colors, fonts, card and project-header styles
_partials/title-metadata.html  project header: team with GitHub/LinkedIn icons, course, date, cover
projects/
  ac215-fall-2026/           one folder per term, shared by AC215 and CSCI E-115
    _metadata.yml            term name, course-url and showcase date, shared by the folder
    index.qmd                term page: project cards with a tag filter
    <project>/               one folder per project, added by the team's pull request
      index.qmd              the write-up (front matter + text)
      cover.png              card and header image, plus other images used by the page
example/                     fictional example of a finished page, linked from How to submit
_template/                   what students copy: index.qmd, cover.jpg
CONTRIBUTING.md              student instructions
.github/
  pull_request_template.md   checklist on every pull request
  workflows/check.yml        pull requests: check script, render, attach the built site
  workflows/publish.yml      merge to main: render, deploy to GitHub Pages
scripts/
  check_projects.py          checks folders, front matter, placeholders, image paths and sizes,
                             and that every featured page exists
  check_pull_request.py      checks that a student pull request changes one project folder
```

## Deployment

The repository is `Harvard-IACS/AC215-Projects` (public). GitHub Pages builds from
GitHub Actions (*Settings → Pages → Source: GitHub Actions*): every push to `main` runs
*Publish site*, which renders the site and deploys it. To deploy again without a
change, run `gh workflow run publish.yml`.

Two repository settings are worth knowing:

- To require the check before merging: *Settings → Rules → Rulesets → New branch
  ruleset*, target the default branch, turn on *Require a pull request before merging*
  and *Require status checks to pass*, and add the check named `check`.
- Student pull requests run the check by themselves. Only pull requests from brand-new
  GitHub accounts wait until a maintainer selects *Approve and run workflows*. The setting
  ("Require approval for first-time contributors who are new to GitHub") is under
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

1. Create `projects/ac215-<term>/` (for example `ac215-fall-2027`) with an
   `index.qmd` and a `_metadata.yml`: copy both from an earlier term, then change the
   title, description, term name, showcase date and `course-url` (the course website,
   linked from the credit line on every project page).
2. Add the term at the top of the *Projects* menu in `_quarto.yml`, above the divider
   and the Medium links.
3. In the home page `index.qmd`, change the three lines marked `# latest`, and replace the
   featured projects with the new term's picks (see *Featured projects*).

## Featured projects

The home page shows a few projects chosen by staff above the latest term. They are listed by
path under the `featured` listing in the home page `index.qmd`, and appear in that order
(`sort: false`). To change them, edit that list, then run `python3 scripts/check_projects.py`
before pushing. A push to `main` publishes without the check, and Quarto leaves out a card
whose path does not exist without a warning.

## Launch

After grading, once teams have shut down the live services their pages link to, delete the
robots `noindex` line in `_quarto.yml` so search engines can list the site. Search-engine
crawlers follow the links on every page, so an app that is still running would get their
requests, and its team would pay for them. Then, optionally, add the site to Google Search
Console and submit `sitemap.xml`, which Quarto builds from `site-url`.

## Why it is built this way

- Project links use Quarto's `other-links` field, because Quarto keeps those URLs as
  written. Other front-matter fields go through Pandoc's Markdown reader, which turns
  `--` in a URL into an en dash and `@name` into a citation.
- On phones, Quarto hides the right margin, where the project links are. A rule in
  `theme.scss` shows them as buttons at the end of the page.
- A tag clicked on a home-page card filters every listing on the page, Featured projects
  included. A rule in `theme.scss` hides the Featured section while a filter leaves none of
  its projects, instead of showing the "no matches" message under its heading.
- Only `.qmd` files are rendered (`project: render` in `_quarto.yml`), so README.md and
  CONTRIBUTING.md stay GitHub-only. `submit.qmd` includes CONTRIBUTING.md, so the
  student instructions exist in one place.
