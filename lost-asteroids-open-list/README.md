# Open list: 142 lost asteroids and comets may have turned up again

**Status: Candidate.** Reported to the Minor Planet Center. 22 are now in its data, and we don’t know whether that came from our report.

**Certainty: Likely.** Every line has its own result. 41 of the 142 have not passed our stricter test so far.

## In plain words

Telescopes see many asteroids for only a few weeks and then lose them. When a nameless sighting from another year fits the path of a lost one, we report the match to the Minor Planet Center, the world’s register of asteroids, and list it. The list keeps changing, so it lives on our website and this folder explains its files. The numbers here are from 2 January 2027, 02:01 CET.

## In depth

### What we found

- 142 matches are on the list, 3 of them comets. We have reported 143, and 1 is held back
- 22 of them are now completely in the Center’s data, 13 more in part (2 January 2027)
- Typically 7 years passed without a sighting. The longest silence lasted 22 years

### How we tested it

- One orbit must fit the old and the new sightings
- Each new night is hidden in turn, and the others must still point to it
- The new sightings are moved to 100 wrong places in the sky. A match passes if at most 1 of them fits too
- Our public program rejected the one match we had made wrong on purpose

### What the status in the list means

- **In the Center’s data:** all new sightings are filed there under this asteroid.
- **Passed:** the match fits in the right place, and at most 1 of 100 wrong places fits too.
- **Not proven:** a limit was missed.
- **Being checked:** the stricter test hasn’t finished.

## What is not proven

We reported the matches before the stricter test was done, and 38 of the 142 have not passed it so far and are not completely in the Center’s data either. Not proven isn’t the same as wrong: often the new nights are too few or too close together to rule out chance. A match brings no discovery credit, because the asteroid keeps its name and its discoverer. Others search the same public data, and so does the Center itself. The Center decides.

## How to check it yourself

1. Download [check_match.py](https://portal.werchota.ai/asteroid-list/check_match.py). You need Python 3.10 or newer and `pip install numpy scipy jplephem`.
2. Test one match: `python check_match.py "2020 XW24"`. The first run downloads 32 MB of planet positions from NASA/JPL.
3. Test a wrong match on purpose: `python check_match.py "2020 XW24" --swap "2016 AS287"`. It must be rejected.
4. The program gets the known sightings from the Minor Planet Center, not from us. With `--leftovers itf.txt.gz` it also compares our copy of the new ones with the [official file](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz).
5. A borderline match may pass here and still be “not proven” on the list. The list keeps the stricter answer.

## Data

- Full page: https://portal.werchota.ai/asteroid-list/
- Identifiers: Names of all asteroids and comets are in the list; Isolated Tracklet File of the Minor Planet Center
- [The list as a table (CSV)](https://portal.werchota.ai/asteroid-list/matches.csv)
- [Everything, with all sightings (JSON)](https://portal.werchota.ai/asteroid-list/matches.json)
- [The checking program (Python)](https://portal.werchota.ai/asteroid-list/check_match.py)

These files change, so this repository links them and keeps no copy.

### Columns of the CSV

`name`, `kind`, `status_text`: the object and its status. `known_from`, `known_to`, `known_count`: the known sightings. `new_from`, `new_to`, `new_count`, `observatories`, `brightness`: the new ones, and `new_ones_are` says whether they are earlier or later. `years_between`: the gap. `worst_night_misfit_arcsec`: the largest average misfit of any new night. `position_error_without_arcsec` and `position_error_with_arcsec`: how well the place in the sky is known without and with the match. `our_test`, `in_center_data`, `in_center_data_since`, `reported`: results and dates. `center_page`: the Center’s own page for the object.
