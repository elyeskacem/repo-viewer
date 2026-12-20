# Git branch explorer

A single-page web app that draws a git repository's history so it's easy to see how the project changed.

**Live demo:** https://elyeskacem.github.io/repo-viewer/ (opens on a sample, the public expressjs/cors repo).

- **Branch tree view (default):** the project centred on screen at the top, a box for each branch (the default branch outlined), and each branch's commits listed below it. Hover a commit to preview its file changes; click it for full details.
- **Commit list panel:** opens docked at the bottom of the screen with the Show commit list button: branches as coloured lanes with merge lines, a searchable commit list and a detail panel.
- **Themes:** White (default) and Ice.
- **Filters:** search messages, files, authors or commit ids; filter by author, date or branch.
- **Sort branches:** by latest or oldest change, newest or oldest created, name (A to Z or Z to A), or most commits.

## Load a repo

**From your computer (works for private repos):** run this in your project folder, then drop `history.txt` onto the page or paste its contents.

```
git log --all --date-order --numstat --format="@@C %H%n%P%n%an%n%ae%n%aI%n%D%n%s%n%b@@E" > history.txt
```

**From GitHub:** enter `owner/repo` on the GitHub tab. This works on the live demo and when you open `index.html` directly in a browser; some embedded viewers block calls to the GitHub API. Without a token GitHub allows 60 requests an hour.

## Files

- `index.html`: the built page, ready to open in a browser.
- `src/template.html`: the page source, with a `__SAMPLE__` placeholder.
- `src/sample-expressjs-cors.txt`: the bundled sample history (public repo expressjs/cors, author emails removed).
- `scripts/build.py`: rebuilds `index.html` from the two files above (`python3 scripts/build.py`).

## Screenshots

![Branch tree](docs/screenshots/1-branch-tree.png)
![Hover preview](docs/screenshots/2-hover-preview.png)
![Details window](docs/screenshots/3-details-window.png)
![Commit list](docs/screenshots/4-commit-list.png)
