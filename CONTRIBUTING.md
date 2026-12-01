Each team publishes one page about its final project on this site: a 600–800 word blog post that explains the project to a general audience. You add the page with a pull request. The teaching staff review it and merge it, and the site updates a few minutes after the merge.

## What you need

- A GitHub account. One teammate opens the pull request.
- A cover image: 1200 × 675 pixels, PNG or JPG, under 1 MB.
- Public links to your GitHub repository, demo video and slides.
- Optional: [Quarto](https://quarto.org/docs/get-started/), to preview the page on your computer.

## Steps

1. **Fork this repository** on GitHub. If teammates will push to the same branch, add them as collaborators on your fork (*Settings → Collaborators*).

2. **Clone your fork and create a branch:**

   ```bash
   git clone https://github.com/YOUR-USERNAME/ac215-projects.git
   cd ac215-projects
   git checkout -b add-my-project
   ```

3. **Copy the template** into the folder for your term, for example `projects/ac215-fall-2026/`. AC215 and CSCI E-115 students use the same folder. Name your folder after your project, using lowercase letters, numbers and hyphens:

   ```bash
   cp -r _template projects/ac215-fall-2026/my-project
   ```

   If your term has no folder yet, ask the teaching staff.

4. **Fill in the front matter**, the block between the `---` lines at the top of `index.qmd`. The table below explains each field. Replace every `YOUR-...` placeholder.

5. **Write the page.** Keep the section headings and replace the text under them. Write 600–800 words that cover the problem, your solution, the technical approach and the impact, with diagrams or screenshots where they help. Put your images in your project folder, and replace the template's `cover.png` and `architecture.png` with your own. The [example page](https://harvard-iacs.github.io/ac215-projects/example/) shows a finished page.

6. **Preview the page (optional).** Run `quarto preview` in the repository folder. The site opens in your browser and reloads when you save a file.

7. **Commit, push and open a pull request** against `main` of the course repository:

   ```bash
   git add projects/ac215-fall-2026/my-project
   git commit -m "Add My Project (AC215 Fall 2026)"
   git push -u origin add-my-project
   ```

   On GitHub, open the pull request and tick every item in its checklist.

8. **Wait for the check.** The *Check pull request* workflow checks your folder and builds the whole site. If it fails, select *Details*, read the error, fix it and push again. The pull request updates by itself.

9. **Answer the review.** The teaching staff may ask for changes in the pull request. After they merge it, your page is live within a few minutes.

To change your page after it is published, see [One team, one pull request](#one-team-one-pull-request).

## One team, one pull request

- One teammate forks the repository and opens the pull request. Teammates who also edit the page are added as collaborators on that fork (step 1) and push to the same branch.
- To change your page while the pull request is open, push more commits to the same branch. The pull request and its check update by themselves. Do not open a second pull request: the check fails on a newer pull request that changes the same project folder as an open one.
- A pull request may change only files in one project folder. To report a problem anywhere else on the site, open an issue.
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
| `image` | yes | The file name of your cover image, for example `cover.png`. |
| `image-alt` | yes | One sentence that describes the cover image for people who cannot see it. |
| `other-links` | yes | Links to your GitHub repository and your video (both required), and to your slides. Change only the `href` lines, and delete *Slides* if you have none. |
| `date` | no | Leave it out. Your page shows your term's showcase date. |

## Rules

- Change only files inside your project folder.
- Keep every image under 1 MB. To shrink a large screenshot, export it as JPG or use a tool such as [Squoosh](https://squoosh.app).
- Give every image alt text: `image-alt` for the cover and `fig-alt` for images in the page.
- Code blocks are fine, but the site does not run code. Use plain code blocks that start with three backticks and the language name, such as `python`. Executable cells, where the language name is in braces, fail the check.
- Do not include secrets, API keys, passwords, or private or personal data in the text, the code or the images.
