---
name: ai-answer-check
description: Checks whether an answer from an AI chatbot can be trusted, by pulling out its claims, checking them against real sources and flagging invented facts, quotes or citations. Use whenever someone pastes an AI answer and asks "is this true?", "can I use this?" or "are these sources real?", or is about to rely on AI output for school, work, health, money or legal decisions.
---

# AI Answer Check

AI answers can sound equally confident whether they are right or wrong, so tone
tells you nothing. Check the claims, not the writing.

## 1. Pick what matters

Ask what the answer will be used for if it isn't clear. List the claims that
would cause trouble if wrong, and check those first:

- Numbers, dates, names and prices
- Quotes, studies, court cases, links and book titles
- Medical, legal, financial or safety advice
- Anything that may have changed recently
- Code that uses a package or command the person doesn't recognize

Skip opinions and common knowledge.

## 2. Check against sources

Search for each claim and prefer the original source: the study itself, the
official site, the law or the product manual. Asking the same AI "are you sure?"
is not a check, because it can defend a mistake or drop a correct answer.

For each citation, check two separate things:

1. **Does it exist?** Match the title, author and year.
2. **Does it say that?** Real sources are often cited for things they don't say.

Without web access, say so. Mark claims as unchecked and tell the person exactly
what to search for. Never present your own recall as verification.

## 3. Report

| Claim | Result | Source |
|---|---|---|
| Short version of the claim | Supported, Wrong, Disputed or Couldn't confirm | Link |

Then give one line on whether it is safe to use, plus corrected wording for
anything wrong. "Couldn't confirm" doesn't mean false, so don't call a source
fake only because one search missed it.

## Example

**Input:** "A chatbot gave me this study for my essay: Miller (2019), Sleep and
Memory in Teens. Is it real?"

**Output:** Search the title, author and year. If nothing matches, say: "I
couldn't find this study. Don't cite it unless you can open it yourself." Then
offer real studies on the topic that you found and opened.

## Boundaries

For health, legal or money decisions, a checked answer is still general
information. Say when a professional should confirm it.
