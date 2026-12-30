# Gothenburg 1874: “Many children, and a big house”, a stranger’s wish in secret numbers

**Status: Passed our sealed test.** The test was done for the two notices of 1874. An unknown “teckentydare” (sign-reader) solved the code in 1874.

**Certainty: Likely.** The key from Alfred’s notice opens the stranger’s answer. No Swedish speaker has checked the readings, and the part of 1880 rests on machine text only.

**Page public since:** 26 December 2026, 23:39 CET

## In plain words

Alfred congratulated Ada in a newspaper, in numbers. Three days later a stranger who had solved the code answered in it.

## In depth

### What we found

On 6 July 1874 Alfred congratulated Ada in Göteborgsposten, in a number code. On 9 July somebody answered in the same numbers: “Alfred and Ada! May the Lord give you good luck, many children, and a big house to hold them, wishes a sign-reader.” Coded notices of 1880 from two Gothenburg newspapers are here too, from machine text.

- Göteborgsposten, 6 and 9 July 1874: 219 letters, one mixed key, 1 is e, 2 is b, 3 is h
- Göteborgsposten, 7 August 1880, machine text only: the editors solved two notices, made fun of them and kept the text to themselves. Sophie is angry about gymnasts, and Robert says that the old man will not let him travel. The number of a letter depends on its place in the word
- Göteborgs Handels- och Sjöfartstidning, 28 February to 17 March 1880, machine text only: seven notices. In our analysis their numbers count letters on the pages of a book. We have not found the book
- The table has four texts of 1880, the ones our page shows. The notice of 16 March 1880 is cut short on purpose, because it goes on to name people

### An example

`9.13.9!` reads “Ada!” with the key of 1874: 9 is a, 13 is d.

### How we tested it

- 1874: a program learnt the key from the notice of 6 July only and got 22 of its 23 numbers right
- That key opened the notice of 9 July, which had been put aside: 105 of 107 letters. We corrected two ourselves, the b in “barn” and the u in “hus”
- The best of 40,000 random keys gave nothing like Swedish
- March 1880: the key learnt from two notices opened a third that had been put aside. All three are machine text

### Published by others

The unknown “teckentydare” solved Alfred’s code within three days in July 1874. The credit for the solution belongs to this person. The editors of Göteborgsposten solved the two notices of August 1880 and described the system.

The GitHub user bryceadams published the same two notices of 6 and 9 July 1874 on 29 December 2026 at 17:35 CET ([cyphersolver, no. 5144](https://github.com/dbourdeau/cyphersolver/issues/5144)). Our page has been public since 26 December 2026, 23:39 CET. This is not a race: several people with similar tools now read such texts at about the same time.

## What is not proven

Everything from 1880 rests on machine text. We have not seen those printed pages, so single numbers and words may be wrong. In the notices of August 1880 three numbers do not fit the rule. No Swedish speaker has checked the readings. What the printed “B—” before “Okändt” means is open. We found no earlier published solution up to 26 December 2026, but Google Books and Reddit could not be searched. We do not know who the people were, and we did not look.

## How to check it yourself

1. Run `python3 decode.py`. It applies [the keys](key.csv) to [the table](notices.csv) and repairs nothing, so you see every misprint.
2. For 1874, open the printed pages of [6 July](https://digitalt.kb.se/dark-8462524/part/1/page/3) and [9 July](https://digitalt.kb.se/dark-8462657/part/1/page/4) and compare the numbers.
3. For 1880, look up the pages at [tidningar.kb.se](https://tidningar.kb.se) and tell us where the print differs from our copy. Damaged numbers are likely: 21 (r) sometimes became 2 (c).
4. Do you know a Swedish book of 1880 or earlier with a page 61 that begins “och ändå jag vill icke”, or something close to it? We filled gaps in that line.

## Data

- Full page: https://portal.werchota.ai/gothenburg-1874/
- Identifiers: Göteborgsposten, 6 July 1874, page 3, 9 July 1874, page 4, and 7 August 1880, page 1; Göteborgs Handels- och Sjöfartstidning, 13 March 1880, page 3, and 16 March 1880, page 4; National Library of Sweden
- [Six texts with coded numbers, reading, translation and link (CSV)](notices.csv)
- [The keys (CSV)](key.csv)
- [Small program that turns the coded text into letters (Python)](decode.py)
- Machine text of 1880: Språkbanken Text, [Kubhist 2](https://spraakbanken.gu.se/resurser/kubhist2), CC BY 4.0
