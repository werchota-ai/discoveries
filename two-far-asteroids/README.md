# Two asteroids beyond Neptune may have been photographed years before they were found

**Status: Candidate.** We asked the Minor Planet Center about 2023 FR54 on 14 December 2026, no answer yet.

**Certainty: Likely.** One orbit fits old and new positions, and a second AI model measured the photos again. The faint 2010 pair is the weak spot.

## In plain words

2023 FR54 and 2023 PC5 were both found in 2023. We calculated where they should have been in older archive photos, and looked. Faint dots sit in the right places: for 2023 FR54 in 2010, 2016, 2018 and 2019, for 2023 PC5 in 2019. Older sightings make the predicted path much sharper.

## In depth

### What we found

- 2023 FR54: 10 older positions. The record would grow from 3.1 to 16.3 years
- 2023 PC5: 7 older positions. The record would grow from 2.0 to 6.2 years
- Expected position error (3 sigma) in December 2027 falls from 1.80 to 0.40 arcseconds (FR54) and from 5.0 to 0.95 (PC5)

### How we tested it

- Old and new positions fit one orbit for each asteroid, with no measurement rejected
- With one night left out, the others predict it within 2.4 expected errors (FR54) and 0.9 (PC5)
- GPT-6.3 measured the photos from Chile and from the Canada-France-Hawaii Telescope again and agrees within 0.045 arcseconds

## What is not proven

The 2010 pair of 2023 FR54 is faint, about 5.3 times the noise, and weaker in our own pictures. In the second photo there is only 1.9 times the noise at the predicted spot. Without this pair, the record starts in 2016 and is 10.2 years long. We held back photos from nights with a single picture, because one picture cannot show motion, and one photo of 2023 PC5 where a star is in the way.

## How to check it yourself

1. Take the positions from [2023_FR54.psv](2023_FR54.psv) and [2023_PC5.psv](2023_PC5.psv). The format is ADES, which the Minor Planet Center uses.
2. Fit one orbit through them and the known sightings from the Minor Planet Center.
3. Leave out one night at a time and see whether the others still point to it.
4. Test the 2010 pair of 2023 FR54 separately. It is the weakest part.

## Data

- Full page with pictures: https://portal.werchota.ai/space-finds/asteroids.html
- Identifiers: 2023 FR54; 2023 PC5; archives Pan-STARRS1 (F51), DECam (W84), CFHT (T14)
- [2023 FR54 measurements (ADES)](2023_FR54.psv)
- [2023 PC5 measurements (ADES)](2023_PC5.psv)
