# Vienna 1870 to 1873: “Today sad news, France beaten!”, 53 love notices written in page and line numbers

**Status: Candidate.** Only our own checks. As far as we could find on 1 January 2027, nobody has described or read this series.

**Certainty: Likely.** The key came from one half of the notices and then opened the other half. But we worked from machine-read text, not from the printed page, both readers were AIs, and the dictionary has not been found.

**Page public since:** 1 January 2027, 19:43 CET

## In plain words

For three years one writer sent secret notices to a woman through a Vienna newspaper. The numbers are pages and lines of a French dictionary, and the book itself is still missing.

## In depth

### What we found

Between 4 August 1870 and 10 September 1873 the Viennese daily Fremden-Blatt printed 53 private notices that are mostly numbers. Each pair is a page and a line of a French dictionary of about 580 pages. Of 2,288 number pairs we can read 2,217. They tell of a secret love during the war of 1870, of stolen letters, a quarrel, a meeting, and a silence at the end.

- 22 August 1870: “Today sad news, France beaten! That is the end of the prologue. Only now will the real drama unfold, in several acts”
- 24 August 1870 corrects it in the same code: the fifteenth word of the day before yesterday must read “se” instead of 479,19. The fifteenth code of 22 August is indeed 479,19
- 4 December 1870, a notice meant to mislead: “If anyone ever suspected our correspondence, this insertion, made in my absence, will surely convince them of the contrary”
- 10 September 1873, the last one: “Your silence plunges me into despair.” She should write to “Arthur, number 1001”, at the post office in Salzburg
- Names and places are spelled with single numbers, the page on which a letter begins: 528, 451, 291, 188, 487, 528 is T-R-I-E-S-T

### An example

`376, 44` reads “nouvelle” (news): page 376, line 44 of the dictionary.

### How we tested it

- The rule was written and hashed first. The notices were then split by hash into two halves, and the key was made from one half only and locked
- The locked key covers 858 of the 1,188 codes (72 percent) in the half that was kept back
- 2,000 random keys, 1,000 of them with real French words in dictionary order: none gave word sequences as good as the locked key
- A second AI reader saw only the raw notices and the hint that the numbers may be page and line of a dictionary. It chose the same word in 302 of 323 codes
- Of 371 neighbours in the locked key, 357 stand in alphabetical order (96 percent)
- After the test we added or changed about 280 codes from the sense of the sentences. The column “when” in the key marks them

### Published by others

French dictionary codes in Le Figaro were read without the book by the GitHub user Tarrucks on 28 December 2026 ([cyphersolver, no. 4799](https://github.com/dbourdeau/cyphersolver/issues/4799)). So the kind of code is not new.

Other coded notices from the same newspaper, of 1885 and of 1913 to 1914, were published by bryceadams on 30 December 2026 ([no. 5540](https://github.com/dbourdeau/cyphersolver/issues/5540) and [no. 5542](https://github.com/dbourdeau/cyphersolver/issues/5542)). They use other keys.

## What is not proven

The printed dictionary has not been found, so single words can be wrong, above all rare ones. “France”, “beaten” and “Metz” are among the codes added after the test. 71 codes are not read. Nobody has compared our copy of the numbers with the printed pages. Both readers were AIs; no French speaker and no outside expert has checked the readings. Many issues of 1871 to 1873 are missing in the text we used, so notices may be missing. Google Books was not searched. That one writer wrote all 53 is our conclusion from the one key and the references between them. We do not know who these people were, and we are not looking. One name that is spelled out and one very private line are left out on purpose.

## How to check it yourself

1. Run `python3 decode.py 1870-08-22`. It applies [the key](key.csv) and [the letters](letters.csv) to [the table](notices.csv) and repairs nothing.
2. Open the newspaper page that the table links and compare the numbers. Our copy of them is where an error is most likely.
3. Count the codes of 22 August 1870 up to number 15, and then read the correction of 24 August.
4. If you own a French dictionary printed before August 1870 with about 580 pages, look at page 575, line 33. If “vous” stands there, and “mon” on page 360, line 54, please tell us.

## Data

- Full page: https://portal.werchota.ai/vienna-1870-1873-20270101/
- Identifiers: Fremden-Blatt, Vienna (Austrian National Library, ANNO, code fdb), 53 issues from 4 August 1870 to 10 September 1873; text from Europeana Newspapers, Public Domain Mark
- [All notices with coded text, words from the key, short English and link to the page (CSV)](notices.csv)
- [The key, 652 codes (CSV)](key.csv)
- [The page on which each letter begins (CSV)](letters.csv)
- [Small program that turns the numbers into words (Python)](decode.py)
