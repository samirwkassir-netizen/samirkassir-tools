# Samir Kassir's Free Tools

**Four free guides you add to your own Claude.** Each one asks you short questions, looks up today's facts and gives you a page you can keep.

I am a business student in Beirut. I built them for people my age who are starting from zero.

### [Download a guide](https://samirkassir.me/tools)

| Guide | The question it answers | Download |
|---|---|---|
| **COMPASS** | What should I study, where, and what comes after? Made for Lebanese students | [Get it](https://samirkassir.me/tools#study) |
| **Mini Wealth Manager** | How long will my savings last, and what should I do first? | [Get it](https://samirkassir.me/tools#savings) |
| **Startup Idea Test** | Is my business idea worth a week of my time? | [Get it](https://samirkassir.me/tools#startup) |
| **Venture Guide** | How do startups get money, and how much of my company would I keep? | [Get it](https://samirkassir.me/tools#venture) |

## Why download it?

My website has a quick version of each tool. The guide you download goes further, because your own Claude can ask about your situation and search the web for today's prices, rules and dates.

## How to add one

**In the Claude app:** open the [download page](https://samirkassir.me/tools), pick a guide and follow the steps there. You don't need to know how to code.

**In Claude Code**, this adds all four at once:

```bash
claude plugin marketplace add samirwkassir-netizen/samirkassir-tools
claude plugin install samirkassir-tools@samirkassir-tools
```

Turn on web search, then write something like:

- "Run COMPASS with me. I study business in Beirut and I don't know if I should work or do a master's."
- "Run the Mini Wealth Manager with me. Some of my savings are stuck in a bank."
- "Test my startup idea with me: a laundry pick-up service for students."
- "I raise $500,000 at $4.5 million before the money. How much of my company do I keep?"

You can write in English, French or Arabic.

## How it is built

A guide, called a "skill" in Claude, is a folder of plain text files. There is no program inside.

```
skills/<guide>/SKILL.md      the main instructions: what to ask, in which order, and what never to do
skills/<guide>/references/   the details Claude opens only when it needs them
skills/compass/templates/    the layout of the final plan
tests/test_skills.py         checks that no file is missing or badly named
```

Keeping the details in separate files means Claude reads less at a time and stays on the question. Every guide follows the same two rules: never invent a number, and give a source and a date for facts from the web.

To run the checks: `python3 tests/test_skills.py`. They also run on GitHub after every push.

## Your data

The guides send me nothing. Your answers stay in your conversation with Claude. The guides tell Claude never to search the web for your name, your amounts or your idea.

## Limits

These guides are for learning. They are not financial, legal or tax advice. Some facts inside are from 2026, and the guides tell Claude to check them again. For a big decision, talk to a professional in your country.

If a student is under 18, a parent, teacher or counselor should run COMPASS with them.

## Contact

Found a mistake? [Open an issue](https://github.com/samirwkassir-netizen/samirkassir-tools/issues) or write to samirwkassir@gmail.com.

[MIT licence](LICENSE). Built by [Samir Kassir](https://samirkassir.me) with Claude.
