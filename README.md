# Uneven day numbers in Zapotec calendar names

**Gratian Silviu Lungu, Munich. Version 1, 23 December 2026.**
Counting, statistics and text were done with an AI assistant (Claude). The count has not been checked by hand or reviewed by a specialist.

## The observation

Ancient Zapotec inscriptions name people after a day in the 260-day calendar: a number from 1 to 13 plus one of 20 day signs. Over a full cycle every number occurs equally often. In the names on the inscriptions it does not.

![Bar chart of the 13 numbers](chart.png)

| Number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Names | 51 | 46 | 47 | **25** | **67** | 37 | 48 | 47 | **19** | 51 | **22** | **20** | 34 |

514 names, each counted once per site code. An equal share would be 39.5.

- **4, 9, 11 and 12 are rare, 5 is common.** Equal numbers would give a pattern this uneven in fewer than 1 in 10,000 random draws.
- **It does not depend on one place.** These five numbers still stand out when whole sites are resampled at random. Number 1 is a borderline case.
- **At Monte Albán alone it is not significant** (122 names, p = 0.33).

## Is it new?

Not known. No earlier report of this pattern was found by a keyword search of Urcid 2001, in the parts of Urcid 2005 that were read, or in short web searches. That is not a full literature review. Pointers to earlier work are welcome. The observation was sent to Javier Urcid on 22 December 2026.

## Possible explanations

None of these is proven.

1. **Lost dots.** Numbers are written with bars (5) and dots (1). A worn dot turns 4 into 3 or 9 into 8. A simple model with 12% of dots lost fits better than equal numbers (chi-square 41.9 against 65.8), but does not explain why 11 and 12 are so rare.
2. **Choice of names.** Some days may have been avoided. The good and bad positions known for the Aztec calendar (Dibble 1984) do not match this pattern.
3. **Who was recorded.** The inscriptions show a selected group of people, and related people may share names.

A list of colonial Zapotec personal names written in letters could help to decide, because letters do not lose dots.

## Limits

- The data come from a machine-read scan of Urcid's Appendix 1 (book pp. 472–481). Of 702 entries read, 29 had no clear number and were left out.
- Year dates are not included.
- Some codes stand for museums, not find spots, so "once per site" is approximate.
- The same person may appear at more than one site.
- The pattern was noticed first and tested afterwards on the same data. It needs a test on new data.

## Files

| File | Content |
|---|---|
| `counts_by_site.csv` | Number of names per site code and number |
| `analysis.py` | All tests and the chart: `python3 analysis.py` |
| `chart.png` | The chart above |

The book and its full list of names are not included.

## Sources

- Javier Urcid, *Zapotec Hieroglyphic Writing*, Dumbarton Oaks, Washington 2001. Source of all names and numbers.
- Javier Urcid, *Zapotec Writing: Knowledge, Power, and Memory in Ancient Oaxaca*, FAMSI 2005.
- Charles E. Dibble, "Sahagún's Tonalpohualli", *Indiana* 9 (1984), 115–122.

## License

Text and chart: CC BY 4.0. Code: MIT (see `LICENSE`).
