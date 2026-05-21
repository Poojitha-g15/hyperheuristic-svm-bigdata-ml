# Before Pushing to GitHub Checklist

Use this checklist before uploading the project publicly.

## Keep These Files

- `README.md`
- `requirements.txt`
- `.gitignore`
- `src/` source code
- `data/sample_network_events.csv`
- `docs/REPORT_SUMMARY.md`
- `docs/TEAM_CONTRIBUTIONS_TEMPLATE.md`
- `index.html`
- `styles.css`

## Do Not Upload Private Files

Do not upload files that contain:

- Personal phone numbers
- Personal addresses
- Student IDs
- Marksheets
- Internal college approval forms
- Unsanitized certificates
- Private signatures that you are not allowed to share
- Full private datasets

## If You Want to Add Publication Proof

Only add proof if you are allowed to share it publicly.

Better options:

1. Add a short publication note in the README.
2. Add a sanitized screenshot with private details removed.
3. Add a public DOI, paper link, or journal link if available.
4. Add the certificate only if it is safe and permitted.

## Final Check

Run these commands before pushing:

```bash
git status
```

Make sure no private files appear in the list.

Then run:

```bash
git add .
git commit -m "Prepare ML project for GitHub"
git push
```
