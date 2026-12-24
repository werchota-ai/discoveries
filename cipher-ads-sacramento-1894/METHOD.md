# Method and controls: thirteen coded ads, The Record-Union, Sacramento, 1894 to 1896

Status: candidate reading. No outside expert has checked it. As of 23 December 2026.

## Material
- The Record-Union (Sacramento, Calif.), LCCN sn82015104, Library of Congress, Chronicling America. Digitised by the University of California, Riverside.
- Thirteen different ads, fifteen printings, 7 May 1894 to 24 March 1896, all under "Personals". Page 4, from March 1896 page 5.
- 563 letters in all.

## The system
A simple substitution: each printed letter stands for one real letter, always the same. Word breaks are kept. See `key.csv`. J, Q and Z do not occur in the readings. The printed letter C occurs once ("forg?ve") and is probably a slip for B.

## Steps
1. The search run found lines of unusual letters in the machine-read text of the paper.
2. Two transcriptions (A and B) were made from the page pictures by separate AI runs. For this check a third one (C) was made before A, B or the key were opened.
3. The three differ only in the ad of 18 June 1894. Word 1 is TSDRP (B and C right, A wrong). The second letter of the last word looks like "u" (A and B right or doubtful, C wrong at first). C was corrected after 8x enlargement; the file `transcript.tsv` has a note on it. B also left a worn P or F open on 7 May and 14 November 1895. The numbers below were computed with the corrected copy, `transcript.tsv`.
4. The search run locked one of twelve ads (21 August 1895, chosen by a checksum), solved the other eleven and applied the key once.
5. The check run solved the ads again with its own program (`solve.py`), its own transcription and another word list (wordfreq). It used patterns of four letters inside words and hill climbing from random starts.
6. The thirteenth ad (3 September 1895) was found after the key was frozen. Its machine-read text was seen first, then the page picture was read letter by letter. The picture confirms all 36 letters.

## Results of the check run
- 51 of 60 random starts end in the same best alphabet. The next best result scores far lower (-2735.7 against -1951.9).
- With all thirteen ads: the same alphabet.
- Search key and check key agree on every letter except the single printed C.
- Locked ad, key from the other eleven: "saturday sure at twelve or before have rings", 37 of 37 letters inside English words.
- 200,000 random alphabets on the locked ad: best 12 of 37 letters.
- 200 solver runs on letter-shuffled ads, best alphabet applied to the locked ad: best 12 of 37.
- Each of the twelve ads left out in turn: it reads the same, except for letters that occur in no other ad (P in "hope" and "sp", and the printed C).
- Thirteenth ad with the frozen key: "maybe busy but come or write love and kisses", 36 of 36 letters.
- The same alphabet was searched for in 22,797 pages of the paper (January 1891 to December 1899) and 13,133 pages of other California papers held locally. Only the known ads came up. The search is not complete: because of reading errors in the machine text it found 11 of the 15 known printings.

## Weak points
- All readings of the pictures were made by AI models. A person should check them.
- The locked ad is one short text. The person or program reading it can see that it is the same system.
- Of 132 printed words, 24 are marked: 19 with repaired letters, four pieces joined to two words ("thank", "farewell"), and one ("sp") left open. They are marked on the page and in `letters.csv`. 11 January 1895 has five of them and is the least certain ad.
- "Changte" (14 September 1895) may be "chance" or "change". "Giver" (29 May 1894) is read as "river". "sp" (7 May 1894) is open.
- That one pair is behind all ads is an assumption. The texts do not prove it.
- Machine-read text has errors. More ads of this kind may be hidden in it.

## Run it
Put `solve.py` and `transcript.tsv` in one folder. Run `python solve.py 60` with numpy and wordfreq installed. It takes about ten seconds and writes `solution_rerun.json`.
