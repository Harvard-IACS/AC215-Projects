"""Check every project folder before the site is built.

The "Check pull request" workflow runs this script on each pull request. It checks that
each project is in projects/<course-term>/<project>/index.qmd, that the required front
matter fields are filled in (the code and video links themselves are reviewed by staff, not
checked here), that no template placeholder is left, and that every image
exists (with the exact upper/lower case) and is under 1 MB. It also checks that every page in
the home page's "featured" listing exists.

Usage (needs PyYAML):  python3 scripts/check_projects.py
Exit status 1 and one line per problem if anything fails.
"""
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 1024 * 1024
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
REQUIRED = ["title", "subtitle", "description", "author", "categories", "image", "image-alt",
            "other-links"]
FOLDER_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PLACEHOLDER = re.compile(r"YOUR-[A-Z0-9-]+|First Last|Second Teammate|Project name")
EXECUTABLE_CELL = re.compile(r"\s*```+\s*\{\s*(python|r|julia|ojs|bash|sql)\b", re.I)
MARKDOWN_IMAGE = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)")
HTML_IMAGE = re.compile(r"<img[^>]+src=[\"']([^\"']+)", re.I)

problems = []


def report(path, message, line=None):
    rel = path.relative_to(ROOT)
    problems.append(f"{rel}{f':{line}' if line else ''}: {message}")
    if os.environ.get("GITHUB_ACTIONS"):  # also show the error on the pull request's Files tab
        print(f"::error file={rel}{f',line={line}' if line else ''}::{message}")


def exists_exact(path):
    """True if the file exists with exactly this case. macOS ignores case; the build server does not."""
    return path.parent.is_dir() and path.name in os.listdir(path.parent)


def check_project(folder):
    if not FOLDER_NAME.match(folder.name):
        report(folder, "folder name must use only lowercase letters, numbers and hyphens")
    page = folder / "index.qmd"
    if not page.exists():
        report(folder, "no index.qmd in this folder (copy _template/ to start)")
        return
    text = page.read_text(encoding="utf-8")
    lines = text.splitlines()
    match = re.match(r"---[ \t]*\n(.*?)\n---[ \t]*\n", text, re.S)
    if not match:
        report(page, "no front matter: the file must start with a block between two --- lines", 1)
        return
    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as err:
        mark = getattr(err, "problem_mark", None)
        report(page, f"front matter is not valid YAML ({getattr(err, 'problem', err)}); "
                     "check quotes and indentation on this line and the one above",
               mark.line + 2 if mark else None)
        return

    for key in REQUIRED:
        if not meta.get(key):
            report(page, f"front matter field '{key}' is missing or empty")
    authors = meta.get("author") or []
    if not isinstance(authors, list) or not all(isinstance(a, dict) and a.get("name") for a in authors):
        report(page, "'author' must be a list of entries that each have a 'name'")
    else:
        for person in authors:
            for key in ("github", "linkedin"):
                value = str(person.get(key) or "")
                if "/" in value or value.startswith("http"):
                    report(page, f"{person['name']}: '{key}' takes only the user name, not a web address")
    for link in meta.get("other-links") or []:
        if not isinstance(link, dict) or not str(link.get("href", "")).startswith("https://"):
            name = link.get("text", "?") if isinstance(link, dict) else link
            report(page, f"link '{name}' in 'other-links' needs an href that starts with https://")
    # No check for a code or video link: staff can accept a page without one (a private
    # repository, no public video), and this script checks every project on every pull request,
    # so one accepted exception would fail all of them. Reviewers check the links instead.
    for number, line in enumerate(lines, 1):
        for placeholder in PLACEHOLDER.findall(line):
            report(page, f"replace the template placeholder '{placeholder}'", number)
        if EXECUTABLE_CELL.match(line):
            report(page, "executable code cells ({python} and similar) are not allowed; "
                         "use a plain ```python block", number)

    images = [str(meta["image"])] if meta.get("image") else []
    visible = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # comments are not on the page
    images += MARKDOWN_IMAGE.findall(visible) + HTML_IMAGE.findall(visible)
    for ref in images:
        if not re.match(r"[a-z]+://", ref) and not exists_exact(folder / ref):
            report(page, f"image '{ref}' is not in the project folder (file names are case-sensitive)")
    for image in sorted(folder.rglob("*")):
        if image.suffix.lower() not in IMAGE_TYPES:
            continue
        size = image.stat().st_size
        if size > MAX_BYTES:
            report(image, f"image is {size / 1e6:.1f} MB; the limit is 1 MB")
        template_copy = ROOT / "_template" / image.name
        if template_copy.exists() and template_copy.read_bytes() == image.read_bytes():
            report(image, "this is still the template's placeholder image; replace it with your own")


def check_featured():
    """Each path in the home page's 'featured' listing must be an existing page, so renaming or
    removing a featured project's folder fails here, on its pull request. Returns the count."""
    home = ROOT / "index.qmd"
    text = home.read_text(encoding="utf-8")
    match = re.match(r"---[ \t]*\n(.*?)\n---[ \t]*\n", text, re.S)
    listings = (yaml.safe_load(match.group(1)) or {}).get("listing") if match else None
    paths = []
    for listing in listings if isinstance(listings, list) else [listings]:
        if isinstance(listing, dict) and listing.get("id") == "featured":
            contents = listing.get("contents") or []
            paths += [contents] if isinstance(contents, str) else contents
    for path in paths:
        if not exists_exact(ROOT / path):
            line = next((n for n, text_line in enumerate(text.splitlines(), 1) if path in text_line), None)
            report(home, f"featured page '{path}' does not exist; update the featured list", line)
    return len(paths)


def main():
    terms = sorted(p for p in (ROOT / "projects").iterdir() if p.is_dir())
    count = 0
    for term in terms:
        for needed in ("index.qmd", "_metadata.yml"):
            if not (term / needed).exists():
                report(term, f"term folder has no {needed}")
        for stray in sorted(term.glob("*.qmd")):
            if stray.name != "index.qmd":
                report(stray, "put the page in its own folder: projects/<course-term>/<project>/index.qmd")
        for folder in sorted(p for p in term.iterdir() if p.is_dir()):
            check_project(folder)
            count += 1
    featured = check_featured()
    if problems:
        print(f"\n{len(problems)} problem(s) found:")
        for line in problems:
            print("  " + line)
        sys.exit(1)
    print(f"Checked {count} projects in {len(terms)} term folders and {featured} featured pages: "
          "no problems found.")


if __name__ == "__main__":
    main()
