# Sample Script: CSV Lead Cleaner

Clears extra spaces, normalizes emails, drops duplicates, and skips broken addresses.

## Run
`python clean_leads.py sample_input.csv output.csv`

## Edge cases handled
- Mixed-case emails (`Ana@Site.com` -> `ana@site.com`)
- Repeated spaces in names
- Invalid rows skipped instead of crashing
