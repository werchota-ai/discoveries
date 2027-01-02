# Rio de Janeiro 1909: “Either you come back on the first steamer, or I will compromise you”, a threat in secret letters

**Status: Candidate.** As far as we could find on 1 January 2027, nobody has described or read this notice. Other Rio newspapers of March 1909 are not checked.

**Certainty: Solid.** One simple rule reads the whole text, and a second AI reader found the same rule without help. Open is what was behind it: one notice only, and it may have been serious, a joke or a story.

**Page public since:** 2 January 2027, 00:13 CET

## In plain words

On two days in March 1909 a newspaper in Rio de Janeiro printed a notice in secret letters. Two halves of an alphabet change places. It is a threat: the other person must come back by ship, or the writer will make her husband leave her.

## In depth

### What we found

The Correio da Manhã printed the same coded notice on 17 and 18 March 1909, both times on page 3, between news items. The alphabet has 24 letters, without W and Z. A changes places with M, B with N, and so on to L and Y. The language is Portuguese.

- “I warn you: either you come back on the first steamer by 10 or 15 March, or I will compromise you, so that your husband leaves you”
- “Telegraph me to say whether you are coming by 10 or 15 March, or whether you are willing to go with me, so that I can fetch you there”
- The numbers and the word between them, “10 ou 15”, were printed openly
- Left out on purpose: the signature, a pet name, two places and two personal lines. The signature is one word, and we do not know if it is a real name

### An example

`jcyhmg` reads “voltas” (you come back): J becomes V, C becomes O, Y becomes L.

### How we tested it

- With this rule, 194 of the 357 letters stand in words that also occur in other Rio newspapers of our set
- The best of the 22 other shifts reaches 24 letters, the best of 1,000 random keys 28
- A second AI reader got only the coded text, without language or key, and found the same language, the same rule and the same text
- We compared our copy with the picture of the printed page
- The same key was searched on 2 January 2027 in all 3,649 issues from 1901 to 1914 that we could load (about 146 million words of scanned text, in blocks of ten lines): the two best places are these two days, with 39 and 18 letters in known words; five random keys reach 17 at most

### Published by others

Mark Vladimir Prizmic read four other coded notes from Rio, printed in the Jornal do Commercio from 1871 to 1876 ([“Já sei tudo”, Zenodo, 28 December 2026](https://zenodo.org/records/25743358)).

Alessandra El Far wrote about love notes in the same newspaper in the 1870s ([Revista Brasileira de História, 2017](https://www.scielo.br/j/rbh/a/cYsVFNnzjhG76VCZrQCDnRh/)).

## What is not proven

It is one notice, not a series. It names 10 or 15 March, but it was printed on 17 and 18 March: handed in late, or the wrong month. The type-setter made mistakes, about one letter in 40. We do not know who wrote it, or how it ended. Brazil’s National Library does not let programs search its newspaper pages, so other newspapers are not checked. All readers were AIs, a third one checked the Portuguese.

## How to check it yourself

1. Open page 3 of the newspaper of [17 March 1909](https://archive.org/details/CorreioDaManha_RJ_1909_02801) or [18 March 1909](https://archive.org/details/CorreioDaManha_RJ_1909_02802) and find the notice in secret letters between the news.
2. Run `python3 decode.py "Dfgjubc-hq eiq ci jcyhmg"`. The first word has a slip of the type-setter: it should be “Previno-te” (I warn you).

## Data

- Full page: https://portal.werchota.ai/rio-1909-20270102/
- Identifiers: Correio da Manhã, Rio de Janeiro, no. 2801 (17 March 1909) and no. 2802 (18 March 1909), page 3; Internet Archive, CorreioDaManha_RJ_1909_02801 and CorreioDaManha_RJ_1909_02802
- [Small program that swaps the two halves of the alphabet (Python)](decode.py)
