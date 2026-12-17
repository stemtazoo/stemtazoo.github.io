# Public repository and private owner records

The site repository is public, including development docs excluded from the Pages build. A link does not make its label, destination, or surrounding text private.

- Public: article sources, reader-facing assets intended for publication, build and editorial instructions, and concise explanations of what was verified. Keep legitimate public attribution.
- Private: owner routes and identifiers for non-public repositories, exact private PR/CI/artifact links, raw analysis and audit evidence, screenshots not intended for publication, and private handoffs. Use only the authorized owner workspace. Record public checks at summary level without embedding the private provenance.
- Keep all four-theme duplicate checks and the local editorial rules. For shared changes, verify the current guard and protected controls with the authorized owner. If you cannot verify them, report the gap and hold the affected change rather than assuming clearance. For publication privacy, follow the existing manual and scanner routes in the [editing workflow](editing-workflow.md); notes that a scanner was not run are not clearance.
- Before pushing, check additions and removals, titles and bodies of PRs/issues, commit messages, CI logs, and attachments for non-public references. If a suspected credential or personal identifier is already public, do not quote it, open a normal cleanup PR with it in the diff, or rewrite history without a separate decision.
