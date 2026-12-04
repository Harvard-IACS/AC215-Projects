Each team publishes one page about its final project on this site: a 600–800 word blog post that explains the project to a general audience. You add the page with a pull request. The teaching staff review it and merge it, and the site updates a few minutes after the merge.

## What you need

- A GitHub account. One teammate opens the pull request.
- A cover image: a JPG, 1200 × 675 pixels, under 1 MB.
- Public links to your GitHub repository and demo video.
- Optional: [Quarto](https://quarto.org/docs/get-started/), to preview the page on your computer.

## Steps

1. **Fork the course repository,** [Harvard-IACS/AC215-Projects](https://github.com/Harvard-IACS/AC215-Projects/fork), on GitHub.

2. **Clone your fork and create a branch:**

   ```bash
   git clone https://github.com/YOUR-USERNAME/AC215-Projects.git
   cd AC215-Projects
   git checkout -b add-my-project
   ```

3. **Copy the template** into the folder for your term, for example `projects/ac215-fall-2026/`. Name your folder after your project, using lowercase letters, numbers and hyphens:

   ```bash
   cp -r _template projects/ac215-fall-2026/my-project
   ```

4. **Fill in the front matter**, the block between the `---` lines at the top of `index.qmd`. The table below explains each field. Replace every placeholder: the sample title and names, and every word that starts with `YOUR-`. 

5. **Write the page.** Replace the text under each heading. The headings are a suggested outline: rename, add or remove sections as you need. Write 600–800 words that cover the problem, your solution, the technical approach and the impact, with diagrams or screenshots where they help. Put your images in your project folder, and replace the template's `cover.jpg` with your own, keeping the name. A diagram is optional; the template shows how to add one. The [example page](https://harvard-iacs.github.io/AC215-Projects/example/) shows a finished page.

6. **Preview the page (optional).** Run `quarto preview` in the repository folder. The site opens in your browser and reloads when you save a file.

7. **Commit, push and open a pull request:**

   ```bash
   git add projects/ac215-fall-2026/my-project
   git commit -m "Add My Project (AC215 Fall 2026)"
   git push -u origin add-my-project
   ```

   On GitHub, open a pull request from your fork into the `main` branch of Harvard-IACS/AC215-Projects. Put an `x` in every box of its checklist, so that `[ ]` becomes `[x]`.

8. **Wait for the automatic check.** The *Check pull request* workflow checks your folder and builds the whole site. If it fails, select *Details*, read the error, fix it and push again. The pull request updates by itself.

9. **Respond to staff feedback.** A passing check does not publish your page. The teaching staff review the pull request and may ask for changes. Your page goes live a few minutes after they merge it.

To change your page after it is published, see [One team, one pull request](#one-team-one-pull-request).

## One team, one pull request

- One teammate forks the repository and opens the pull request.
- To change your page while the pull request is open, push more commits to the same branch. The pull request and its check update by themselves. Do not open a second pull request: the check fails on a newer pull request that changes the same project folder as an open one.
- A pull request may change only files in one project folder.
- To change your page after it is published, first update your fork: on your fork's GitHub page, select *Sync fork*. Then start a new branch from `main` and open a new pull request:

  ```bash
  git checkout main
  git pull
  git checkout -b update-my-project
  ```

## Course credit and links

The site adds this line under the cover image of every project page, with a link to the course website. You do not type it. The course and term come from your term folder.

> *This article was produced as part of the final project for Harvard's AC215 Fall 2026 course.*

Put the links to your project's GitHub repository and to your video in `other-links`. Both are required. They appear in the *Project links* box beside your page, and at the end of the page on phones. Before you submit, open every link in a private browser window: a private repository, or a video shared only inside Harvard, shows readers an error.

## Front matter fields

| Field | Required | What to write |
|-------|----------|---------------|
| `title` | yes | The project name. |
| `subtitle` | yes | One line that says what the project does. |
| `description` | yes | Two or three sentences for the project card. |
| `author` | yes | One entry per teammate, with `name`. Optional: `github` (your username) and `linkedin` (the part of your profile address after `linkedin.com/in/`). |
| `categories` | yes | 3 to 5 tags. Reuse tags that other projects already use. |
| `image` | yes | Leave it as `cover.jpg`, the name of your cover image. |
| `image-alt` | yes | One sentence that describes the cover image for people who cannot see it. |
| `other-links` | yes | Links to your GitHub repository and your video. Both are required. Change only the `href` lines. |
| `date` | no | Leave it out. Your page shows your term's showcase date. |

## Rules

- Change only files inside your project folder.
- Keep every image under 1 MB.
- Give every image alt text: `image-alt` for the cover and `fig-alt` for images in the page.
- Do not include secrets, API keys, passwords, or private or personal data in the text, the code or the images.
