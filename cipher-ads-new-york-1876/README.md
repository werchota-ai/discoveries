# New York and Chicago 1871 to 1879: “Letter concealed in box of bonbon 14th by express”

**Status: Candidate.** Only our own checks. For four of the five we found no earlier solution; ajbeling published the notice of 15 September 1874 a few hours before our page.

**Certainty: Likely.** Two AI readers copied the print without knowing our readings, and the keys turn it into English. The bonbon notice has only 24 coded letters, and no outside expert has checked the readings.

**Page public since:** 30 December 2026, 11:58 CET

## In plain words

Five short coded notices in two American newspapers can be read with four simple keys. One was published by somebody else hours before us.

## In depth

### What we found

On 5 February 1876 L. asked E. on the front page of the New York Herald: “Letter concealed in box of bonbon 14th by express. Is it safe?” The words that mattered were printed in code. Four more notices from New York and Chicago open with keys that are just as simple. A sixth, of 22 February 1876, is still closed.

- New York Herald, 5 February 1876, L. to E.: the alphabet backwards. That “14th” means Valentine’s Day is our guess
- New York Herald, 19 July 1879: “My darling, wait for me at ‘Red Card’, will reach you at 9:32. Love.” Each letter moved by one place
- New York Herald, 15 September 1874, D. to C.: “A great success so far. Trial about 7 or 8 October, four weeks. My lawyer says Allie may go away to England now.” Thirteen places. Known before us, see below
- New York Herald, 6 October 1874, to C.: “Note for Mary Stuart in Post Office Providence.” A mixed alphabet. “Mary” is likely, not certain: Mark or Karl would fit too
- Chicago Tribune, 30 April 1871: “Don’t you want clothes … send money when you feel you can … write soon, very weary.” One place. The print is full of slips, and parts stay open
- Still unsolved: UZOHR YLQQLN and xxlw (or xzlw) in the Herald of 22 February 1876

### An example

`YLC` reads “BOX” when the alphabet is written backwards: Y is B, L is O, C is X.

### How we tested it

- A program searched the machine text of 17.9 million American newspaper pages, up to 1922. The keys for four notices came from that text and were locked before we saw the printed pages
- Two AI readers from different makers copied the letters from the page pictures without knowing our readings
- 2,000 scrambled copies of each notice: none did as well for July 1879, September 1874 and Chicago. For the bonbon notice 1 did as well in one copy and 5 in the other
- The key of October 1874 came from the print itself. It was not locked before

### Published by others

The GitHub user ajbeling published the notice of 15 September 1874 on 30 December 2026 at 04:25 CET ([cyphersolver, no. 5343](https://github.com/dbourdeau/cyphersolver/pull/5343)). Our page followed on the same day at 11:58 CET. The credit for this notice goes to ajbeling. This is not a race: several people with similar tools now read such texts at about the same time.

The raw letters of the bonbon notice were already in [Frostbyrne’s list](https://github.com/Frostbyrne/agony-ciphers), without a reading. The blog [yeoldenews](https://yeoldenews.tumblr.com/post/792704848954097664) published the coded exchange of “Josie and Jerry” from the same newspaper in August 2025.

## What is not proven

For four of the five notices we found no earlier solution, but Google Books has not been searched, and we have not read the whole blog yeoldenews. We repaired letters: four in September 1874 (in “far”, “England”, “ever” and “may”), several in Chicago, among them the whole word “clothes”. In the bonbon notice the print says “conceald”, and one of our two readers saw an O in place of the C in “box”. One reader saw 9:82 for 9:32. That L. and E. of 5 and 22 February are the same people is an assumption, and so is the link between the two notices of 1874. We do not know who wrote them, and we are not looking.

## How to check it yourself

1. Run `python3 decode.py`. It applies [the keys](key.csv) to [the table](notices.csv) and repairs nothing, so you see every misprint. In the table, only the words in { } are coded.
2. Or take a pencil: write the alphabet, write it backwards below, and read `XLMXVZOW YLC`.
3. Each line of the table links the real page at the Library of Congress. In the Herald, look at the left column of page 1. Our copy of the letters is where an error is most likely.
4. If you can read UZOHR YLQQLN, please tell us.

## Data

- Full page: https://portal.werchota.ai/new-york-1876/
- Identifiers: New York Herald, LCCN sn83030313, 15 September 1874, 6 October 1874, 5 February 1876, 22 February 1876 and 19 July 1879, page 1; Chicago Tribune, LCCN sn82014064, 30 April 1871, page 4; Library of Congress, Chronicling America
- [Five notices and the unsolved one, with coded text, reading and link (CSV)](notices.csv)
- [The keys (CSV)](key.csv)
- [Small program that turns the coded text into letters (Python)](decode.py)
