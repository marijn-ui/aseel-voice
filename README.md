# Aseel voice

How Aseel writes, and the checks that keep us to it. One source for every team, every person and every AI agent that writes for Aseel.

Aseel gets help to people in places where normal systems don't work, and proves it arrived. Our writing has to carry the same proof: clear, honest, checked, and open about when AI helped.

## The short version

1. **Proof before adjectives.** Show the Omid ID, the photo, the guarantee, the named maker.
2. **Talk to one person.** "You" for the reader, "we" for Aseel, people we serve named as people.
3. **Short and plain.** One idea per sentence. It has to survive translation into Dari and Pashto.
4. **Only what's true today.** Every number has a source and a date. Targets are not results.
5. **Dignity first.** No pity, no staged aid, no fake urgency.
6. **No em dashes.** Commas, periods or parentheses. Sentence case for headings and buttons.
7. **Our words.** Arrive, verified, in person, Atalan hero, named maker, guaranteed by Aseel. One spelling per name: Do Good, Buy Good, AidOS, Omid ID, Direct Aid, Campaign+.
8. **If AI helped, we say so.** A named person checks it and puts their name on it.

## What's in here

| File | What it is |
|---|---|
| [VOICE.md](VOICE.md) | The guide: voice, tone by reader, mechanics, names, words we avoid |
| [VOCABULARY.md](VOCABULARY.md) | Our words, what we say instead, the lines we use, and how they fit LinkedIn, Meta ads, Google ads, email, WhatsApp and the site |
| [AI-DISCLOSURE.md](AI-DISCLOSURE.md) | When AI helps, how we say so, and what AI never does at Aseel |
| [rules.yml](rules.yml) | The rules as data, so people and machines read the same list |
| [voice_check.py](voice_check.py) | The checker. Runs on files, folders, pasted text or live web pages |
| [agent/SKILL.md](agent/SKILL.md) | The AI voice reviewer, for Claude and our GS agents |
| [DECISIONS.md](DECISIONS.md) | Every rule change, with date, owner and status |
| [pages.txt](pages.txt) | The live pages checked every Monday |

## How the voice is kept

Three layers, the same way GitLab, Datadog and Elastic keep their docs consistent, plus an AI reviewer for what a rule can't judge.

| Layer | What it does | When |
|---|---|---|
| **The guide** | People read VOICE.md and write to it | Always |
| **The checker** | Flags em dashes, misspelled product names, unfinished text, AI tells, dignity words, fake urgency and Title Case. Errors block a merge | Every pull request, in every repo that adds the workflow |
| **The site monitor** | Reads aseelapp.com and aidos.com and posts a report to one issue | Every Monday at 06:17 UTC, or on demand |
| **The AI reviewer** | Claude reads the change like an editor: proof, numbers, tone, dignity, typos, AI labels. Posts one comment, never edits | When a pull request gets the `voice-review` label, or on request in Claude and GS |

A person always approves. The checker and the agent advise; they never publish.

## Use it

**Check a file, a folder or a live page**

```bash
pip install pyyaml
python voice_check.py my-page.md
python voice_check.py content/
python voice_check.py --url https://aseelapp.com/
echo "Your text here" | python voice_check.py -
```

**Add the check to another Aseel repo.** Create `.github/workflows/voice.yml`:

```yaml
name: Voice check
on: pull_request
jobs:
  voice:
    uses: marijn-ui/aseel-voice/.github/workflows/voice-check.yml@main
```

**Add the AI reviewer.** Copy [.github/workflows/ai-review.yml](.github/workflows/ai-review.yml) into the repo and ask the AI Team to add the `ANTHROPIC_API_KEY` secret. Then add the `voice-review` label to any pull request.

**Use the reviewer in Claude or GS.** Add [agent/SKILL.md](agent/SKILL.md) as a skill, or paste it into the agent's instructions. Then ask: "Review this against the Aseel voice."

**Skip a passage on purpose** (a quote, a partner's own wording): wrap it in `<!-- voice-check: off -->` and `<!-- voice-check: on -->`. Code in backticks is always skipped.

## Change the voice

Open a pull request that edits `VOICE.md` or `rules.yml` and adds a row to [DECISIONS.md](DECISIONS.md). Marketing (CMO) approves. New rules start as warnings and become errors once existing copy is fixed.

## Owner

Marketing (CMO). Questions and suggestions: open an issue.

This repo was drafted with AI help and is checked by Marketing, as our own [AI disclosure standard](AI-DISCLOSURE.md) asks.
