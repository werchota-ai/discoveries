# Paris and Marseille 1893 to 1905: five series, until a newspaper refused cipher

**Status: Passed our sealed test.** No specialist has checked the reading.

**Certainty: Likely.** All five sealed ads opened, but the repeat solves used the same AI model as the first one.

## In plain words

Five series of coded ads in L’Écho de Paris, Le Journal and Le Petit Marseillais. Lovers arrange meetings and signals, such as a pink ribbon on a curtain. On 9 November 1905 L’Écho de Paris refused enciphered messages and asked for plain text.

## In depth

### What we found

- 252 ads in five series
- Four different simple keys: three alphabet shifts, one letter-to-digit table, partly mixed with plain text

### An example

`Ls ! u. f’ lty. …` is the start of a passage that reads “Ah ! Je t’aime comme un fou. Je suis ta chose pour la vie.” (English: “Ah! I love you like a madman. I am yours for life.”).

### How we tested it

- The last ad of each series was sealed. All five turned into French, and five scrambled decoys into nonsense
- Five blind solves reached the same result

## What is not proven

Only two of the five forecasts clearly matched, and one matched in part. For three series, the kind of key was known before the test. The five blind solves used the same model as the first solver. We found no earlier published solution, but a private or printed one may exist.

## How to check it yourself

1. Open [France1905_alle_Anzeigen.json](France1905_alle_Anzeigen.json). It holds the cipher text, our reading and a link to the newspaper page at Gallica for the ads.
2. Take one series and find its key without looking at our reading.
3. Apply your key to the last ad of the series. That is the one we had locked away.

## Data

- Full page with pictures: https://portal.werchota.ai/paris-1905/
- Identifiers: L’Écho de Paris, Le Journal, Le Petit Marseillais, BnF / Gallica
- [All 252 ads as data (JSON)](France1905_alle_Anzeigen.json)

For each ad: date, page, heading, cipher text, the literal and the edited reading, and the link to the page.
