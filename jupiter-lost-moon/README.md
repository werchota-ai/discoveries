# Jupiter’s lost moon appears in three later sightings that nobody had named

**Status: Candidate.** Reported to the Minor Planet Center on 22 December 2026, no answer yet.

**Certainty: Likely.** A second program gave the same orbit, but it knew which trails to test, and the 2010 data alone lean another way.

## In plain words

S/2010 J 6 is a moon of Jupiter, roughly 3 kilometres wide. It was photographed for seven weeks in autumn 2010. That was too short to predict its path, so it was lost. We searched the public file of 8.9 million unidentified sightings. Three unnamed trails, from 2018, 2024 and 2026, fit the orbit of this moon.

## In depth

### What we found

- One orbit explains all 36 measurements from 2010 to 2026, with an rms miss of 0.34 arcseconds
- The official path is about 3 degrees away from the trails, about six full moons
- A faint dot is visible in the public photos of 11 and 12 May 2018, at the three filed positions we checked

### How we tested it

- The matching rule was fixed and hashed (SHA-256) before the first comparison
- 447 false sets were built from shifted, mirrored or unrelated trails. The best one misses by 1.33 arcseconds
- With one year hidden, the others predict it to about 0.6 (2018), 1.3 (2024) and 0.5 arcseconds (2026)
- A second AI team repeated the orbit with its own program and got the same result. It knew which three trails to test

## What is not proven

The 2010 data alone prefer an orbit about 3 expected errors away. Our own new measurement of the 2010 photos did not settle this. The 2024 trail was added after the sealed match. Our formal errors are too small, typically by a factor of three and up to 4.6. The original photos of 2024 and 2026 are not open to us.

## How to check it yourself

1. Find the three trails je0342a, j2c107a and j1167c8 in the Minor Planet Center’s [public file of leftover sightings](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) (123 MB).
2. Fit one orbit around Jupiter through them and the 2010 measurements of S/2010 J 6. Compare your misses with [s2010j6_residuals.txt](s2010j6_residuals.txt).
3. Hide one year and predict it from the others.
4. The photos of May 2018 are public. Our measurements are in [s2010j6_photos.csv](s2010j6_photos.csv).

## Data

- Full page with pictures: https://portal.werchota.ai/space-finds/lost-moon.html
- Identifiers: S/2010 J 6 (MPEC 2026-G66); Isolated Tracklet File entries je0342a (2018), j2c107a (2024), j1167c8 (2026)
- [Residuals of all 36 measurements](s2010j6_residuals.txt)
- [Photo measurements](s2010j6_photos.csv)
- [Residuals of the 2010 positions measured again](s2010j6_2010_remeasured.csv)

All differences are in arcseconds, observed minus calculated.
