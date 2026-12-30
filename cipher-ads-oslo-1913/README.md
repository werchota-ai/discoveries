# Oslo 1913: “I love you more than life”, three “Halo!” notices and four from other years

**Status: Passed our sealed test.** The test was done for “Halo!” only. A writer in Aftenposten had solved such a series by 1914, without printing the words.

**Certainty: Likely.** A “Halo!” notice that was put aside opened with the key from the other two. No Norwegian speaker has checked the readings, and the short notices rest on simple counting keys.

**Page public since:** 26 December 2026, 23:39 CET

## In plain words

A man wrote to a woman through Aftenposten in a secret alphabet. Notices from Stavanger, Arendal and Oslo hide their words in numbers.

## In depth

### What we found

In the summer of 1913 three notices headed “Halo!” stood in Aftenposten, Kristiania (now Oslo). Each letter stands for another letter: “A greeting to the most beautiful woman on earth, my lovely little wife. I love you more than life.” Our page also shows coded notices from Stavanger 1878, Arendal 1889 and Oslo 1927. A fourth “Halo!” notice, of 6 August 1913, was found by somebody else.

- Aftenposten, 25 July, 3 August and 10 August 1913: 320 letters, 316 of them fit one key. The notice of 10 August is signed N
- Arendal, 15 December 1889: Nils asks Kaja to come down to the jetty on Sunday at half past five. 182 numbers with a mixed key
- Stavanger, 7 and 8 May 1878: “The trip is arranged”, and the next day “Nothing will come of the trip”. 1 is a, 2 is b, and so on
- Oslo, 25 May 1927: “Bin ich im Schlaf bei dir”, almost a line from the German folk song “Wenn ich ein Vöglein wär”. The same counting row, turned round. It is the latest one we can show; there may be later ones

### An example

`dbddm ryim.` reads “lille kone” (English: “little wife”).

### How we tested it

- Halo!: the key was found with two notices. The third was put aside, and the same key opened it
- The best of 100,000 random keys was clearly worse on that third notice (−4.44 per letter, ours −3.53; closer to zero is more Norwegian)
- Arendal: the key learnt on one half opened the other half. The best of 40,000 random keys was clearly worse
- All notices of our own were read on a picture of the newspaper page

### Published by others

A writer in [Aftenposten of 2 August 1914](https://www.nb.no/items/URN:NBN:no-nb_digavis_aftenposten_null_null_19140802_55_386_2) had solved such a “Halo!” series and said so, without printing the words. The credit for that belongs to this writer, and the article led us to the notices. It says only “a paper”; that it means these notices is our assumption.

The GitHub user bryceadams published the three “Halo!” notices, and a fourth of 6 August 1913 that we did not have, on 29 December 2026 at 19:10 CET ([cyphersolver, no. 5167](https://github.com/dbourdeau/cyphersolver/issues/5167)). The notices from Stavanger 1878 followed in the same minute ([no. 5168](https://github.com/dbourdeau/cyphersolver/issues/5168)). Our page has been public since 26 December 2026, 23:39 CET. The credit for the fourth notice goes to bryceadams. We compared it with the picture of the page, and our key opens it, except that v stands for y there. This is not a race: several people with similar tools now read such texts at about the same time.

## What is not proven

No Norwegian speaker has checked the readings. “My lovely little wife” does not prove a marriage; it can be a pet name. In “Telefoner til mig fra d. hjem” we take “d.” for “your”. Arendal has several misprints, and the part in [ ] in the table is not certain. We found no earlier published solution up to 26 December 2026, but Google Books and Reddit could not be searched. We do not know who wrote the notices, and we did not look for the people.

## How to check it yourself

1. Run `python3 decode.py`. It applies [the keys](key.csv) to [the table](notices.csv) and repairs nothing, so you see every misprint.
2. Every line of [the table](notices.csv) links the newspaper page at the National Library of Norway. Compare our copy with the print.
3. If you can read Norwegian from around 1900, please look at our readings and tell us what is wrong.

## Data

- Full page: https://portal.werchota.ai/oslo-1913/
- Identifiers: Aftenposten, 25 July, 3, 6 and 10 August 1913 and 25 May 1927; Vestlandske Tidende (Arendal), 15 December 1889; Stavanger Amtstidende, 7 and 8 May 1878; National Library of Norway
- [Eight notices with coded text, reading, translation and link (CSV)](notices.csv)
- [The keys (CSV)](key.csv)
- [Small program that turns the coded text into letters (Python)](decode.py)
- We show no pictures: the library marks its copies of Aftenposten CC BY-NC-ND
