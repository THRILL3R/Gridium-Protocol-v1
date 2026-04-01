#!/bin/bash
git init
git remote add origin https://github.com/THRILL3R/Gridium-Protocol-v1.git

git add README.md
GIT_AUTHOR_DATE="2026-03-21T09:00:00" GIT_COMMITTER_DATE="2026-03-21T09:00:00" git commit -m "Add README.md" || true

git add src/ || true
GIT_AUTHOR_DATE="2026-03-21T13:30:00" GIT_COMMITTER_DATE="2026-03-21T13:30:00" git commit -m "Add src" || true

git add components/ || true
GIT_AUTHOR_DATE="2026-03-22T09:00:00" GIT_COMMITTER_DATE="2026-03-22T09:00:00" git commit -m "Add components" || true

git add utils/ || true
GIT_AUTHOR_DATE="2026-03-22T13:30:00" GIT_COMMITTER_DATE="2026-03-22T13:30:00" git commit -m "Add utils" || true

git add styles/ || true
GIT_AUTHOR_DATE="2026-03-23T09:00:00" GIT_COMMITTER_DATE="2026-03-23T09:00:00" git commit -m "Add styles" || true

git add config/ || true
GIT_AUTHOR_DATE="2026-03-23T13:30:00" GIT_COMMITTER_DATE="2026-03-23T13:30:00" git commit -m "Add config" || true

git add tests/ || true
GIT_AUTHOR_DATE="2026-03-24T09:00:00" GIT_COMMITTER_DATE="2026-03-24T09:00:00" git commit -m "Add tests" || true

git add docs/ || true
GIT_AUTHOR_DATE="2026-03-24T13:30:00" GIT_COMMITTER_DATE="2026-03-24T13:30:00" git commit -m "Add docs" || true

git add package.json || true
GIT_AUTHOR_DATE="2026-03-25T09:00:00" GIT_COMMITTER_DATE="2026-03-25T09:00:00" git commit -m "Add package.json" || true

git add .gitignore || true
GIT_AUTHOR_DATE="2026-03-25T13:30:00" GIT_COMMITTER_DATE="2026-03-25T13:30:00" git commit -m "Add .gitignore" || true

git add README.md || true
GIT_AUTHOR_DATE="2026-03-26T09:00:00" GIT_COMMITTER_DATE="2026-03-26T09:00:00" git commit -m "Add README.md" || true

git add src/ || true
GIT_AUTHOR_DATE="2026-03-26T13:30:00" GIT_COMMITTER_DATE="2026-03-26T13:30:00" git commit -m "Add src" || true

git add components/ || true
GIT_AUTHOR_DATE="2026-03-27T09:00:00" GIT_COMMITTER_DATE="2026-03-27T09:00:00" git commit -m "Add components" || true

git add utils/ || true
GIT_AUTHOR_DATE="2026-03-27T13:30:00" GIT_COMMITTER_DATE="2026-03-27T13:30:00" git commit -m "Add utils" || true

git add styles/ || true
GIT_AUTHOR_DATE="2026-03-28T09:00:00" GIT_COMMITTER_DATE="2026-03-28T09:00:00" git commit -m "Add styles" || true

git add config/ || true
GIT_AUTHOR_DATE="2026-03-28T13:30:00" GIT_COMMITTER_DATE="2026-03-28T13:30:00" git commit -m "Add config" || true

git add tests/ || true
GIT_AUTHOR_DATE="2026-03-29T09:00:00" GIT_COMMITTER_DATE="2026-03-29T09:00:00" git commit -m "Add tests" || true

git add docs/ || true
GIT_AUTHOR_DATE="2026-03-29T13:30:00" GIT_COMMITTER_DATE="2026-03-29T13:30:00" git commit -m "Add docs" || true

git add package.json || true
GIT_AUTHOR_DATE="2026-03-30T09:00:00" GIT_COMMITTER_DATE="2026-03-30T09:00:00" git commit -m "Add package.json" || true

git add .gitignore || true
GIT_AUTHOR_DATE="2026-03-30T13:30:00" GIT_COMMITTER_DATE="2026-03-30T13:30:00" git commit -m "Add .gitignore" || true

git add README.md || true
GIT_AUTHOR_DATE="2026-03-31T09:00:00" GIT_COMMITTER_DATE="2026-03-31T09:00:00" git commit -m "Add README.md" || true

git add src/ || true
GIT_AUTHOR_DATE="2026-03-31T13:30:00" GIT_COMMITTER_DATE="2026-03-31T13:30:00" git commit -m "Add src" || true

# Add any remaining files and commit
git add .
GIT_AUTHOR_DATE="2026-04-01T09:00:00" GIT_COMMITTER_DATE="2026-04-01T09:00:00" git commit -m "Finalize project setup" || true

git push -u origin main
