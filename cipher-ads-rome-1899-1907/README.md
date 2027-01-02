# Rome 1899 to 1907: “Could I fly into your arms!”, 56 love notes in the small ads, partly in code

**Status: Passed our sealed test.** As far as we could find on 2 January 2027, nobody has described or read this series.

**Certainty: Solid.** The key came from one notice and reads the others, and a second AI reader found the same key without help. Open is who the people were and how it ended.

**Page public since:** 2 January 2027, 07:46 CET

## In plain words

Between 1899 and 1907 fifty-six love notes appeared in the small ads of Il Popolo Romano, a daily newspaper in Rome. Most of the text is plain Italian. Names and delicate words are in code, and four notices of August and September 1900 are mostly or fully in code. Then the newspaper said that code was not allowed. One letter stands for another, always the same.

## In depth

### What we found

The notices stand in the column “Corrispondenze”, mostly on page 4, from 6 February 1899 to 10 December 1907. The heading is mostly “Bori”. 19 code letters are known; U for Z stands in one word only.

- 29 August 1900, all in code: “Did you see message number two hundred and twenty-nine? I imagine you healthy, as I am … Could I fly into your arms! My God, how happy I would make you!”
- The newspaper of 20 August 1900 is no. 229, and it holds a notice in the same key
- 22 December 1900, in plain Italian: “I would rather have died than suffer so many humiliations. How wrongly you judge me!”
- 12 September 1900, all in code: “I worry that they may move you to some hidden place. If you cannot write, try to send me a newspaper with a code word in it.” Under it the newspaper printed: “N. B. Per questa volta, transeat; pel seguito no, giacchè non sono ammessi caratteri convenzionali. L’Amministrazione” (for this once, let it pass; from now on no, because writing in code is not allowed)
- After that remark we found no notice with more than three words in code, until the end in December 1907
- 10 December 1907, the last notice we found: “Please collect the letter at the post office”
- Until October 1899 the writer uses male forms, from 4 November 1899 female ones. In two coded notices of August 1900 the reader is a woman. Perhaps the plain text was a disguise
- A second pair, “Iside”, used another code in the same column in August and September 1899: every letter moved one step
- Left out on purpose: surnames, one address, a go-between and a few private lines

### An example

`maboza` reads “felice” (happy): M becomes F, A becomes E, B becomes L, O becomes I, Z becomes C.

### How we tested it

- The key was made from one notice (29 August 1900) and fixed before the other notices were read
- Test over all 56 notices, 2 January 2027: each coded word outside the key notice counted once, 123 words with 944 letters. 43.4 percent of the letters stand in words that the newspaper itself prints; the best of 1,000 random keys reaches 4.8 percent
- One by one most notices are too short to prove anything: 12 of 56 pass our limit alone (half of the coded letters in known words, and better than each of 1,000 random keys). In our first count, with a smaller word list, it was 32 of 49, the key notice included
- A second AI reader got 28 coded texts without language or key: same language, same key, 992 of 992 letters the same
- The notice of 12 September 1900 was read a second time by an AI without language or key: 19 of 19 letters of the key the same, same text

### Published by others

Bryce Adams read a love notice in the Gazzetta Ferrarese of 1886 ([cyphersolver no. 5539, 30 December 2026](https://github.com/dbourdeau/cyphersolver/issues/5539)).

TheLightningCount read two notices in Il Piccolo, Trieste, 1909 and 1907 ([cyphersolver no. 5777](https://github.com/dbourdeau/cyphersolver/issues/5777) and [no. 5857](https://github.com/dbourdeau/cyphersolver/issues/5857), 31 December 2026).

Elonka Dunin, Klaus Schmeh and Dennis Müller described coded notices in French newspapers ([HistoCrypt 2024](https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac)).

## What is not proven

Most notices repeat only the heading and the signature in code; the new sentences rest on the four long notices, the single words and the second reader. Both readers are AI programs. That all 56 notices belong to the same two people is our assumption. Three words of 29 August 1900, “Cantu demuou afai”, look Sardinian and are not read for sure. The archive has no issues for January to June 1900 and July 1905 to June 1906, and a few notices may be missing.

## How to check it yourself

1. Open page 4 of the newspaper of [29 August 1900](https://archive.org/details/TO00191258_1900_00238) and find the column “Corrispondenze” on the right.
2. Run `python3 decode.py "Tedacco sebiqa mqibadna hqizzoi"`. The words are printed without spaces between some of them: “fraletue” is “fra le tue”.

## Data

- Full page: https://portal.werchota.ai/rome-1899-1907-20270102/ (Italian: https://portal.werchota.ai/rome-1899-1907-20270102/it/)
- Identifiers: Il Popolo Romano, Rome, 6 February 1899 to 10 December 1907; Internet Archive, collection ilpopoloromano, items TO00191258_1899_00036 to TO00191258_1907_00341
- [All 56 notices with our English translation (CSV)](notices.csv)
- [Small program with the key (Python)](decode.py)
