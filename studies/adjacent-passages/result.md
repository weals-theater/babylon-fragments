# BF-04 · Two passages recovered, one catalogue number to check

**22 December 2026 · Exploratory · [Plan](plan.md) · [Sources and concordance](sources.md)**

The two-line search returned **16 record pairs**. A search with one passage read in reverse still found six of them, including the three most frequent pairs. Of the ten remaining pairs, only **BM.82991 and CBS.13939** matched at two separate places. A published edition already aligns both passages. This is a useful check that the search can find a known parallel without a title. We found no basis here for announcing a new text or join.

## Two matches in one published edition

The search used only surviving transliteration runs as defined below. After ranking we compared the line labels, museum notes and Walter Farber's 2014 score of *Lamaštu*. A witness is one surviving copy of a text. The score lays out the readings of different copies at each position.

| Raw ATF rows in BM / CBS | BM.82991 in witness c | CBS.13939, witness b | Composite location | Farber |
| --- | --- | --- | --- | --- |
| 9–10 / 66–67 | III 7′–8′ | II 18′–19′ | Series II 23–24 | p. 99 |
| 25–26 / 72–73 | IV 4–5 | II 22′–23′ | Series II 84–85 | p. 107 |

The positions are far apart in the composite text. Reading across the two windows as one four-line passage would be an error. The eBL example names **BM.76442** in the note for BM.82991. Farber's pp. 46 and 58–59 give **BM.76642** in the corresponding group. The [source check](sources.md) leaves this discrepancy open for a curator. No upstream record was changed.

## What order adds

| Screen | Distinct ID pairs | Matched pairs of two-line windows |
| --- | ---: | ---: |
| Same order | 16 | 27 |
| Reverse second window | 8 | 19 |
| Same order, excluding any pair that also matched in reverse | 10 | 11 |

The last row is a descriptive breakdown added after scoring. It was never a new acceptance threshold. The 16 pairs involve only 24 IDs. Six pairs producing 16 of the 27 forward matches also pass reversal somewhere. One repeated four-reading expression can supply two distinct overlapping triplets on both lines. The [tests](../../tests/test_adjacent_passages.py) show how such a repetition passes in either direction.

In 100 within-record line shuffles, the counts for 0, 1, 2, 3, 4, 5 and 6 pairs occurred 9, 29, 22, 16, 14, 9 and 1 times respectively. The mean was 2.28, the median 2. The observed count exceeds the entire shuffled range. Shuffling also disrupts headings' local context, repeated runs and clustering of legible lines. This comparison cannot isolate ancient transmission or estimate a probability of discovery.

The secondary search found 22 pairs sharing at least six consecutive readings on a single line. Seven overlapped the primary set, including four of the ten that did not reverse. Fifteen appeared only in this second search. The union has 31 pairs. There is no complete answer key.

## Bounded review

The first ten pairs follow the planned order by number of matching windows, then ID. Positions are the first alignment in each pair, counted as one-based raw ATF rows including metadata. The two counts are forward and reversed window alignments. Descriptions below are short assessments of the pinned context. Outside verification is specified in the [source notes](sources.md).

| Pair | Rows | Counts | What argues against a new attribution |
| --- | --- | ---: | --- |
| BM.96933 / CBS.6890 | 5–6 / 4–5 | 6 / 7 | Recurring liturgical language. The first record draws on a published copy and a parallel. |
| BM.35188 / BM.40090 | 10–11 / 87–88 | 3 / 3 | Calendar and ritual. Overlapping triples within one repeated expression suffice. |
| BM.96933 / CBS.11389 | 6–7 / 31–32 | 3 / 3 | Recurrent mourning formula, sharing a record with the first hit. |
| BM.82991 / CBS.13939 | 9–10 / 66–67 | 2 / 0 | Both positions are already aligned in *Lamaštu*. See above. |
| CBS.11389 / CBS.6890 | 31–32 / 4–5 | 2 / 1 | Closes the same three-record cluster. Counting its edges as independent would inflate support. |
| 1883,0118.448 / BM.38669 | 9–10 / 16–17 | 1 / 0 | Similar openings in omen material, differing continuations. The latter cites K.12764 and duplicates. Unresolved. |
| BM.134529 / DT.178 | 26–27 / 10–11 | 1 / 2 | Repeated technical language, stronger in reverse. |
| BM.32426 / BM.34376 | 17–18 / 11–12 | 1 / 0 | Goal-Year texts, ADART VI 98 and 123. Number filtering leaves a shared formula and removes distinctions. |
| BM.34138 / BM.46280 | 26–27 / 11–12 | 1 / 0 | The second record explicitly cites the first in its Love Lyrics parallels. |
| BM.34138 / BM.67554 | 10–11 / 7–8 | 1 / 0 | The first record already names the other and cites Lambert. |

The five strongest single-line-only results follow longest run then ID. Each length counts literal readings.

| Pair | Rows | Length | Caution |
| --- | --- | ---: | --- |
| BM.34138 / BM.40090 | 8 / 89 | 9 | Shared place expression in lyric and ritual contexts. |
| BM.40090 / BM.45381 | 95 / 83 | 9 | The same ritual record recurs alongside Love Lyrics material. |
| BM.32656 / BM.40090 | 57 / 88 | 8 | Both describe ritual at the same temple in Babylon. |
| 1881,0204.323 / BM.38537 | 11 / 53 | 6 | A short day formula occurs in litany and prayer contexts. |
| 1881,0204.323 / CBS.4506 | 11 / 27 | 6 | Same litany row again. The second record's description is tentative. |

Unreviewed pairs remain unclassified. A shared formula can be real even when it fails to identify a unique composition. The separate baseline, reversal and shuffle counts all reuse the same records.

## Coverage and reproduction

- Starting from 1,000 records we excluded the seven exposed IDs listed in the plan. The 993 remaining records imply 492,528 possible unordered pairs. An inverted index screens them without reading each pair by hand. Different IDs may still represent related fragments. This is an exploratory search with no train/test split or absent-work performance claim.
- We ignored 2,064 metadata rows beginning with `#` or `//`. The 7,380 structural slots include blank lines, headings and rulings. Of 26,501 candidate text rows, 8,276 were rejected as complex and 7,826 had no surviving run. No remaining row failed bracket balancing.
- Strip one initial language shift from the four in the code. Reject rows with remaining parentheses, angle brackets, vertical bars, slash, ampersand, dollar or percent. Break at every word touched by square brackets and every word outside the exact sign grammar. Split accepted words on dots and hyphens, preserve case and subscripts and continue across accepted word boundaries. These are readings chosen by editors. Their identity does not guarantee identical wedges.
- There were 43,447 retained reading tokens across 10,399 rows in 795 records. Contiguous runs of at least three readings occurred in 5,929 rows in 628 records. At least six occurred in 2,217 rows in 355 records. Of 22,017 adjacent text slots, only 3,065 in 437 records had a triplet on both rows. This skew favors long, readable records.
- Match distinct triplets on successive rows with at least four different readings across them. Hold structural slots fixed, permute all text rows including unusable ones within each ID, in sorted ID order, using a single Python Random stream seeded with 192712. The single-line screen requires at least four distinct readings across the full shared run.
- Before scoring we spot-checked parser behavior on 18 candidate rows at zero-based positions 3, 81, 208, 522, 933, 1541, 2778, 4080, 5702, 7112, 8861, 9925, 12014, 14457, 17682, 20317, 23235 and 25420 in sorted ID and source order. This check cannot rule out all parsing errors.

Use CPython 3.12.16, standard library only, from the repository root. Download the unmodified input outside the checkout. The program checks the Git blob and prints counts with review locators.

```sh
folder=$(mktemp -d)
curl -fL https://raw.githubusercontent.com/ElectronicBabylonianLiterature/transliterated-fragments/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/ebl/fragments.json -o "$folder/fragments.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python adjacent_passages.py "$folder/fragments.json"
```

An AI assistant ran the search. A separate implementation enumerating cross-record triplet placements on the same input reproduced the main counts, reversed counts and shuffled distribution. This checks implementation consistency. Both use the same editorial source and rules. No external replication, specialist collation or fresh validation set yet. The planned search and review limits were unchanged.
