# 2,800 groups of unidentified sightings that each fit one asteroid orbit

**Status: Candidate.** Not sent to the Minor Planet Center.

**Certainty: Likely.** Our tests passed for the list as a whole. About 1 in 20 groups may still be a known asteroid.

## In plain words

The Minor Planet Center keeps a public file of sightings that nobody could match to an asteroid. We searched it for sightings that belong together. 2,800 groups each fit one orbit and match no known object we could find. The full list is here for anyone to check or use.

## In depth

### What we found

- 272 groups with four or more nights in one season, 2,528 with exactly three
- 48 of them were also seen in other years
- 30 more groups are left out, because other people had already published or sent them, or the Minor Planet Center had already identified them

### How we tested it

- 3,736 of 4,026 known asteroids hidden in the file came back (92.8%), and no group mixed two objects
- False skies gave no false group with four or more nights, and between 0.4 and 4 per search with three nights
- While we worked, the Minor Planet Center itself linked 21 other groups that we had also found. All 21 agreed with ours, and they are not in this list

### Already found by others

These people had published or sent some of the same groups, so we removed them from our list: Varun Mathur ([Zenodo](https://doi.org/10.5281/zenodo.25213981)), Craig Vander Galien ([Zenodo](https://doi.org/10.5281/zenodo.25270138)), Brandon Schlichter and Aayushman Choudhary (project Skydex on GitHub), and the GitHub project brandonyee-cs/decam-tno-hunt.

## What is not proven

This is routine work that others do every day, and we claim neither priority nor discovery credit: under the rules that belongs to the observatories that took the pictures. About 1 in 20 groups may be a known asteroid with a poor orbit (our estimate). Groups with three nights are weaker. We did not look at the pictures. The official file changes every day, so check against the newest copy before use.

## How to check it yourself

1. Pick a group from [candidates.csv](candidates.csv) and find its sightings by name in the [official file](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) (123 MB).
2. Fit one orbit. The misfit should be close to `rms_arcsec`.
3. Check first whether the sightings are still in the file. If not, somebody has already matched them.

## Data

- Identifiers: Isolated Tracklet File (ITF) of the Minor Planet Center; search on the copy of 23 December 2026, 02:27 GMT; all listed sightings still in the copy of 23 December 2026, 03:27 GMT
- [All 2,800 groups with sighting names and preliminary orbits (CSV)](candidates.csv)

### Columns of the CSV

`class` A: four or more nights in one season, B: exactly three. `tracklets`: names of the sightings in the official file. `a_AU`, `e`, `i_deg`: preliminary orbit. `rms_arcsec`: how closely the sightings fit it. `seasons`: number of different years seen.
