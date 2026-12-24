# Two asteroids in the official catalogue are probably one known moon of Jupiter

**Status: Candidate.** Reported to the Minor Planet Center on 22 December 2026, no decision yet.

**Certainty: Solid.** Two separate calculations, from NASA/JPL and from IMCCE in France, put all 43 positions on Ananke. The Minor Planet Center has not decided yet.

## In plain words

2023 RU186 and 2023 TC214 are listed as two asteroids. All 43 of their recorded positions lie on the path of Ananke, a moon of Jupiter known since 1951. If this is right, two asteroids that do not exist can be removed, and 43 good positions go back to a known moon. We think this is our strongest space case.

## In depth

### What we found

- 43 of 43 positions match Ananke, typically within 0.12 arcseconds
- The dot is in all 41 original photos we could get
- NASA/JPL and the French institute IMCCE give the same answer

### How we tested it

- We tested 72 other bodies near Jupiter and 8 numbered asteroids. The nearest single point of any other moon is 67 arcseconds off
- One hour of wrong time breaks the match: 19 arcseconds instead of 0.12
- On 4 November 2023 a second telescope (station G96) filed Ananke under its own name, in agreement to about 0.15 arcseconds

## What is not proven

One position is off by 0.86 arcseconds, probably a poor measurement, and a steady shift of 0.10 arcseconds is unexplained. The second telescope only confirms 2023 TC214. This repairs the catalogue. It is not a new object. Others found the same kind of mix-up for other entries days earlier (Andrew Lowe and Anton Sibilev, 19 and 20 December 2026). We saw no post about these two.

## How to check it yourself

1. Take the 43 filed positions from [ananke_43_positions.csv](ananke_43_positions.csv), or look up 2023 RU186 and 2023 TC214 at the Minor Planet Center.
2. Ask [NASA/JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) where Ananke was, seen from station I41, at each time.
3. Subtract. Our differences are in the last columns of the file, so you can compare line by line.
4. Then shift the times by one hour. The match should break.

## Data

- Full page with pictures: https://portal.werchota.ai/space-finds/hidden-moon.html
- Identifiers: 2023 RU186 (18 positions), 2023 TC214 (25 positions), both station I41 (Zwicky Transient Facility); Jupiter XII Ananke
- [All 43 positions compared with Ananke](ananke_43_positions.csv)

Each line is one position: the time, the filed place, the distance to Ananke, the name of the original image, and how our own measurement differs from the filed one.
