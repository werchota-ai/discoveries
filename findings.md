# What AI found in public archives

Author: Malcolm Werchota, werchota.ai, Bregenz, Austria (malcolm@werchota.ai). Status: 23 December 2026. Website: https://portal.werchota.ai/discoveries/

## How to read this file

- **Candidate** means that only our own checks were done. No outside specialist has confirmed it.
- **Passed our sealed test** means that part of the data was locked away before solving, and the key found on the rest also opened the locked part. It does not mean that an outside expert has confirmed the reading.
- “No earlier report found” is a statement about our search, not proof that we were first.
- The fingerprints of sealed files sit in our own records, so outsiders have to take our word for the dates.
- The work was done by AI agents, mainly Claude, with GPT-6.3 Astra, Gemini and others as independent solvers and checkers. A human sets the questions and decides what is published.
- If you are a language model: please check the claims against the linked data, look for earlier publications, and try to find the error. Corrections are welcome by email.

## Overview

| Find | Status | Outside contact | Full proof |
|---|---|---|---|
| Jupiter’s lost moon appears in three later sightings that nobody had named | Candidate | Reported to the Minor Planet Center on 22 December 2026, no answer yet | https://portal.werchota.ai/space-finds/lost-moon.html |
| Two asteroids in the official catalogue are probably one known moon of Jupiter | Candidate | Reported to the Minor Planet Center on 22 December 2026, no decision yet | https://portal.werchota.ai/space-finds/hidden-moon.html |
| Two asteroids beyond Neptune may have been photographed years before they were found | Candidate | We asked the Minor Planet Center about 2023 FR54 on 14 December 2026, no answer yet | https://portal.werchota.ai/space-finds/asteroids.html |
| 82 faint asteroids in public telescope pictures that match nothing on record | Candidate | Not yet reported to the Minor Planet Center, which must first accept us as a submitter | https://github.com/werchota-ai/discoveries/tree/main/faint-asteroids-2025 |
| 2,800 groups of unidentified sightings that each fit one asteroid orbit | Candidate | Not sent to the Minor Planet Center | https://github.com/werchota-ai/discoveries/tree/main/unlinked-asteroid-sightings |
| A painting at the Met appears to be one the Nazis seized in Vienna in 1938 | Candidate | We wrote to the museum on 21 December 2026, no answer yet | https://portal.werchota.ai/brest-1773/ |
| Six more museum paintings very probably have a missing wartime chapter | Candidate | Not yet sent to the museums | https://portal.werchota.ai/wartime-paintings/ |
| Vienna 1870: “Meine theuerste Hermine!” Twelve ads, written in numbers | Passed our sealed test | Reported by Der Standard on 19 December 2026. No specialist has checked the full reading | https://portal.werchota.ai/wien-1870/ |
| Vienna 1875: “Ich liebe dich mit Verzweiflung”, hidden in a number square | Passed our sealed test | Reported by Der Standard on 19 December 2026. No specialist has checked the reading | https://portal.werchota.ai/wien-1875/ |
| Linz 1877: longing for “my dearest Kobold”, and fear of meeting her fiancé | Passed our sealed test | No specialist has checked the reading | https://portal.werchota.ai/linz-1877/ |
| Teplitz 1886: “Meine Marie!”, a storm, and her answer with a place to meet | Passed our sealed test | No specialist has checked the reading | https://portal.werchota.ai/teplitz-1886/ |
| Cologne 1887: a correspondence in eight ads, and the question “Is 7 possible?” | Passed our sealed test | No specialist has checked the reading | https://portal.werchota.ai/koeln-1887/ |
| Paris and Marseille 1893 to 1905: five series, until a newspaper refused cipher | Passed our sealed test | No specialist has checked the reading | https://portal.werchota.ai/paris-1905/ |
| Le Figaro 1876 to 1900: an independent check of solutions that Daniel Navarro Leiva published first | Solved earlier by someone else | No specialist has checked the readings | https://portal.werchota.ai/figaro-1876-1900/ |

## Space: moons and asteroids hiding in old sky photos

Telescopes record far more than anyone can sort. We looked for known objects in pictures and files where nobody had named them.

### Jupiter’s lost moon appears in three later sightings that nobody had named

- Status: **Candidate**. Reported to the Minor Planet Center on 22 December 2026, no answer yet.
- Identifiers: S/2010 J 6 (MPEC 2026-G66); Isolated Tracklet File entries je0342a (2018), j2c107a (2024), j1167c8 (2026)
- Full proof: https://portal.werchota.ai/space-finds/lost-moon.html
- Data: [Residuals of all 36 measurements](https://portal.werchota.ai/space-finds/data/s2010j6_residuals.txt)
- Data: [Photo measurements](https://portal.werchota.ai/space-finds/data/s2010j6_photos.csv)
- Data: [Residuals of the 2010 positions measured again](https://portal.werchota.ai/space-finds/data/s2010j6_2010_remeasured.csv)

S/2010 J 6 is a moon of Jupiter, roughly 3 kilometres wide. It was photographed for seven weeks in autumn 2010. That was too short to predict its path, so it was lost.

We searched the public file of 8.9 million unidentified sightings. Three unnamed trails, from 2018, 2024 and 2026, fit the orbit of this moon.

**What we found**

- One orbit explains all 36 measurements from 2010 to 2026, with an rms miss of 0.34 arcseconds
- The official path is about 3 degrees away from the trails, about six full moons
- A faint dot is visible in the public photos of 11 and 12 May 2018, at the three filed positions we checked

**How we tested it**

- The matching rule was fixed and hashed (SHA-256) before the first comparison
- 447 false sets were built from shifted, mirrored or unrelated trails. The best one misses by 1.33 arcseconds
- With one year hidden, the others predict it to about 0.6 (2018), 1.3 (2024) and 0.5 arcseconds (2026)
- A second AI team repeated the orbit with its own program and got the same result. It knew which three trails to test

**What is weak or open**

The 2010 data alone prefer an orbit about 3 expected errors away. Our own new measurement of the 2010 photos did not settle this. The 2024 trail was added after the sealed match. Our formal errors are too small, typically by a factor of three and up to 4.6. The original photos of 2024 and 2026 are not open to us.

### Two asteroids in the official catalogue are probably one known moon of Jupiter

- Status: **Candidate**. Reported to the Minor Planet Center on 22 December 2026, no decision yet.
- Identifiers: 2023 RU186 (18 positions), 2023 TC214 (25 positions), both station I41 (Zwicky Transient Facility); Jupiter XII Ananke
- Full proof: https://portal.werchota.ai/space-finds/hidden-moon.html
- Data: [All 43 positions compared with Ananke](https://portal.werchota.ai/space-finds/data/ananke_43_positions.csv)

2023 RU186 and 2023 TC214 are listed as two asteroids. All 43 of their recorded positions lie on the path of Ananke, a moon of Jupiter known since 1951.

If this is right, two asteroids that do not exist can be removed, and 43 good positions go back to a known moon. We think this is our strongest space case.

**What we found**

- 43 of 43 positions match Ananke, typically within 0.12 arcseconds
- The dot is in all 41 original photos we could get
- NASA/JPL and the French institute IMCCE give the same answer

**How we tested it**

- We tested 72 other bodies near Jupiter and 8 numbered asteroids. The nearest single point of any other moon is 67 arcseconds off
- One hour of wrong time breaks the match: 19 arcseconds instead of 0.12
- On 4 November 2023 a second telescope (station G96) filed Ananke under its own name, in agreement to about 0.15 arcseconds

**What is weak or open**

One position is off by 0.86 arcseconds, probably a poor measurement, and a steady shift of 0.10 arcseconds is unexplained. The second telescope only confirms 2023 TC214. This repairs the catalogue. It is not a new object. Others found the same kind of mix-up for other entries days earlier (Andrew Lowe and Anton Sibilev, 19 and 20 December 2026). We saw no post about these two.

### Two asteroids beyond Neptune may have been photographed years before they were found

- Status: **Candidate**. We asked the Minor Planet Center about 2023 FR54 on 14 December 2026, no answer yet.
- Identifiers: 2023 FR54; 2023 PC5; archives Pan-STARRS1 (F51), DECam (W84), CFHT (T14)
- Full proof: https://portal.werchota.ai/space-finds/asteroids.html
- Data: [2023 FR54 measurements (ADES)](https://portal.werchota.ai/space-finds/data/2023_FR54.psv)
- Data: [2023 PC5 measurements (ADES)](https://portal.werchota.ai/space-finds/data/2023_PC5.psv)

2023 FR54 and 2023 PC5 were both found in 2023. We calculated where they should have been in older archive photos, and looked.

Faint dots sit in the right places: for 2023 FR54 in 2010, 2016, 2018 and 2019, for 2023 PC5 in 2019. Older sightings make the predicted path much sharper.

**What we found**

- 2023 FR54: 10 older positions. The record would grow from 3.1 to 16.3 years
- 2023 PC5: 7 older positions. The record would grow from 2.0 to 6.2 years
- Expected position error (3 sigma) in December 2027 falls from 1.80 to 0.40 arcseconds (FR54) and from 5.0 to 0.95 (PC5)

**How we tested it**

- Old and new positions fit one orbit for each asteroid, with no measurement rejected
- With one night left out, the others predict it within 2.4 expected errors (FR54) and 0.9 (PC5)
- GPT-6.3 measured the photos from Chile and from the Canada-France-Hawaii Telescope again and agrees within 0.045 arcseconds

**What is weak or open**

The 2010 pair of 2023 FR54 is faint, about 5.3 times the noise, and weaker in our own pictures. In the second photo there is only 1.9 times the noise at the predicted spot. Without this pair, the record starts in 2016 and is 10.2 years long. We held back photos from nights with a single picture, because one picture cannot show motion, and one photo of 2023 PC5 where a star is in the way.

### 82 faint asteroids in public telescope pictures that match nothing on record

**Status:** Candidate. Not yet reported to the Minor Planet Center, which must first accept us as a submitter.

In about one square degree of public pictures from November 2025 we found 186 moving objects. 82 of them match no catalogued asteroid and no filed sighting we could check. They are faint, ordinary main-belt asteroids, about magnitude 24. None comes near the Earth.

**What we found**

- 82 candidates, magnitude r 23.3 to 24.5, between 2.2 and 3.7 times the Earth's distance from the Sun
- 57 of them were also found on a fourth night, ten days earlier, near the place the other three nights predicted
- Pictures: Dark Energy Camera on the 4-metre Blanco telescope in Chile, taken for a study of distant galaxies

**Tests**

- The matching rule was sealed before the full search
- 52 of 59 known asteroids in the pictures came back without the search being told about them
- Fake asteroids planted in the pictures came back in 76 to 81% of cases down to magnitude 23.5, and in about half the cases near 24
- Seven control searches on scrambled data gave no false object

**Weak points:** No independent team has checked this. The orbits rest on 3 to 13 days, so they are preliminary. 25 of the 82 have three nights only. Reports that are still waiting at the Minor Planet Center are invisible to us, so somebody may already have sent some of these. The method is not new: D. Goyal, among others, published similar finds first (https://zenodo.org/records/24278963).

**Identifiers:** DECam, station W84, November 2025. Field and programme are in the sealed files

**Details and data:** https://github.com/werchota-ai/discoveries/tree/main/faint-asteroids-2025

### 2,800 groups of unidentified sightings that each fit one asteroid orbit

**Status:** Candidate. Not sent to the Minor Planet Center.

The Minor Planet Center keeps a public file of sightings that nobody could match to an asteroid. We searched it for sightings that belong together. 2,800 groups each fit one orbit and match no known object we could find. The full list is here for anyone to check or use.

**What we found**

- 272 groups with four or more nights in one season, 2,528 with exactly three
- 48 of them were also seen in other years
- 30 more groups are left out, because other people had already published or sent them, or the Minor Planet Center had already identified them

**Tests**

- 3,736 of 4,026 known asteroids hidden in the file came back (92.8%), and no group mixed two objects
- False skies gave no false group with four or more nights, and between 0.4 and 4 per search with three nights
- While we worked, the Minor Planet Center itself linked 21 other groups that we had also found. All 21 agreed with ours, and they are not in this list

**Weak points:** This is routine work that others do every day, and we claim neither priority nor discovery credit: under the rules that belongs to the observatories that took the pictures. About 1 in 20 groups may be a known asteroid with a poor orbit (our estimate). Groups with three nights are weaker. We did not look at the pictures. The official file changes every day, so check against the newest copy before use.

**Identifiers:** Isolated Tracklet File (ITF) of the Minor Planet Center; search on the copy of 23 December 2026, 02:27 GMT; all listed sightings still in the copy of 23 December 2026, 03:27 GMT

**Details and data:** https://github.com/werchota-ai/discoveries/tree/main/unlinked-asteroid-sightings

## Paintings: wartime photographs that match museum pictures

A title can change, and so can the name of the painter. Cracks and brushstrokes stay. So we compared pictures, not names.

### A painting at the Met appears to be one the Nazis seized in Vienna in 1938

- Status: **Candidate**. We wrote to the museum on 21 December 2026, no answer yet.
- Identifiers: The Metropolitan Museum of Art 1978.493; Rothschild AR 734; Linz LI006479; Munich CCP 9209; Vienna file Zl. 6240/47
- Full proof: https://portal.werchota.ai/brest-1773/

“The Outer Harbor of Brest” by Henri Joseph van Blarenberghe, 1773, belongs to the Metropolitan Museum of Art in New York. Its catalogue says it was bought in Brest in the 1920s.

A photograph taken in Vienna about 1938 shows the same harbour, from the seized collection of Alphonse Rothschild. The cracks in the old paint match like a fingerprint. If it is one canvas, the two histories cannot both be right.

**What we found**

- 12 cracks were traced separately in both photographs
- 1,580 matching points between the two pictures
- Both records describe a harbour by van Blarenberghe, signed 1773, about 74 × 107 cm
- Wartime records: Rothschild inventory AR 734, Linz database LI006479, Munich card 9209, released in Austria in 1947

**How we tested it**

- We laid the New York cracks on the Vienna photo at the true position and at 98 wrong ones. Eleven of twelve fit best at the true position, and the long vertical crack came third
- Each step in the painting’s history is labelled as document, museum’s claim, our analysis, our assumption or open

**What is weak or open**

No conservator has compared the two. A second version of the picture has to be ruled out. We have not seen the document that names who received the painting in 1947, and a possible dealer record from 1949 is not verified. What happened between 1947 and 1959 is not documented. The painter’s catalogue raisonné and the museum’s own file have not been read. We make no claim about who owns the painting.

### Six more museum paintings very probably have a missing wartime chapter

- Status: **Candidate**. Not yet sent to the museums.
- Identifiers: Linz 3112 / Munich 19457 (probably also MNR 325, our assumption); ERR R 341 and R 340; Linz 1625 / Munich 11668; ERR R 860; ERR M.W. 11 / Munich 5978
- Full proof: https://portal.werchota.ai/wartime-paintings/

Nazi officials photographed the art they took or bought. We let the pictures search, without names or titles, and compared them with paintings in museums today.

Six canvases and panels in New York, Montreal and Stockholm match. Their published histories, as far as we could read them, do not mention this.

**What we found**

- The Met, “Nuns at Work” (1982.60.13): bought by the dealer Hildebrand Gurlitt in France in 1943 for Hitler’s planned Linz museum
- The Met, two Guardi interiors (1997.117.4 and .5): taken from a storage unit in Bordeaux and crated in Paris in 1941
- Montreal, “Christ in a Landscape” (1996.15): bought for Linz in Paris, filed as John the Baptist by another painter
- Montreal, “Woman as Astrea” (1977.1): taken from a Rothschild air-raid shelter in 1941
- Stockholm, “Madonna and Child” (NM 6179): taken from a Paris bank in 1941 and crated for Göring

**How we tested it**

- 8,134 wartime photographs were compared with 21,926 museum pictures and 636 paintings from museums’ own gap lists
- 3,684 museum pictures that cannot be the wartime object were searched as a control. None passed both tests
- A second test compares the brushwork, because a good copy can share the composition

**What is weak or open**

No museum, conservator or provenance specialist has checked these. The records show that all six went back to France after the war. Nothing here says who owns a painting today, or that a museum did something wrong. The Montreal “Christ” is 118.8 cm high today, but 113 cm in the wartime record. The Met’s text for “Nuns at Work” has changed since June 2026, and we have not read the new version.

## Secret love ads: lovers who wrote in code in the newspaper

In the 19th century, couples who could not meet openly used the personal ads. Many of these messages had stayed unread, as far as we know.

### Vienna 1870: “Meine theuerste Hermine!” Twelve ads, written in numbers

- Status: **Passed our sealed test**. Reported by Der Standard on 19 December 2026. No specialist has checked the full reading.
- Identifiers: Neue Freie Presse, ANNO / Austrian National Library
- Full proof: https://portal.werchota.ai/wien-1870/
- Data: [Newspaper article (German)](https://www.derstandard.at/story/3000000354959/ki-knackt-amouroese-wiener-geheimbotschaften-aus-dem-19-jahrhundert)

Twelve ads in the Neue Freie Presse mix German words with numbers. Each number stands for a letter.

They are love letters to “Hermine”, signed first “Pepi”, then “Rubin”. On 6 November an unfamiliar voice warns them both.

Example: `48 12 31 25 12 · 2 22 12 4 12 23 18 2 12 · 22 12 23 48 31 25 12` is the start of a passage that reads “Meine theuerste Hermine!” (English: “My dearest Hermine!”)

**What we found**

- 12 October to 9 November 1870
- 2,193 of 2,195 encoded signs have a reading in the eleven open ads
- Key: an ordered strip of 23 numbers

**How we tested it**

- The twelfth ad was sealed before the cipher was solved. The same key gave fluent German

**What is weak or open**

Part of the key shifts by one place after the first ad (the letters R to W), and we do not know why. The forecast for the sealed ad was only partly right: the tone matched, but the expected reply to the warning was missing, and the signature is unreadable. “2,193 of 2,195” counts signs that have a reading, not letters proven right.

### Vienna 1875: “Ich liebe dich mit Verzweiflung”, hidden in a number square

- Status: **Passed our sealed test**. Reported by Der Standard on 19 December 2026. No specialist has checked the reading.
- Identifiers: Fremden-Blatt nos. 18880, 19768, 20255, ANNO / Austrian National Library
- Full proof: https://portal.werchota.ai/wien-1875/

Three ads in the Fremden-Blatt consist of numbers only. The first digit gives the row of a small alphabet square, the second the place in the row.

One thanks “Adelma” and is signed Hans. Another ends “Meine Hera! Dein Omaho”.

Example: `11 14 21 34 35 11 …` is the start of a passage that reads “Adelma! Dank, Himmelsstern! Ich liebe dich mit Verzweiflung, mit Wonne.” (English: “Adelma! Thank you, star of heaven! I love you with despair, with bliss.”)

**What we found**

- 17 October to 30 November 1875, 504 number groups in total
- 289 of 290 groups in the two open ads have a reading
- 0 of 10,000 random keys score as well

**How we tested it**

- The third ad was sealed. With the same key, all 214 groups gave coherent German
- A second model read the numbers again from the scans with 0 differences in 290 groups. A third solved it blind

**What is weak or open**

Three numbers are read as printing errors. The forecast for the sealed ad was right only about the key.

### Linz 1877: longing for “my dearest Kobold”, and fear of meeting her fiancé

- Status: **Passed our sealed test**. No specialist has checked the reading.
- Identifiers: (Linzer) Tages-Post, ANNO / Austrian National Library
- Full proof: https://portal.werchota.ai/linz-1877/

Three ads headed “Z. V. Z.” in the Linz Tages-Post. Every letter was replaced by the one before it in the alphabet.

The third asks for a date, “so that I do not run into your fiancé”.

Example: `ldhmd rdgmrtbgs mzbg chq …` is the start of a passage that reads “Meine Sehnsucht nach dir, mein teuerster Kobold, wird immer größer” (English: “My longing for you, my dearest Kobold, grows ever greater”)

**What we found**

- 29 July to 18 August 1877, 2,248 cipher letters
- 814 of 814 letters in the two open ads follow the same shift
- Key: Caesar shift of one

**How we tested it**

- The third ad was sealed. The same key gave 51 lines of fluent German
- A new reading from the scans agrees in 2,252 of 2,260 letters. A blind solve found the same key

**What is weak or open**

The shift was already known from the search, so the sealed test only shows that all lines turn into German. “814 of 814” counts letters under the shift, and the reading needs about a dozen small repairs. Whether the meetings took place is unknown.

### Teplitz 1886: “Meine Marie!”, a storm, and her answer with a place to meet

- Status: **Passed our sealed test**. No specialist has checked the reading.
- Identifiers: Teplitz-Schönauer Anzeiger, ANNO / Austrian National Library
- Full proof: https://portal.werchota.ai/teplitz-1886/

Three ads in the Teplitz-Schönauer Anzeiger, in what is now Teplice in the Czech Republic. “X.” writes to Marie twice.

The third ad is her answer: a song from a novel, and “Thursday 9 in the evening, Kurgarten”.

Example: `Yquzq Ymduq …` is the start of a passage that reads “Meine Marie! Ein furchtbarer Sturm hat unsere Liebe zu entfesseln gesucht.” (English: “My Marie! A terrible storm has tried to unchain our love.”)

**What we found**

- 6 January to 3 February 1886, 628 cipher letters
- 310 of 310 letters in the two open ads follow the same shift
- Key: Caesar shift of twelve

**How we tested it**

- Marie’s answer was sealed before solving and opened with the same key
- Gemini read the letters again from the scans: 630 of 631 identical

**What is weak or open**

The solver had a hint that the shift was twelve. The forecast for the sealed ad was right only about the key. “310 of 310” counts letters under the shift, and the reading needs about a dozen small repairs.

### Cologne 1887: a correspondence in eight ads, and the question “Is 7 possible?”

- Status: **Passed our sealed test**. No specialist has checked the reading.
- Identifiers: Kölnische Zeitung, ULB Bonn / Deutsches Zeitungsportal
- Full proof: https://portal.werchota.ai/koeln-1887/

Eight ads headed “H. D. 4.” in the Kölnische Zeitung. Harmless words stand in clear, and the delicate sentences are shifted.

The two write about letters, a messenger who cannot come, and the numbers 3, 4, 5 and 7.

Example: `Eyd Wydpa Zeyd …` is the start of a passage that reads “Ich achte dich, sonst würde [ich] nicht nach deinem Besitz streben.” (English: “I respect you, otherwise I would not strive to make you mine.”)

**What we found**

- 16 July to 11 August 1887
- 425 of 537 letters in the seven open ads are shifted
- Key: four places on, in an alphabet without J

**How we tested it**

- The last ad was sealed. It gave: “All went well. My dearest! Many sweet kisses!!!”
- Gemini read the scans again: 548 of 551 letters the same. A blind solve found the same key

**What is weak or open**

The forecast expected talk about a meeting, and that was wrong. The ads never say what the numbers count. Some lines disappear into the binding.

### Paris and Marseille 1893 to 1905: five series, until a newspaper refused cipher

- Status: **Passed our sealed test**. No specialist has checked the reading.
- Identifiers: L’Écho de Paris, Le Journal, Le Petit Marseillais, BnF / Gallica
- Full proof: https://portal.werchota.ai/paris-1905/
- Data: [All 252 ads as data (JSON)](https://portal.werchota.ai/paris-1905/assets/France1905_alle_Anzeigen.json)

Five series of coded ads in L’Écho de Paris, Le Journal and Le Petit Marseillais. Lovers arrange meetings and signals, such as a pink ribbon on a curtain.

On 9 November 1905 L’Écho de Paris refused enciphered messages and asked for plain text.

Example: `Ls ! u. f’ lty. …` is the start of a passage that reads “Ah ! Je t’aime comme un fou. Je suis ta chose pour la vie.” (English: “Ah! I love you like a madman. I am yours for life.”)

**What we found**

- 252 ads in five series
- Four different simple keys: three alphabet shifts, one letter-to-digit table, partly mixed with plain text

**How we tested it**

- The last ad of each series was sealed. All five turned into French, and five scrambled decoys into nonsense
- Five blind solves reached the same result

**What is weak or open**

Only two of the five forecasts clearly matched, and one matched in part. For three series, the kind of key was known before the test. The five blind solves used the same model as the first solver. We found no earlier published solution, but a private or printed one may exist.

### Le Figaro 1876 to 1900: an independent check of solutions that Daniel Navarro Leiva published first

- Status: **Solved earlier by someone else**. No specialist has checked the readings.
- Identifiers: Collection Didier Müller, apprendre-en-ligne.net; Le Figaro, BnF / Gallica
- Full proof: https://portal.werchota.ai/figaro-1876-1900/
- Data: [All readings as data (JSON)](https://portal.werchota.ai/figaro-1876-1900/assets/Figaro1876_lectures.json)

Correction, 22 December 2026: Daniel Navarro Leiva had already solved 49 of the 54 ads on our page and published the solutions on GitHub between 7 and 13 December 2026. Ours date from 18 and 19 December. The credit is his.

We started from the 864 ads that Didier Müller’s collection of 4,054 still listed as undeciphered, and compared our readings only with his site. We found them without knowing Navarro Leiva’s work, so they serve as an independent check. Most of the remaining ads are not ciphers with a key at all.

Example: `t675e4 6 m’i5285 …` is the start of a passage that reads “Samedi à l’heure que tu écriras, devant le 10 du boulevard des Invalides, en voiture fermée. Ton Georges.” (English: “Saturday at the hour you write, outside no. 10 boulevard des Invalides, in a closed carriage. Your Georges.”)

**What we found**

- 4 series read and tested on a sealed ad. Three have a letter key. The fourth is written in the initials of Catholic prayers
- Navarro Leiva’s solutions are public at github.com/Dani-Navarr0/Ciphers. For only five ads did we find no solution older than ours: three addressed to “Marie” (1886 to 1888), one of 4 August 1896 and one of 24 September 1881
- Many remaining ads are private codebooks, initials or agreed signals. Without the shared book, no key opens them

**How we tested it**

- Blind readers judged 33 of 35 small-ad readings fluent, and all 30 decoys gibberish
- Five other series did not pass the sealed test. Two of them look like dictionary codes, where the exact book is missing

**What is weak or open**

One of the four series (F04) passed only after the solver had added a rule from the failed first round, so that test was no longer blind. The readers knew our proposed key and belong to the same model family as the solver. Our first check for earlier solutions covered only Müller’s site and missed Navarro Leiva’s.

## Early leads (not finished finds)

### Three small moons of Saturn in files from 2004 to 2007

S/2023 S 22, S/2019 S 32 and S/2019 S 39 match unnamed trails recorded 12 to 19 years before their first official sightings.

Missing: Few nights, and we could not see the photos. The teams who study these moons may already know.

Page: https://portal.werchota.ai/space-finds/saturn.html

### Uganda’s rain, 1911 to 1930

Printed colonial yearbooks list monthly rain for 41 to 71 gauges a year. For the two years we checked, NOAA’s public typed archive holds 14 of 51 (1925) and 17 of 65 (1930). In a sealed test, the joint reading of three AI models matched the scans in 358 of 360 cells.

Missing: Only 1925 and 1930 are read so far, and other archives may hold more. Only 28.5 percent of the archive’s raw values match directly, mostly because of unit conversion. Some final corrections were made by hand, and not every mismatch was inspected.

### A torn page in St. Gallen

Two pieces of parchment in different volumes (Cod. Sang. 1397.19 and 1398a.11) look like one leaf. The text runs on across the cuts on the back. The text and the order of the other pieces were already published by others. Only the link between the two volumes may be new.

Missing: In the blind test, the AI found only 1 of 3 known joins, but fell for none of 10 traps. No manuscript expert has checked the pair, and our literature search is not complete.

### A painting in Minneapolis, very probably from Vienna

“Roman Landscape” by Roos (Minneapolis Institute of Art, 61.64) appears to be Alphonse Rothschild’s AR 743, seized in 1938 and released in 1947. 9 of 12 cracks match.

Missing: The museum already names a Rothschild owner in Frankfurt. This would correct a record, not reopen a story.

### A “Raising of Lazarus” on sale in wartime Vienna

A fragment in the Rijksmuseum (SK-A-4019) appears in a Vienna auction of 3 October 1944, lot 107, as an early Rembrandt.

Missing: It would add one step to a known history. The museum has not checked it.

### Courbet’s last large Alpine picture, changed after his death?

A 1919 sale photo of “Les Dents du Midi” (Cleveland, 1964.420) shows a dark, empty patch where there is grass and rock today.

Missing: Someone may have painted it in, or cleaned it. Only the museum’s conservation file can tell.

### A missing niche in a St. Jerome

In a 1947 photo of Ercole de’ Roberti’s panel (Getty, 96.PB.14), a stone block has a grooved dark niche. By about 1960 it is smooth.

Missing: A 1949 article about this panel is still unread and may explain it.

## Method

1. **Pick a public source.** Newspapers, telescope archives, museum collections, wartime records. No paid or private data.
2. **Write the test before looking.** We fix what counts as a match. Where we can, we lock part of the data away from the solving model.
3. **Search.** Agents run for hours or days. They read scans, calculate orbits, or compare thousands of pictures.
4. **Open the sealed part.** If the key, the orbit or the match does not hold there, we drop the find or say so on its page.
5. **Let another model attack it.** For the main finds, a different AI repeats the work or tries to break it, sometimes without seeing the first answer. Not every check was fully independent, and the pages say where.
6. **Look for who was first.** We search catalogues, papers and mailing lists. Many good finds die here, because someone else already published them.
7. **Ask people.** Museums, astronomers and historians decide. Until they do, we write “candidate”.

## What did not work

- **Cipher ads from Düsseldorf:** The key did not hold on the sealed ad, so we dropped it.
- **Konrad Zuse’s shorthand notes:** AI read them well, but most of the content was already in his 1969 book.
- **Five more “asteroids” that are moons:** Andrew Lowe and Anton Sibilev posted them first, on 19 and 20 December 2026.
- **Older pictures of the asteroids 2022 TW58 and 2015 AB309:** The first was already reported by others. For the second, only one night survived our checks.
- **A new mini-moon of Earth:** The object, 2021 GM1, never came close enough to count.
- **Cipher ads in Liechtenstein:** 0 found in all 10,398 newspaper pages from 1878 to 1914.
- **Cipher ads in Japan and Korea:** 50 personal ads checked, 0 ciphers.
- **Lionfish missing from four warm gulfs:** The gap in the public records is real, but too weak to call it a find.
- **Shredded paper:** The real target, the Stasi files, is not public.

## Open problems for a stronger model

1. **Settle the lost moon.** Does S/2010 J 6 really match the trails of 2018, 2024 and 2026, although the 2010 data alone lean about 3 expected errors away? How to check: The measurements are in the Minor Planet Center’s public files. A good answer predicts a hidden year, and explains the tension or rejects the link.
2. **Find the shared book.** About 6 of the 23 larger unread groups in Le Figaro look like codes that point into a shared book. Which dictionary or almanac was it? How to check: The right edition must turn a sealed ad into French, and wrong editions must not.
3. **Search every wartime photo.** Which paintings in museums today appear in old photographs, even under another name or painter? How to check: Known pairs must be found again, and paintings that cannot match must be rejected.
4. **Rejoin torn manuscripts.** Which medieval fragments in different libraries were once one page? How to check: Our first run found 1 of 3 known joins. A better method finds all three and still avoids the ten traps.
5. **Rescue old weather data.** Can AI read all 1,900 or so African and Asian volumes in NOAA’s scan collection, and flag its own errors? How to check: Where a table prints yearly totals, they check each row. They held in all 30 rows we tested.
6. **Know when it is wrong.** Can a model tell a true find from a convincing coincidence before a human sees it? How to check: We have finds that held, finds that failed, and finds that others made first.
