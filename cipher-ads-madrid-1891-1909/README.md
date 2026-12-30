# Madrid 1891 to 1909: “Mucho te quiero. Estoy muy triste.”

**Status: Candidate.** Only our own checks. No specialist has checked the readings.

**Certainty: Likely.** Nine ads read on the printed page fit the keys, but one reader copied them, and the other ads rest on digitised text with many gaps. No native speaker or specialist has checked the readings.

## In plain words

A man called Jacinto wrote to a woman through a Madrid newspaper, in numbers. Another man did the same in El Liberal, in more than thirty ads.

## In depth

### What we found

In September 1891 Jacinto wrote in La Correspondencia de España: “I love you very much. I am very sad.” From 1908 to 1909 a man who sometimes signed “H. de S.” placed ads in El Liberal. We found no answer from her.

- Jacinto, 22 and 24 September 1891: two digits are one letter
- El Liberal, 16 May 1908 to 23 August 1909: the message runs from the end to the beginning, some words are also reversed, and digits are vowels (1 u, 2 o, 3 i, 4 e, 5 a)
- In one ad, 23 August 1909, four more digits are letters (6 c, 7 r, 8 l, 9 m). They are learned from that short ad alone
- The table has 37 dates. One of them, 10 January 1908, may belong to somebody else

### An example

`2035-291227-3034-22351434-1927` reads “Mucho te quiero” (English: “I love you very much”).

### How we tested it

- Jacinto: the ad of 24 September was set aside and opened after the key was fixed. It read well. We had seen its numbers before, but took no letters from it
- Jacinto: the best of 20,000 random keys was clearly worse
- Jacinto, printed page of 22 September: all 254 signs fit the key without a correction. The seven places where the digitised text did not fit were machine errors
- El Liberal: of all 120 ways to give five digits to five vowels, ours turns 120 of 127 coded words from seven printed ads into words found in the newspaper, the next best 89. No ad was set aside

### Earlier work

We found no earlier reading of these ads, but our search can have missed one. In 2009 Paulino Valderas Braojos [solved the coded signature](https://elmatenavegante.blogspot.com/2009/04/mensajes-cifrados-1.html) of another Spanish love ad.

Others wrote about ads like these without solving a code:

- Elena Leal Abad, University of Seville: [the language of 1,389 commercial ads](https://idus.us.es/server/api/core/bitstreams/ca562d89-6010-408d-9368-178e60add787/content) in La Correspondencia de España, 1860 to 1925.
- Eduardo Bravo, 2020: [ads in Mundo Gráfico](http://www.agenteprovocador.es/publicaciones/anuncios-telegraficos-el-wallapop-twitter-tinder-y-grindr-de-principios-del-siglo-xx), one of them with words in code (“Hgm2”, “nospung”, “Noptxy”). It came out on 6 March 1912. We know of no solution, and three short words are not enough: many different answers fit.
- Joaquín Barberá and Enrique López Marín, 1892: in the play [¡Mañana… será otro día!](https://archive.org/details/maanaserotrodabo02valv) a character reads the Avisos útiles of La Correspondencia in case Adela has written.
- Adrià Molina, Joana Maria Pujadas-Mora, Paul Puschmann and Josep Lladós, 2024: [a method](https://doi.org/10.1080/1081602X.2024.2416946) for pulling marriage ads out of a digitised Spanish newspaper.

### Published by others

The GitHub user coforfe published many of the same El Liberal notices of 1908 to 1909 on 29 December 2026 at 12:28 CET ([cyphersolver, no. 4994](https://github.com/dbourdeau/cyphersolver/issues/4994), [own collection](https://github.com/coforfe/anuncios-en-clave)). 21 of our 37 dates are in both tables (compared on 30 December 2026). Our page has been public since 25 December 2026. Where the two readings differ, please compare both with the printed page. This is not a race: several people with similar tools now read such texts at about the same time.

## What is not proven

One reader, our AI, copied the nine printed ads; an independent second reading is missing. The other ads rest on digitised text. We cannot be sure that all the El Liberal ads are by one writer: the signature stands on eleven dates, and the same digits for vowels appear in another paper in 1911. Gaps are marked […], guesses [ ] or (?).

## How to check it yourself

1. Run `python3 decode.py`. It turns the digits into letters.
2. Compare with [the table of 37 dates](el_liberal_1908_1909.csv): coded text, whether we read it on the printed page or in the digitised text, our reading and two translations.
3. Look up the issues in the [newspaper library of the Biblioteca Nacional de España](https://hemerotecadigital.bne.es/). If the printed page says something else, please tell us.

## Data

- Page with animations, in Spanish, English and German: https://portal.werchota.ai/madrid-1891-1909/
- [Table of 37 dates in El Liberal](el_liberal_1908_1909.csv) and [the small program](decode.py)
- Digitised text: https://huggingface.co/datasets/PleIAs/Spanish-PD-Newspapers
- Identifiers: La Correspondencia de España, 22 and 24 September 1891; El Liberal (Madrid), 1908 to 1909; Biblioteca Nacional de España
