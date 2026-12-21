# BF-02 · Four matching code rows overstate what is visible

21 December 2026 · [Plan](plan.md) · [Diagnostic added after format inspection](boundaries.md) · [Sources and attribution](sources.md)

The four matching code rows in **BM.128072 and K.10395** contain 20 overlapping adjacent positions. A conservative manual screen retains **8**. Keeping a debatable expanded group raises that to **12**. None of the four rows retains all its positions. The relationship is already noted by an editor. This is an audit of one known example, with no claim of a new identification or physical join.

## Manual review before comparison

The two identifiers were known before planning. The text candidates at one-based positions 3–6 in BM.128072 fall under a tentative reverse and tentative column 3 heading, numbered 1′–4′. The note instead identifies the obverse. Positions 12–15 in K.10395 fall under reverse column 3′ and carry line numbers 6–9. The note uses a prime on its starting line reference. Preserve the discrepancies and consult a specialist before resolving either. The positions below are ordinals in this particular export. They do not resolve a side label.

The code rows agree token for token. Screen the union of questionable positions on both sides. Do not delete a token and close up the space. Each retained pair requires both positions to survive in both records on that row.

| Compared rows | Code slots | Positions withheld in strict check (one-based) | Reason | Strict pairs |
| --- | ---: | --- | --- | ---: |
| 3 ↔ 12 | 9 | 1–2 | A broken-away span includes a full and part of a second reading on the first fragment. | 6 |
| 4 ↔ 13 | 8 | 1–3, 5–8 | The first three include full or partial restoration. Two final transliteration units appear to expand into four code positions. Withhold the entire expansion. | 0 |
| 5 ↔ 14 | 4 | 1 | Unknown sign on both sides. | 2 |
| 6 ↔ 15 | 3 | 1, 3 | Unknown at the start. The final sign carries a damage flag in one record. | 0 |

| Screen | Rows retaining every exported position | Adjacent positions by row | Sum |
| --- | ---: | --- | ---: |
| Equal strings alone | 4 | 8, 7, 3, 2 | 20 |
| Mask X only | 2 | 8, 7, 2, 1 | 18 |
| Exclude X, partial and full restorations and damage | 0 | 6, 4, 2, 0 | 12 |
| Also withhold the expanded group | 0 | 6, 0, 2, 0 | 8 |

The two strict runs occur on nonconsecutive rows. The more permissive decision creates consecutive positive rows. The difference matters for an order filter. These are **positions** in an export, not distinct sign pairs, independent signs, complete ancient lines or the BF-01 retrieval score. Unknown leading spans exist even where the code omits them. The expanded group may be legitimate normalization. No photograph, new reading or validated sign-by-sign collation settles that question here.

## What a first corpus pass can support

The pinned sample contains 1,000 records with 1,000 distinct nonempty IDs. It is a convenience sample. All have ATF and sign strings. No records were excluded. There are 411 populated CDLI numbers and 928 populated British Museum IDs, each unique among its populated entries. No record has a top-level joins field. **Missing joins metadata does not mean there are no joins.** The [external catalogue](sources.md) lists K 16761 with K 10395. K.16761 does not occur as its own record ID in this batch.

Before any split, group K.10395 with that linked piece and catalogue aliases. Exclude this development pair, all linked pieces and their alternate entries from blind evaluation. Do not use catalogue notes, headings, line numbers, IDs, translations or cross-references as matching features. There are 630 records with nonempty note text. A further leakage risk is the 768 parallel-reference lines beginning with two slashes in 89 records.

The small reader excludes blank, heading, dollar, hash and parallel metadata lines from text candidates. It counts 26,673 candidates and 9,503 other ATF lines. Counting code rows with a literal newline separator preserves 620 empty rows in 213 records. Every record then agrees in row count. Python's splitlines method loses a final empty code row in 35 records. Agreement of counts alone cannot validate every mapping.

| Literal flag | Affected rows | Affected records |
| --- | ---: | ---: |
| Opening square bracket in text body | 23,493 | 996 |
| Three dots in body | 16,919 | 943 |
| Damage marker in body | 8,541 | 920 |
| Question mark in body | 5,657 | 878 |
| X token in exported codes | 9,818 | 933 |

Flags overlap. Bodies start after the first period of each candidate. This is a syntax inventory for the pinned sample. A bracket around an unknown extent need not contain any proposed restoration. No general ATF parser or automatic assessment of sign presence is claimed.

## Can the order rule cross a structural break?

The additional diagnostic examined 25,673 neighboring code rows within records. A review flag marks an intervening ATF heading or a dollar line containing the standalone English word “missing” or “broken”. A single ruling alone is permitted here. Of 18,539 transitions where each side offers at least one adjacent pair without an X or question-mark token, **439 in 312 records** are flagged.

| Flag | All transitions | Records | Both rows offer a code pair | Records |
| --- | ---: | ---: | ---: | ---: |
| Heading | 1,507 | 851 | 435 | 309 |
| Gap wording | 113 | 74 | 31 | 28 |
| Both flags | 90 | 59 | 27 | 24 |
| Either flag | 1,530 | 852 | 439 | 312 |

A heading might mark a continuous passage crossing columns. Other gap expressions may escape the English filter. These counts warrant review, not 439 rejected matches. Until the structure is checked, preserve a boundary and evaluate sensitivity to allowing the transition.

**Synthetic conversion.** For invented tokens A, restored B and surviving C write `A ? C`. This supplies no adjacent pair. For two intact lines separated by a missing line, use `["A B", "", "C D"]`. Both pairs survive individually but they cannot support consecutive lines.

## Reproduce

Use CPython 3.12.16, standard library only. Obtain the [exact example](sources.md) outside the checkout subject to its terms. For example, on a system with curl and a temporary directory, run from the repository root.

```sh
folder=$(mktemp -d)
curl --fail --location --output "$folder/fragments.json" \
  https://raw.githubusercontent.com/ElectronicBabylonianLiterature/transliterated-fragments/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/ebl/fragments.json
python corpus_audit.py "$folder/fragments.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
```

We obtained the file through GitHub's file interface at the same revision. The CLI checks its Git blob ID before applying the manual masks. The repository tests use only invented examples. A second AI agent independently reproduced the position counts and boundary totals on the same file. Manual decisions require Assyriological review. No general search, held-out benchmark or estimate of real retrieval accuracy was run.
