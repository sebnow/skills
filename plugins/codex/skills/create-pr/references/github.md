# GitHub

Assume `gh` is installed and authenticated.

## Create the draft

```
gh pr create --draft --base <base> --title <title> --body-file <file>
```

Push the branch first, so the PR's head commit is the one the evidence was
captured from.

## Diagrams go in the description

GitHub renders `mermaid` blocks in pull request descriptions. Put the
diagrams there, under `## Overview` after the summary, so every reviewer sees
them on the PR's first page.

GitHub does not document its Mermaid version, so keep to the diagram types
and syntax in [diagrams.md](diagrams.md).

## Attach evidence and walkthroughs as artifacts

A pull request artifact is a Markdown or HTML document attached to a PR. It
shows in the PR's Artifacts tab and is tied to a commit: the PR's head when
it is published. The feature is in public preview.

1. Check that the extension is installed: `gh extension list` lists
   `github/gh-pr-artifact`. If it is missing, ask before running
   `gh extension install github/gh-pr-artifact`, since it installs code on the
   user's machine.
2. Publish the report, with one `--attach` for each screenshot or recording it
   references. Reference each file in the Markdown by the path given to
   `--attach`.

   ```
   gh pr-artifact publish <pr-url> --name verification --body-file evidence.md \
     --attach screenshots/before.png --attach screenshots/after.png
   ```

   An HTML file publishes as a rendered, interactive page:
   `gh pr-artifact publish <pr-url> walkthrough.html`. Use one only when a
   static picture or screenshot cannot carry what the reviewer needs, such as
   a toggle between before and after screenshots that differ in small
   details. Make it self-contained, with images, styles and
   scripts inline, since nothing documents that it may load anything else.
3. Publishing again under the same `--name` replaces the artifact. After
   pushing new commits, recapture what they affect and republish, so the
   artifact matches the head commit. Pass `--commit <full-sha>` only when the
   evidence was captured on a commit other than the head.

End the description's Notes with one line naming the artifacts in the PR's
Artifacts tab.

If publishing fails, report the error to the user. An error saying the
feature is unavailable may mean the account has not enabled the preview: they
can turn on "Pull Request Artifacts" under their profile picture, Feature
preview. Until it publishes, keep the evidence: append the report to the
description under `## Evidence` with
`gh pr edit <pr-url> --body-file <file>`, and list the screenshot paths for
the user to drag into the PR, since `gh` cannot upload images.

## Publish gate

Marking the draft ready is `gh pr ready <pr-url>`; confirm with the user
first.
