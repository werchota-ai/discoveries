# Madrid 1891 to 1909: “Mucho te quiero. Estoy muy triste.”

**Status: Candidate.** Only our own checks. No specialist has checked the readings.

**Certainty: Likely.** Jacinto’s ads read well, but we have not seen the printed pages, and many words are missing in El Liberal. No native speaker or specialist has checked the readings.

## In plain words

A man called Jacinto wrote to a woman through a Madrid newspaper, in numbers. Another man did the same in El Liberal, in more than thirty ads.

## In depth

### What we found

In September 1891 Jacinto wrote in La Correspondencia de España: “I love you very much. I am very sad.” From 1908 to 1909 a man who sometimes signed “H. de S.” placed ads in El Liberal. We found no answer from her.

- Jacinto, 22 and 24 September 1891: two digits are one letter
- El Liberal, 16 May 1908 to 23 August 1909: the message runs from the end to the beginning, some words are also reversed, and digits are vowels (1 u, 2 o, 3 i, 4 e, 5 a)
- The table has 37 dates. One of them, 10 January 1908, may belong to somebody else

### An example

`2035-291227-3034-22351434-1927` reads “Mucho te quiero” (English: “I love you very much”).

### How we tested it

- Jacinto: the ad of 24 September was set aside and opened after the key was fixed. It read well. We had seen its numbers before, but took no letters from it
- Jacinto: the best of 20,000 random keys was clearly worse
- El Liberal: of all 120 ways to give five digits to five vowels, ours makes 46 of 166 coded words into dictionary words, the next best 28. No ad was set aside

### Earlier work

We found no earlier reading of these ads, but our search can have missed one. In 2009 Paulino Valderas Braojos [solved the coded signature](https://elmatenavegante.blogspot.com/2009/04/mensajes-cifrados-1.html) of another Spanish love ad.

Others wrote about ads like these without solving a code:

- Elena Leal Abad, University of Seville: [the language of 1,389 commercial ads](https://idus.us.es/server/api/core/bitstreams/ca562d89-6010-408d-9368-178e60add787/content) in La Correspondencia de España, 1860 to 1925.
- Eduardo Bravo, 2020: [ads in Mundo Gráfico](http://www.agenteprovocador.es/publicaciones/anuncios-telegraficos-el-wallapop-twitter-tinder-y-grindr-de-principios-del-siglo-xx), one of them with words in code (“Hgm2”, “nospung”, “Noptxy”). We know of no solution.
- Joaquín Barberá and Enrique López Marín, 1892: in the play [¡Mañana… será otro día!](https://archive.org/details/maanaserotrodabo02valv) a character reads the Avisos útiles of La Correspondencia in case Adela has written.
- Adrià Molina, Joana Maria Pujadas-Mora, Paul Puschmann and Josep Lladós, 2024: [a method](https://doi.org/10.1080/1081602X.2024.2416946) for pulling marriage ads out of a digitised Spanish newspaper.

## What is not proven

Everything rests on digitised text; we have not seen the printed pages. We cannot be sure that all the El Liberal ads are by one writer: the signature stands on ten dates, and the same digits for vowels appear in another paper in 1911. Gaps are marked […], guesses [ ] or (?).

## How to check it yourself

1. Run `python3 decode.py`. It turns the uncorrected digits into letters.
2. Compare with [the table of 37 dates](el_liberal_1908_1909.csv): digitised text, our reading and two translations.
3. Look up the issues in the [newspaper library of the Biblioteca Nacional de España](https://hemerotecadigital.bne.es/). If the printed page says something else, please tell us.

## Data

- Page with animations, in Spanish, English and German: https://portal.werchota.ai/madrid-1891-1909/
- [Table of 37 dates in El Liberal](el_liberal_1908_1909.csv) and [the small program](decode.py)
- Digitised text: https://huggingface.co/datasets/PleIAs/Spanish-PD-Newspapers
- Identifiers: La Correspondencia de España, 22 and 24 September 1891; El Liberal (Madrid), 1908 to 1909; Biblioteca Nacional de España
