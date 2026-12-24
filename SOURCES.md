# Sources and reuse

The public example and tests use invented data. This repository includes no imported transliterations, museum photographs or upstream program code.

## Generated cases

[BF-01 generator v1](synthetic_study.py) produces invented signs, reference passages, damaged queries and absent controls locally. Seeds 1927 and 2026 define separate splits. The [study report](studies/ordered-pairs/result.md) gives the provenance and commands. This generator draws no material from the corpus below.

[BF-03 generator v2](fallback_study.py) uses fresh invented works with seeds 3101 and 3102. The [fallback study](studies/order-fallback/result.md) varies the overlap of absent controls in five settings that share the evaluation works. No external data is required.

## Corpus

- [Electronic Babylonian Literature](https://www.ebl.lmu.de/) is the place to check current identifications. Record the date and stable catalogue references for every comparison.
- [Transliterated Cuneiform Tablets of the Electronic Babylonian Library Platform](https://openhumanitiesdata.metajnl.com/articles/148/files/65ce03d0e876f.pdf) describes the corpus and its separate rights for data and software. The paper gives [the archived data DOI](https://doi.org/10.5281/zenodo.10018951).
- The paper lists the published `fragments.json` snapshot under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Give attribution, link the license, describe changes, observe the noncommercial restriction and share adaptations under the applicable share-alike terms. Check terms separately for API updates, translations and images.
- [The eBL loader and parser](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments) are available under the MIT License. The upstream example includes a first batch of 1,000 fragments. Record the exact revision and verify the parser against the selected data version.

### Disjoint pairs in Gilgameš XI

The [study](studies/disjoint-pairs/result.md) uses the [electronic Babylonian Library edition](https://www.ebl.lmu.de/corpus/L/1/4) of the Poem of Gilgameš, Standard Babylonian XI, edited by Andrew R. George and revised by Geraldina Rozzi and Enrique Jiménez (edition record dated 2022-10-13).
We retrieved the [saved edition](https://github.com/mitchhs12/gilgamesh_ds/blob/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw/Standard_Babylonian_XI.json) on 2026-12-22.
The [source project](https://github.com/mitchhs12/gilgamesh_ds/tree/bb1cda24d10603e2ab37a88efa6af40701b72a68) credits the eBL contributors and specifies [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) for its adapted eBL readings.
The local noncommercial check filtered words, marked gaps and compared literal pairs. Only counts and structural diagnostics are reported. Keep the download outside Git and observe the source terms for any adaptations.

### BF-05 · Local masked retrieval

[BF-05](studies/masked-retrieval/result.md) uses the [1,000-record eBL example](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments/blob/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/ebl/fragments.json), 22 December 2026. Credit Yunus Cobanoglu, Jussi Laasonen, Fabian Simonjetz, Ilya Khait, Sophie Cohen, Zsombor Földi, Aino Hätinen, Adrian Heinrich, Tonio Mitto, Geraldina Rozzi, Luis Sáenz and Enrique Jiménez, [2024](https://doi.org/10.5334/johd.148). Observe [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) for the data. The noncommercial local test screens rows, masks a code and reports only aggregate counts. No transliterations, derived passages, images or upstream code are bundled. No equivalence to a specific Zenodo release is assumed.

## Earlier research

Fabian Simonjetz, Jussi Laasonen, Yunus Cobanoglu, Alexander Fraser and Enrique Jiménez, 2024. [Reconstruction of Cuneiform Literary Texts as Text Matching](https://aclanthology.org/2024.lrec-main.1197/) · [Paper](https://aclanthology.org/2024.lrec-main.1197.pdf).

The authors report up to 94% top-three retrieval on an artificial-fragment task. Separately, an expert reviewed 300 candidates for *Maqlû* and identified three previously unrecognized manuscripts. The first figure does not estimate the chance that a new catalogue suggestion is correct.

[The authors’ n-gram matcher](https://github.com/ElectronicBabylonianLiterature/ngram-matcher) is a reference for a future comparison. Our small pair-count baseline was written independently. Check the terms of the precise upstream release before redistributing any part of that implementation.

## BF-04 · Adjacent passages

The [source notes](studies/adjacent-passages/sources.md) give the pinned eBL example, the ATF specification, the Penn catalogue, the manuscript concordance and the published alignment used to check the two Lamaštu windows. A related museum number differs across sources. Keep it unresolved in the input.

## BF-06 · Gilgameš XII

[Poem of Gilgameš, Standard Babylonian XII](https://www.ebl.lmu.de/corpus/L/1/4) in the electronic Babylonian Library, edited by Andrew R. George, revised by Geraldina Rozzi and Enrique Jiménez. The edition metadata gives 2022-10-13 as its publication date. BF-06 used a [saved display](https://github.com/mitchhs12/gilgamesh_ds/blob/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw/Standard_Babylonian_XII.json) and [nine-work controls and credits](https://github.com/mitchhs12/gilgamesh_ds/tree/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/gaps) from mitchhs12/gilgamesh_ds, retrieved 2026-12-22. The [source project](https://github.com/mitchhs12/gilgamesh_ds/tree/bb1cda24d10603e2ab37a88efa6af40701b72a68) describes its adapted eBL readings as [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). We filtered words and compared literal pairs locally. This repository contains aggregate results and independent code. See the [snapshot hashes](studies/gilgamesh-lines/plan.md).

## BF-09 · Two works, three displays

[BF-09](studies/pair-support/result.md) compares the following electronic
Babylonian Library editions, accessed 22 December 2026.

- [Poem of Gilgameš XI](https://www.ebl.lmu.de/corpus/L/1/4/SB/XI) and
  [XII](https://www.ebl.lmu.de/corpus/L/1/4/SB/XII), edited by Andrew R. George,
  revised by Geraldina Rozzi and Enrique Jiménez. The two saved displays come
  from [mitchhs12/gilgamesh_ds](https://github.com/mitchhs12/gilgamesh_ds/tree/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw).
- [Descent of Ištar](https://www.ebl.lmu.de/corpus/L/1/8/SB/-), edited by
  Albert Setälä, revised by Zsombor J. Földi, Aino Hätinen, Enrique Jiménez
  and Geraldina Rozzi. We retrieved the
  [display](https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display)
  directly to apply the same word exclusions to both works.

The [plan](studies/pair-support/plan.md) records the exact files and hashes.
See the [eBL corpus description](https://www.ebl.lmu.de/about/corpus) and
[eBL reuse information](https://www.ebl.lmu.de/about). Respect the
[CC BY-NC-SA 4.0 terms](https://creativecommons.org/licenses/by-nc-sa/4.0/)
for eBL readings. The study filtered words and compared sign positions
locally for noncommercial research. Only code, invented examples and
aggregates are included. No translations, images or source readings are
distributed.

## Evidence to share

Prefer museum identifiers, source links, code, counts and line references. Verify image permissions with the relevant collection. Keep original data, access credentials and hidden answer keys outside the public repository.

## BF-02 · Local inspection of a real example

The [input register](studies/corpus-audit/sources.md) identifies the exact eBL file, usage terms, notation, code references and an external join catalogue. Only the analysis code, counts, locators and manual masks are shared.

## BF-15 · Nine works beyond Gilgameš

On 22 December 2026 we accessed the following Standard Babylonian
editions in the [electronic Babylonian Library](https://www.ebl.lmu.de/corpus/).
The [input register](studies/withdrawal-across-works/inputs.json) gives
the display URLs, SHA-256 digests and witness exclusions. The Ištar file
and the separate Gilgameš XI control are the pinned BF-09 snapshots above.

| Edition | Editors | Revisions |
| --- | --- | --- |
| [Poem of Creation I](https://www.ebl.lmu.de/corpus/L/1/2/SB/I) | Adrian C. Heinrich | Zsombor J. Földi, Enrique Jiménez |
| [Erra Epic I](https://www.ebl.lmu.de/corpus/L/1/5/SB/I) | Enrique Jiménez | Tonio D. N. Mitto, Zsombor J. Földi, Aino Hätinen, Geraldina Rozzi |
| [Descent of Ištar](https://www.ebl.lmu.de/corpus/L/1/8/SB/-) | Albert Setälä | Zsombor J. Földi, Aino Hätinen, Enrique Jiménez, Geraldina Rozzi |
| [Theodicy](https://www.ebl.lmu.de/corpus/L/2/1/SB/-) | Adrian C. Heinrich, Tonio Mitto | E. Jiménez |
| [Righteous Sufferer I](https://www.ebl.lmu.de/corpus/L/2/2/SB/I) | Aino Hätinen | Zsombor J. Földi, Adrian C. Heinrich, Enrique Jiménez, Tonio D. N. Mitto |
| [Counsels of Wisdom](https://www.ebl.lmu.de/corpus/L/2/3/SB/-) | Zsombor J. Földi | Adrian C. Heinrich, Enrique Jiménez, Tonio D. N. Mitto |
| [Great Prayer to Šamaš](https://www.ebl.lmu.de/corpus/L/3/4/SB/-) | Geraldina Rozzi | Tonio D. N. Mitto, Adrian C. Heinrich, Enrique Jiménez |
| [Great Prayer to Nabû](https://www.ebl.lmu.de/corpus/L/3/5/SB/-) | Geraldina Rozzi | Tonio D. N. Mitto, Adrian C. Heinrich, Enrique Jiménez, Aino Hätinen |
| [Bullussa-rabi’s Hymn to Gula](https://www.ebl.lmu.de/corpus/L/3/7/SB/-) | Zsombor J. Földi | Adrian C. Heinrich, Enrique Jiménez |

See the [eBL corpus description](https://www.ebl.lmu.de/about/corpus)
and [reuse information](https://www.ebl.lmu.de/about). Observe the
[CC BY-NC-SA 4.0 terms](https://creativecommons.org/licenses/by-nc-sa/4.0/)
for eBL readings. We screened literal words, marked gaps and counted
pairs locally for noncommercial research. Only aggregate results, code,
source metadata and synthetic examples are included. Keep all downloads,
translations, images and individual outcomes outside Git.

## BF-24 · New works and later tablets

[BF-24](studies/batch-transfer/result.md) uses the following Standard
Babylonian editions in the [electronic Babylonian Library](https://www.ebl.lmu.de/corpus/),
accessed 23 December 2026. The [input register](studies/batch-transfer/inputs.json)
records display URLs, SHA-256 digests and exclusions. Dates and credits
follow each display record. The absent-work control reuses the pinned
Gilgameš XI edition credited under BF-09.

| Edition | Date | Editors | Revisions |
| --- | --- | --- | --- |
| [The Elevation of Babylon](https://www.ebl.lmu.de/corpus/L/1/3/SB/-) | 2026-11-18 | Enrique Jiménez, Anmar A. Fadhil | — |
| [Adapa](https://www.ebl.lmu.de/corpus/L/1/7/SB/-) | 2022-06-02 | Tonio D. N. Mitto | Zsombor J. Földi, Adrian C. Heinrich, Enrique Jiménez |
| [Dialogue of Pessimism](https://www.ebl.lmu.de/corpus/L/2/4/SB/-) | 2022-09-13 | Anmar A. Fadhil | Tonio D. N. Mitto, Zsombor J. Földi, Aino Hätinen, Enrique Jiménez, Geraldina Rozzi |
| [Series of Ox and Horse](https://www.ebl.lmu.de/corpus/L/2/9/SB/-) | 2022-04-05 | Enrique Jiménez | Aino Hätinen, Adrian C. Heinrich, Geraldina Rozzi, Tonio D. N. Mitto |
| [Marduk’s Address to the Demons](https://www.ebl.lmu.de/corpus/L/3/3/SB/-) | 2020-01-01 | Jeremiah L. Peterson | Zsombor F. Földi, Adrian C. Heinrich, Enrique Jiménez, Tonio D. N. Mitto |
| [Hymn to the Queen of Nippur](https://www.ebl.lmu.de/corpus/L/3/6/SB/-) | 2021-05-07 | Zsombor J. Földi | Aino Hätinen, Adrian C. Heinrich, Enrique Jiménez, Tonio D. N. Mitto |
| [Hymn to Ištar (“Ištar 2”)](https://www.ebl.lmu.de/corpus/L/3/9/SB/-) | 2023-03-20 | Geraldina Rozzi | Enrique Jiménez |
| [Syncretistic Hymn to Marduk](https://www.ebl.lmu.de/corpus/L/3/11/SB/-) | 2023-04-18 | Anmar A. Fadhil, Enrique Jiménez | — |
| [Syncretistic Hymn to Gula](https://www.ebl.lmu.de/corpus/L/3/12/SB/-) | 2023-06-21 | Elizabeth Bennett | — |
| [Maqlû I](https://www.ebl.lmu.de/corpus/Mag/1/1/SB/I) | 2024-03-01 | Tzvi Abusch | Daniel Schwemer |
| [Poem of Creation II](https://www.ebl.lmu.de/corpus/L/1/2/SB/II) | 2021-07-13 | Adrian C. Heinrich | Tonio D. N. Mitto, Zsombor J. Földi, Enrique Jiménez |
| [Erra Epic II](https://www.ebl.lmu.de/corpus/L/1/5/SB/II) | 2026-12-22 | Enrique Jiménez, Anmar A. Fadhil | — |
| [Righteous Sufferer II](https://www.ebl.lmu.de/corpus/L/2/2/SB/II) | 2022-08-30 | Aino Hätinen | Zsombor J. Földi, Adrian C. Heinrich, Enrique Jiménez, Tonio D. N. Mitto |

See the [eBL corpus description](https://www.ebl.lmu.de/about/corpus)
and [reuse information](https://www.ebl.lmu.de/about). Observe the
[CC BY-NC-SA 4.0 terms](https://creativecommons.org/licenses/by-nc-sa/4.0/)
for eBL readings. We screened literal words, preserved gaps and compared
pairs on adjacent lines locally for noncommercial research. Keep
downloads, translations, individual alignments and outcomes outside Git.

## BF-36 · Search beyond the pilot

On 23 December 2026 we used Yunus Cobanoglu’s [Zenodo deposit,
Transliterated Fragments of the Electronic Babylonian Literature
Project](https://doi.org/10.5281/zenodo.10018951). The [data paper](https://doi.org/10.5334/johd.148)
is by Yunus Cobanoglu, Jussi Laasonen, Fabian Simonjetz, Ilya Khait,
Sophie Cohen, Zsombor Földi, Aino Hätinen, Adrian Heinrich, Tonio
Mitto, Geraldina Rozzi, Luis Sáenz and Enrique Jiménez.
We used fragments.json from the October 2023 deposit. The Zenodo
metadata lists CC BY 4.0. For the data we follow the more restrictive
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
in the [data paper](https://doi.org/10.5334/johd.148), pp. 4–5.
Local noncommercial analysis filtered rows and compared surviving
readings. Observe the same terms for any adaptations. We share
identifiers, counts, pointers, independent analysis and code only.

The [mask](studies/unplaced-fragments/excluded.txt) freezes exclusions
so replication needs no live catalogue query. Earlier sources were
the full BF-04 example, Gilgameš XI and XII, both identifiers in
each BF-06 control passage, the nine BF-15 displays and all 20 displays
inspected for BF-24. These include the 13 in that register plus L/1/1 I,
L/2/6, L/2/7, L/2/10, L/3/1, L/3/2 and Lex/1/1 I. Prior manuscript
metadata served only to exclude records.

We lowercased identifiers and removed characters outside ASCII letters
and digits. We compared museum numbers with and without suffixes,
accessions, record IDs, CDLI and British Museum numbers where present,
and exact ATF. We also matched numbered museum stems in prior notes.
The [report](studies/unplaced-fragments/result.md) gives precedence
and counts. This conservative approach can remove mere references
and miss undocumented joins. The archive has no populated join lists.
We checked the current eBL records and editions separately. See the
[dated catalogue and publication checks](studies/unplaced-fragments/sources.md)
for the evidence and limits of each reading.

## BF-37 · Beyond repeated formulas

The [study](studies/beyond-formulas/result.md) reuses the [BF-36
archive, exclusion list, credits and control passages](#bf-36--search-beyond-the-pilot)
under the same terms. We masked headings, counted triplets and compared
surviving contexts locally. After review we also compared two sign-code
endings in the frozen archive. Keep all data outside Git. Only code,
identifiers, locators, aggregate counts and original analysis are included.

We consulted the [electronic Babylonian Library](https://www.ebl.lmu.de/)
on 23 December 2026. For each record we inspected the fragment metadata
and corpus links, using the library identifier in the corresponding
[adjacent-line](studies/beyond-formulas/forward.md) or [single-run](studies/beyond-formulas/singles.md)
table. The catalogue provides bibliography and editorial notes. We
followed selected leads to external editions and references. Those
tables identify sources for individual comparisons, including earlier
links through related copies. Check current terms separately for live
entries, linked editions and translations.

For F53 and F66 see the [Chicago Assyrian Dictionary, volume 15, S](https://isac.uchicago.edu/publications/chicago-assyrian-dictionary-volume-15-s),
p. 18, and the catalogue entries for [K.6552](https://www.ebl.lmu.de/library/K.6552),
[K.3683](https://www.ebl.lmu.de/library/K.3683) and [AO.6453](https://www.ebl.lmu.de/library/AO.6453).
For F34 compare [Hätinen (2021)](https://www.zaphon.de/moon-god/en),
p. 96 n. 502, and [Fincke and Horowitz, AfO 56 (2025)](https://orientalistik.univie.ac.at/fileadmin/user_upload/i_orientalistik/Publikationen/AfO56_Inhaltsverzeichnis.pdf#page=2),
pp. 23–32. The latter citation was verified bibliographically.

## BF-38 · Publication status of F66

We checked the current [eBL entry for K.6552](https://www.ebl.lmu.de/library/K.6552),
the [K.3683 entry](https://www.ebl.lmu.de/library/K.3683), and the possible
join entries for [K.2692](https://www.ebl.lmu.de/library/K.2692) and
[K.7141](https://www.ebl.lmu.de/library/K.7141) on 24 December 2026.
The [Chicago Assyrian Dictionary, volume 15, S](https://isac-assets.s3.amazonaws.com/isac-publications/cad_s.pdf#page=42),
p. 18, cites K.3683+ reverse 12–13 through Lenormant no. 88.
The [Internet Archive catalogue record for Lenormant’s 1873 volume](https://archive.org/details/choixdetextescun00leno)
records the title *Choix de textes cunéiformes inédits ou incomplètement
publiés jusqu’à ce jour*. For the separate later title by A. Boissier,
see the [SAA VIII abbreviation list](https://oracc.museum.upenn.edu/saao/knpp/downloads/hunger_saa8_intro.pdf#page=20),
p. XXVI. We found no accessible source in this review that explicitly
aligns K.6552 lines 2′–4′ with K.3683 reverse 12–14. The result does not
establish priority or prove that no such publication exists. No upstream
transliteration or image was added to this repository.
