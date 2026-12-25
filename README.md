# Scam Check

**[Check a message now](https://krishpachimattal-art.github.io/scam-check/)**: free, no sign-up, and nothing you
paste leaves your browser.

A skill for Claude that helps people work out whether a message, link, job offer
or payment request is a scam, and what to do if they already fell for it.

## What it does

- Gives a clear verdict with the reasons behind it
- Suggests a way to verify that doesn't rely on the suspicious message
- Inspects links offline, without opening them
- Gives first steps after someone has paid, clicked or shared a code

## Also in this repository

| Skill | What it helps with |
|---|---|
| `ai-answer-check` | Checking whether an AI answer and its sources are real |
| `ai-study-coach` | Learning with AI instead of copying from it |
| `prompt-coach` | Turning a vague request into a clear prompt |
| `ai-privacy-check` | Deciding what is safe to share with an AI tool |
| `deepfake-check` | Working out whether a photo, video or voice is real |

Each one is a folder in `skills`. Install them the same way as Scam Check below.

## Try it

Add the `skills/scam-check` folder to Claude as a skill. For Claude Code, copy it
into your personal skills folder:

```bash
mkdir -p ~/.claude/skills
cp -r skills/scam-check ~/.claude/skills/
```

Then ask something like:

> I got a text saying my parcel is on hold and I need to pay $0.30. Is it real?

You can also use the link checker by itself. It needs Python 3 and nothing else:

```bash
python3 skills/scam-check/scripts/check_link.py 'https://paypal.com.secure-id.example/login'
```

## Limits

The link checker looks only at the address. It knows a short list of brands and
can't tell you what is on a page, so **no warnings doesn't mean safe**. The skill
gives general guidance and doesn't replace your bank or the police.

## Contributing

New contributors are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md) or an
issue labeled `good first issue`. Run
the tests before opening a pull request:

```bash
python3 -m unittest discover tests
```

## License

MIT
