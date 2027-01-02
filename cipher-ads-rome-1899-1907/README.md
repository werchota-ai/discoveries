# Rome 1899 to 1907: “Could I fly into your arms!”, 50 love notes in the small ads, partly in code

**Status: Passed our sealed test.** As far as we could find on 2 January 2027, nobody has described or read this series.

**Certainty: Solid.** The key came from one notice and reads the others, and a second AI reader found the same key without help. Open is who the people were and how it ended.

**Page public since:** 2 January 2027, 07:46 CET

## In plain words

Between 1899 and 1907 fifty love notes appeared in the small ads of Il Popolo Romano, a daily newspaper in Rome. Most of the text is plain Italian. Names and delicate words are in code, and three notices of August 1900 are mostly or fully in code. One letter stands for another, always the same.

## In depth

### What we found

The notices stand in the column “Corrispondenze”, mostly on page 4, from 6 February 1899 to 10 December 1907. The heading is mostly “Bori”. 19 code letters are known; U for Z stands in one word only.

- 29 August 1900, all in code: “Did you see message number two hundred and twenty-nine? I imagine you healthy, as I am … Could I fly into your arms! My God, how happy I would make you!”
- The newspaper of 20 August 1900 is no. 229, and it holds a notice in the same key
- 22 December 1900, in plain Italian: “I would rather have died than suffer so many humiliations. How wrongly you judge me!”
- 10 December 1907, the last notice we found: “Please collect the letter at the post office”
- Until October 1899 the writer uses male forms, from 4 November 1899 female ones. In two coded notices of August 1900 the reader is a woman. Perhaps the plain text was a disguise
- A second pair, “Iside”, used another code in the same column in August and September 1899: every letter moved one step
- Left out on purpose: surnames, one address, a go-between and a few private lines

### An example

`maboza` reads “felice” (happy): M becomes F, A becomes E, B becomes L, O becomes I, Z becomes C.

### How we tested it

- The key was made from one notice (29 August 1900) and fixed before the other notices were read
- Test on 49 notices, rule written down before: 32 pass. Of the other 17, seven have too little code, seven hold names or unusual words, three run words together
- 38.2 percent of 621 coded letters stand in words that the newspaper itself prints; the best of 1,000 random keys reaches 3.9 percent
- A second AI reader got 28 coded texts without language or key: same language, same key, 992 of 992 letters the same
- One notice (10 December 1907) was found after the test and is counted apart

### Published by others

Bryce Adams read a love notice in the Gazzetta Ferrarese of 1886 ([cyphersolver no. 5539, 30 December 2026](https://github.com/dbourdeau/cyphersolver/issues/5539)).

TheLightningCount read two notices in Il Piccolo, Trieste, 1909 and 1907 ([cyphersolver no. 5777](https://github.com/dbourdeau/cyphersolver/issues/5777) and [no. 5857](https://github.com/dbourdeau/cyphersolver/issues/5857), 31 December 2026).

Elonka Dunin, Klaus Schmeh and Dennis Müller described coded notices in French newspapers ([HistoCrypt 2024](https://dspace.ut.ee/items/4b15b2d8-617f-44b8-9cc1-a1cd1def3eac)).

## What is not proven

21 of the 32 passing notices repeat only the heading and the signature in code; the new sentences rest on the three long notices, the single words and the second reader. Both readers are AI programs. That all 50 notices belong to the same two people is our assumption. Three words of 29 August 1900, “Cantu demuou afai”, look Sardinian and are not read for sure. The archive has no issues for January to June 1900 and July 1905 to June 1906, and a few notices may be missing.

## How to check it yourself

1. Open page 4 of the newspaper of [29 August 1900](https://archive.org/details/TO00191258_1900_00238) and find the column “Corrispondenze” on the right.
2. Run `python3 decode.py "Tedacco sebiqa mqibadna hqizzoi"`. The words are printed without spaces between some of them: “fraletue” is “fra le tue”.

## Data

- Full page: https://portal.werchota.ai/rome-1899-1907-20270102/ (Italian: https://portal.werchota.ai/rome-1899-1907-20270102/it/)
- Identifiers: Il Popolo Romano, Rome, 6 February 1899 to 10 December 1907; Internet Archive, collection ilpopoloromano, items TO00191258_1899_00036 to TO00191258_1907_00341
- [All 50 notices with our English translation (CSV)](notices.csv)
- [Small program with the key (Python)](decode.py)
