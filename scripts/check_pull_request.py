"""Check that a student's pull request changes only one project folder.

The "Check pull request" workflow runs this script on pull requests from people who are
not repository collaborators or Harvard-IACS members. The check fails when the pull request
- changes a file outside projects/<course-term>/<project>/,
- changes more than one project folder, or
- changes the same project folder as an older pull request that is still open.

Needs the GitHub CLI (gh) and the environment variables GH_TOKEN, GITHUB_REPOSITORY and
PR_NUMBER. The workflow sets all three.
"""
import json
import os
import re
import subprocess
import sys

PROJECT_FOLDER = re.compile(r"^projects/[^/]+/[^/]+/")


def gh(*args):
    result = subprocess.run(["gh", *args], check=True, capture_output=True, text=True)
    return json.loads(result.stdout)


def split_paths(paths):
    """Return the project folders that the paths are in, and the paths in no project folder."""
    folders, outside = set(), []
    for path in paths:
        match = PROJECT_FOLDER.match(path)
        if match:
            folders.add(match.group(0))
        else:
            outside.append(path)
    return folders, outside


def main():
    repo, number = os.environ["GITHUB_REPOSITORY"], int(os.environ["PR_NUMBER"])
    changed = gh("pr", "view", str(number), "--repo", repo, "--json", "files")["files"]
    folders, outside = split_paths(f["path"] for f in changed)

    problems = [f"{path} is outside a project folder. Change only files in "
                "projects/<course-term>/<your-project>/." for path in outside]
    if len(folders) > 1:
        problems.append("This pull request changes more than one project folder ("
                        + ", ".join(sorted(folders)) + "). Use one pull request per project.")
    open_prs = gh("pr", "list", "--repo", repo, "--state", "open", "--limit", "300",
                  "--json", "number,author,files")
    for other in sorted(open_prs, key=lambda pr: pr["number"]):
        if other["number"] >= number:
            continue
        for folder in sorted(folders & split_paths(f["path"] for f in other["files"])[0]):
            problems.append(f"Pull request #{other['number']} (opened by {other['author']['login']}) "
                            f"also changes {folder} and is still open. Keep one pull request per "
                            "team: push your changes to the branch of that pull request, or close "
                            "one of the two.")

    if problems:
        for problem in problems:
            print(f"::error::{problem}")
        sys.exit(1)
    print(f"Pull request #{number} changes one project folder: {', '.join(sorted(folders))}")


if __name__ == "__main__":
    main()
