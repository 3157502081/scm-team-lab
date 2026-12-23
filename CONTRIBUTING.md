# Contributing Guide

1. Pick an open issue and comment "I am starting this task."
2. Update main: git switch main then git pull
3. Create your branch: git switch -c task/<issue-number>-<keyword>
4. Make your change, then commit: git add . and git commit -m "Describe change (#<issue-number>)"
5. Push and open a Pull Request: git push -u origin task/<issue-number>-<keyword>, add Closes #<issue-number> in the PR description, review the Files Changed tab, then merge.
