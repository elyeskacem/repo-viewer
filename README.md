# Git branch explorer

A single-page web app that draws a git repository's history so it's easy to see how the project changed.

**Live demo:** https://elyeskacem.github.io/repo-viewer/ (opens on a sample, the public expressjs/cors repo).

- **Full-screen branch tree:** the project centred at the top, a box for each branch (the default branch outlined) and each branch's commits listed below it. Drag with the mouse to move around, and double-click the background or press Center to come back. Hover a commit to preview its file changes; click it for full details.
- **Zoom:** the control at the bottom right (it rides just above the bottom panel as it opens or is resized) zooms the tree in and out (25% to 200%), shows the level (click it to reset to 100%) and fits the whole tree on screen. Ctrl + scroll and the + / - / 0 keys work too.
- **Bottom panels:** tabs at the bottom left slide up two white panels with a black border; drag the Resize handle or the top edge to change their height (double-click the handle to reset). Dragging a panel below its minimum height closes it back to the tabs. Explorer holds the repo name, loading, stats, filters and branch sorting. Commit list shows branches as coloured lanes with merge lines, a searchable commit list and a detail panel. Both are hidden by default.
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
![Explorer panel](docs/screenshots/2-explorer-panel.png)
![Commit list panel](docs/screenshots/3-commit-list-panel.png)
![Phone](docs/screenshots/4-phone.png)
![Zoomed to fit](docs/screenshots/5-zoomed-to-fit.png)
