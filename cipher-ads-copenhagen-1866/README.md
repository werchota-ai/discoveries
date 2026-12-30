# Copenhagen 1866 and 1873: “Father is at home”, and a circle of friends whose key got out

**Status: Candidate.** Only our own checks. We found no earlier solution, but we could not search everything.

**Certainty: Likely.** Two keys turn 19 printed notices into Danish. One AI reader copied the print, and no Danish speaker or specialist has checked the readings.

**Page public since:** 26 December 2026, 15:38 CET

## In plain words

Jacobo and Julie arranged a meeting in numbers. Seven years later a circle of friends used another number code, until the key was out.

## In depth

### What we found

In May 1866 Jacobo wrote to Julie in Dagstelegraphen that he would come on Sunday. Her answer: “Father is at home. Do not come to the farm, but to the place you know. Your Apricot.” In January 1873 a circle of friends, who call themselves a society, put 17 notices in another number code into Dagens Nyheder. On 17 January E. warned them all: “The key has been betrayed or worked out.”

- Dagstelegraphen, 24 and 28 May 1866: two notices, 221 letters. All fit one row that counts backwards from n to a and goes on with o
- The Sunday he meant was 27 May. Her answer was printed on Monday the 28th
- Dagens Nyheder, 8 to 19 January 1873: 17 notices, 3,510 coded letters, one mixed key. Most stand under the heading 61711217, which we cannot explain
- The friends write about lunch, wild boar, a priest in the rain and “the double coachman”. Letters stand for their names

### An example

`9.14.20.20.10.18` reads “Fatter” (English: “Father”) with the key of 1866: 9 is f, 14 is a, 20 is t.

### How we tested it

- 1866: the key a program learnt from one notice opens the other
- 1873: a program learnt the key from the two notices of 8 January only. It gave 22 of its 23 signs the same letter as our key, and with it the 15 other notices read as Danish
- 500 random keys gave nothing like it
- We looked at the printed page of every notice in the table

### Published by others

The key of 1873 was out in 1873: E. says so in print, “betrayed or worked out”. So somebody outside the circle may have read these notices then. We found no printed solution.

We know of nobody who has published these 19 notices. The GitHub user ajbeling published four other coded notices from Copenhagen, of 1889, on 28 December 2026 at 08:04 CET ([cyphersolver, no. 4610](https://github.com/dbourdeau/cyphersolver/issues/4610)). Our page has been public since 26 December 2026, 15:38 CET. This is not a race: several people with similar tools now read such texts at about the same time.

## What is not proven

One AI reader copied the print; an independent second copy is missing. In the texts of 1873 we corrected about 30 single letters where the print is plainly wrong. Spaces, capitals and punctuation are ours. No Danish speaker has checked the readings, and a Danish reader may hear more in the jokes. That Julie and Jacobo were a couple is an assumption, and the names may be invented. Google Books could not be searched. We do not know who the writers were, and we are not looking for families.

## How to check it yourself

1. Run `python3 decode.py`. It applies [the keys](key.csv) to [the table](notices.csv) and repairs nothing, so you see every misprint.
2. The Royal Danish Library offers the scans in yearly batches: [Dagstelegraphen](https://loar.kb.dk/handle/1902/7968) and [Dagens Nyheder](https://loar.kb.dk/handle/1902/7920). There is no link to a single page, so search by date.
3. [Our page](https://portal.werchota.ai/copenhagen-1866/) shows the clippings beside the letters. If you read old Danish, please tell us what we misheard.

## Data

- Full page: https://portal.werchota.ai/copenhagen-1866/
- Identifiers: Dagstelegraphen, 24 and 28 May 1866; Dagens Nyheder, 8 to 19 January 1873; Royal Danish Library, open collection
- [All 19 notices with coded numbers, reading, translation and link (CSV)](notices.csv)
- [The keys (CSV)](key.csv)
- [Small program that turns the coded text into letters (Python)](decode.py)
