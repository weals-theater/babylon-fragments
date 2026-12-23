# BF-36 · What a missing word in the palace library tells us

**23 December 2026 · Exploratory · [Plan](plan.md) · [Catalogue checks](sources.md) · [Search](../../unplaced_fragments.py)**

The last word of a line on a prayer tablet is lost. A medical
tablet preserves the missing verb. K.2106 reverse 64′ and K.6067
colophon 7′ share 15 consecutive readings before the gap. The second
copy supports the existing restoration about placing tablets in the
palace for consultation. These tablets contain different works. Their
common ending is a royal library inscription.

We checked **ten pairs selected from 22,563 records**, plus one
calibration pair. **None of the ten warranted a new attribution.**
Six matches involved royal colophons, one pair shared two known
prayers, one repeated legal wording and two shared a ritual formula.
The strongest three results in the first queue all used the same
catalogue entry for a type of inscription. An empty field in an older
export is a poor guide to what scholars have identified.

## What the search returned

The sparse group had no publication, ORACC edition, traditional
reference, introduction text or note text. Of 8,182 such records,
5,068 lacked a genre and 3,114 had one. The first queue includes
every pair with at least one of the 5,068. The second includes the
remaining pairs with a sparse member. The other 14,381 records served
as potential counterparts and supplied a separate calibration pair.

| Queue | Forward pairs | Forward windows | Reversed pairs | Reversed windows | Both | Forward only | Single run | Single without forward |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No genre | 2,733 | 6,236 | 459 | 2,344 | 327 | 2,406 | 2,826 | 1,527 |
| Genre recorded | 1,397 | 3,153 | 530 | 1,603 | 392 | 1,005 | 1,351 | 833 |
| Combined | 4,130 | 9,389 | 989 | 3,947 | 719 | 3,411 | 4,177 | 2,360 |
| Neither sparse | 14,842 | 43,319 | 4,071 | 27,590 | 2,940 | 11,902 | 9,955 | 5,959 |

There were 151,133,813 possible pairs with a sparse member. An
inverted index found 6,490 pairs satisfying either forward or single
criteria. We reviewed six forward-only pairs and four single-line
pairs without a forward hit. **The other 6,480 are unclassified.**
We made no substitutions when the description supplied the answer.

A forward window shares two different three-reading sequences in
successive text rows, one per row and in the same order, with four
or more distinct readings across them. Reversal switches one window's
row order. The separate single-line test needs six or more consecutive
readings with four or more distinct ones. Shared readings can reflect
an editor's conventions. Overlapping windows and pairs reusing the
same record are dependent.

## Bounded review

The locators below are one-based raw ATF rows in archive order,
including headers and notes. They show the **first** forward window
or the best single alignment. The run is the longest qualifying one
anywhere in the pair. The last numeric column is the highest count of
distinct shared adjacent pairs on a reviewed row alignment, using
[match.py](../../match.py). All eleven pairs had zero reverse hits.

| Record pair | First rows | Windows | Run | Pair score | Assessment |
| --- | --- | ---: | ---: | ---: | --- |
| Asb.c / K.2106 | 2–3 / 150–151 | 10 | 15 | 14 | Type c and a catalogued copy |
| Asb.c / Rm-II.196 | 2–3 / 23–24 | 10 | 11 | 13 | Same type, main ritual uncertain |
| Asb.c / K.6293 | 3–4 / 5–6 | 9 | 15 | 14 | Same type, joined to K.6797 |
| K.155 / Sm.1055 | 69 / 7 | 0 | 13 | 12 | Royal library warning |
| K.7239 / Sm.1374 | 30 / 15 | 0 | 13 | 12 | Different colophon types q and c |
| K.2106 / SU-1951.34 | 64–65 / 20–21 | 10 | 6 | 5 | Sîn 3 and Gula 1a |
| HS.452 / HS.453 | 7–8 / 6–7 | 9 | 10 | 9 | Separate Nippur sales |
| K.2106 / K.6067 | 151–152 / 32–33 | 7 | 15 | 14 | Type c on prayers and remedies |
| K.3654 / K.3794 | 68 / 4 | 0 | 13 | 12 | Repeated divination formula |
| K.3794 / Sm.718 | 4 / 30 | 0 | 13 | 12 | Same K.3794 opening |
| IM.76950 / IM.76994 | 2, 4 / 51, 53 | 29 | 9 | 8 | Calibration, calendars for different months |

We ranked forward-only pairs by window count then run length.
Single-only pairs were ordered by run length. Sorted IDs broke ties.
All three forward cutoffs were unique. At 13 readings we retained
two of four tied single hits in the first queue and both tied hits in
the second. In the prayer pair, six windows fall in Sîn 3 and four
in Gula 1a. On the sales, the longest overlap is part of a clause
barring future claims. In the calendar pair, translation metadata
between consecutive rows accounts for the skips in raw row numbers.

Our [source review](sources.md) distinguishes entries, joined
manuscripts and formulae. The eleven pairs involved 17 record IDs.
None of the reviewed pairs establishes a physical join. The count
of unresolved leads meeting the planned criteria is zero. Both
predictions held in this limited review. Larger numbers of forward
than reversed matches do not measure discovery probability.

## Controls and coverage

- The [BF-04 rerun](../adjacent-passages/result.md) reproduced
  16 forward, eight reverse and 22 single-line pairs before scoring.
  We inspected parser behavior on the first numbered row at zero-based
  archive offsets 0, 4, 13, 60, 100, 150, 2150, 4700, 5384, 7200,
  9100, 10220, 11821, 13680, 16700, 18830, 21110 and 22711.
- We applied the [frozen exclusion list](excluded.txt) to 23,289
  records. In precedence order we removed both K.5808 entries,
  K.2960 with unmarked prose, 149 earlier aliases, 191 references in
  earlier notes, 49 other records sharing identical ATF and 334 more
  with shared identifiers. That removes 726 records under 725 IDs.
  See [the exclusion method](../../SOURCES.md#bf-36--search-beyond-the-pilot).
- The [BF-04 parser](../../adjacent_passages.py) ignored 47,730
  metadata rows, kept 67,978 structural barriers and considered
  311,226 text rows. It rejected 77,981 complex rows. Another 82,325
  had no surviving run. This left 150,920 rows in 19,377 records.
  A triplet survived in 89,629 rows and a six-reading run in 35,984.
  The parser omits many damaged and complex readings. Supplied or
  uncertain words never bridge runs. No row failed bracket balance.
- We tested 720 preprocessed passages from [nine other works](../gilgamesh-lines/plan.md)
  against different chapters, excluding shared witness and group IDs.
  Of 230,400 passage pairs, zero passed forward, four reversed and
  four shared a single run. The passages overlap. The four single hits
  involved just three witness pairs. The preprocessing differs from
  raw ATF. This control cannot estimate precision in the archive.

## Reproduction

Use CPython 3.9 or newer from the repository root. CPython 3.14.6
passed 296 tests and all six README examples. Keep inputs and local
output outside Git. The commands verify the pinned files in Python.

```sh
set -eu
folder=$(mktemp -d)
pilot=https://raw.githubusercontent.com/ElectronicBabylonianLiterature/transliterated-fragments/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68
curl -fsSL --compressed "$pilot/ebl/fragments.json" -o "$folder/pilot.json"
curl -fsSL --compressed "$base/data/gaps/controls.json" -o "$folder/controls.json"
curl -fsSL https://zenodo.org/api/records/10018951/files/fragments.json/content -o "$folder/full.json"
python match.py
python match.py --minimum 3
python match.py review-example.json
python match.py review-example.json --no-review
python match.py batch-example.json --limit 2
python match.py batch-example.json --limit 2 --no-diversity
python -m unittest discover -s tests -v
python adjacent_passages.py "$folder/pilot.json"
python unplaced_fragments.py "$folder/full.json" "$folder/controls.json"
```

A separate AI-assisted implementation reused the parser and frozen
mask but indexed individual triplets and checked the opposite row.
It compared runs independently and reproduced all queue counts,
boundaries, IDs, windows, longest runs, 122 row scores and controls.
Trimming whitespace from publication fields changed two record
classifications and no hits. No change to the planned screen or
production search. No independent tablet collation.

A next search should separate named colophons and generic contract
language before taking the shortlist, then prioritize distinct
unplaced records with specific agreement in the body of the text.
