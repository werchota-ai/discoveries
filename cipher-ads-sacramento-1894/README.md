# Sacramento 1894 to 1896: thirteen secret ads that seem to be love messages

**Status: Passed our sealed test.** A candidate reading. No specialist has checked it.

**Certainty: Solid.** A locked ad opened letter by letter, and a second program with another word list found the same alphabet. No outside expert has checked it.

## In plain words

In the 1890s people put short private notes in newspapers. Thirteen of these notes in The Record-Union of Sacramento, California, were written in a secret alphabet. Swap each letter for another one, always in the same way, and they turn into English: “Maybe busy, but come or write. Love and kisses.” We do not know who wrote them, and we are not looking.

## In depth

### What we found

- 7 May 1894 to 24 March 1896, thirteen ads in fifteen printings, 563 letters
- One swap alphabet works for all thirteen. They set up meetings, ask for letters, say goodbye and at last talk about rings
- Of 132 printed words, 24 are marked: 19 with repaired letters, four pieces joined to two words, and one left open

### How we tested it

- The ad of 21 August 1895 was locked away. The alphabet from the others read all 37 letters: “Saturday sure at twelve or before have rings”
- The best of 200,000 random alphabets fits 12 of these 37 letters
- The ad of 3 September 1895 was found after the alphabet was fixed. All 36 letters read without a repair
- A second program with its own copy of the ads and another word list ended in the same alphabet in 51 of 60 random starts

## What is not proven

All readings of the page pictures were made by AI models, and a person should check them. The two letters “sp” in the first ad stay open. “Changte” may be “chance” or “change”, and “giver” is read as “river”. The ad of 11 January 1895 needs five repairs and is the least certain. That one pair is behind all ads is an assumption. We found no earlier solution, but we could not search every archive.

## How to check it yourself

1. Install Python with `pip install numpy wordfreq`, go into this folder and run `python solve.py 60`. It takes about ten seconds and finds the alphabet again.
2. For a test without a computer, take the alphabet in [key.csv](key.csv) and read one ad from [ads.csv](ads.csv) by hand. Each line links the newspaper page.
3. Check our copy of the letters against the scans. That is where an error is most likely.

## Data

- Full page with pictures: https://portal.werchota.ai/sacramento-1894/
- Identifiers: The Record-Union (Sacramento, Calif.), LCCN sn82015104, Library of Congress, Chronicling America
- [Method and controls](METHOD.md)
- [All thirteen ads with date, page, reading and link (CSV)](ads.csv)
- [All 563 letters with their reading (CSV)](letters.csv)
- [The alphabet (CSV)](key.csv)
- [Our copy of the ads, the input for the program (TSV)](transcript.tsv)
- [The solving program (Python)](solve.py)
- [The output of the program (JSON)](solution.json)

We ran the program again on 24 December 2026 in a fresh installation. It gave the numbers above.
