# Contributing to Scam Check

Thanks for helping. You don't need to be an expert, and small changes are welcome.

## Ways to help

- **Report a mistake.** Open an issue with the message or link and what the tool
  got wrong. Remove names, numbers and other private details first. Break up
  scam links, like `scam-site[.]com`, so nobody clicks them by accident.
- **Add a brand** that scammers imitate in your country.
- **Add an official reporting service** for your country.
- **Improve the wording** so it's clearer for someone who is stressed.

New here? Look for issues labeled `good first issue`.

## Add a brand

The brand list is in two places, and both need the same change:

1. `BRANDS` in `skills/scam-check/scripts/check_link.py`
2. The `brands` list in `index.html`

Use only domains the company really owns. Link to a page on its official site in
your pull request so we can check.

## Before you open a pull request

Run the tests with Python 3:

```bash
python3 -m unittest discover tests
```

Keep each pull request to one change, and say how you checked it. If you change
`index.html`, open it in a browser and try a few messages.

## Ground rules

- Never tell people something is definitely safe.
- Don't blame people who were scammed.
- The tool must not open suspicious links or send what people paste anywhere.
- It's fine to use AI to help, but check the result yourself.
