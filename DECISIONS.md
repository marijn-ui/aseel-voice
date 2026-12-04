# Decisions

Every change to the voice is logged here with its date, owner and status, so anyone can see why a rule exists. Newest first.

<!-- voice-check: off -->
| Date | Decision | Owner | Status |
|---|---|---|---|
| 4 Dec 2026 | The Aseel vocabulary: our words, swaps, lines and channel shapes ([VOCABULARY.md](VOCABULARY.md)). The checker suggests the swaps. | Marketing (CMO) | Proposed |
| 4 Dec 2026 | American spelling everywhere (organization, program, color, labeled, jewelry). About 75% of our audience is in the US. Replaces the 3 Dec British spelling proposal. | Marketing (CMO) | Ruled |
| 3 Dec 2026 | Repo created as the single source for the Aseel voice. Rules run on every pull request and weekly against aseelapp.com. | Marketing (CMO) | Proposed |
| 3 Dec 2026 | AI disclosure standard: if AI helped, we say so, and a named person checks it ([AI-DISCLOSURE.md](AI-DISCLOSURE.md)). | Marketing (CMO), AI Team | Proposed |
| 3 Dec 2026 | Sentence case for headings, buttons and page titles. | Marketing (CMO) | Proposed |
| 3 Dec 2026 | One spelling per name: Omid ID (not OMID ID), Direct Aid (not DirectAid), Atalan hero. | Marketing (CMO) | Proposed |
| Nov 2026 | "The platform for everything Do Good" proposed for retirement as the company line, because it names a product. Until ruled, the checker only warns. | Marketing (CMO) | Open |
| 26 Nov 2026 | Speed claim: Do Good aid is delivered within 48 hours. Never "two weeks". | Marketing | Ruled |
| 25 Nov 2026 | No em dashes, no en dashes as separators, no double hyphens. Anywhere. | Marketing (CMO) | Ruled |
<!-- voice-check: on -->

## How to change a rule

1. Open a pull request that changes `VOICE.md` or `rules.yml` and adds a row here.
2. Say why, with an example of the old and new wording.
3. Marketing (CMO) approves. Rules that touch AI use also need the AI Team.
4. Start new rules as `warning`. Fix what they find, then raise them to `error`.
