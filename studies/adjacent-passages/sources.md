# BF-04 · Evidence and provenance

Checked on 22 December 2026. The matching input was frozen before the new search. Edition and catalogue checks came **after** the shortlist. They may reject novelty. They cannot turn this scan into a blind benchmark.

## Input and conventions

- Yunus Cobanoglu, Jussi Laasonen, Fabian Simonjetz, Ilya Khait, Sophie Cohen, Zsombor Földi, Aino Hätinen, Adrian Heinrich, Tonio Mitto, Geraldina Rozzi, Luis Sáenz and Enrique Jiménez, [Transliterated Cuneiform Tablets of the Electronic Babylonian Library Platform](https://doi.org/10.5334/johd.148), 2024, p. 5. We read the [eBL repository example](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments/blob/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/ebl/fragments.json), Git blob `318d172babc654ac04866f2bdd4b75c6e618f466`. This identifies the file, without assuming it equals the archival release or a live catalogue.
- Treat the input under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Noncommercial research use. We excluded seven IDs, masked doubtful material and computed counts and locators. No extracts, modified corpus, images or upstream software are bundled. Observe the same terms when sharing adaptations of the data.
- [eBL ATF specification](https://github.com/ElectronicBabylonianLiterature/ebl-api/blob/1f9802421d2f51849e9a8960c802f4395bd5726d/docs/ebl-atf.md#L239-L299), including language changes and damage inside words. BF-04 implements a conservative subset. The input fields used after ranking were the ATF context, descriptions, notes, publication references and external numbers.
- [Simonjetz et al., 2024](https://aclanthology.org/2024.lrec-main.1197.pdf), especially the held-out manuscript experiment. Our unit is a pair of records. Comparison with a top-three chapter retrieval score would be misleading.

## The check that settles the two repeated windows

Walter Farber, [*Lamaštu*](https://www.eisenbrauns.org/books/titles/978-1-57506-258-7.html), Mesopotamian Civilizations 17, Eisenbrauns, 2014, ISBN 978-1-57506-258-7. References use printed pagination. We checked indexed text of the edition. The links identify its chapters. We did not collate the original clay or photographs.

1. [Manuscript Sources](https://www.jstor.org/stable/10.5325/j.ctv1bxgx6z.8), pp. 46 and 58–59. Witness b is CBS 13939, plates 44–49. Witness c is BM 76642 + 93053 (+) 82991, plates 50–51. The parenthesized association supplies no new evidence of a physical fit.
2. [Part I, score of Series II](https://www.jstor.org/stable/10.5325/j.ctv1bxgx6z.9), p. 99, lines 23–24, and p. 107, lines 84–85. The edition aligns b and c at **both** positions. Use the [result table](result.md#two-matches-in-one-published-edition) for the individual column and line numbers. Series numbers in the composite edition need not be the numbers of the physical tablets.
3. [Penn Museum, CBS13939](https://collections.penn.museum/collections/object/587436) also gives B13939, CDLI P268940 and PBS 01/2, 113. Its description carries an unchecked qualifier. Use the aliases for lookup, without inferring date or origin.
4. Marie Barkowsky, [Ritual Instructions in the Series Lamaštu](https://www.tara.tcd.ie/items/41e77f7c-3b11-4643-b031-208cf4037e0d), JNES 83.2 (2024), [p. 201 n. 13](https://www.tara.tcd.ie/tara8/server/api/core/bitstreams/9f5a53f2-c79b-4c1c-a9ca-c0d113fd3426/content#page=5), refers to CBS 13939 and BM 76642+. It cites Farber. Count this as a dependent cross-check.

**Unresolved catalogue discrepancy.** The example's note on BM.82991 points to BM.76442 and BM.93053. The published concordance above points to BM.76642. The [British Museum record](https://www.britishmuseum.org/collection/object/W_1883-0121-154) was unavailable in our check. Searches for the alternate number did not resolve the discrepancy. Verify against live join history, the museum register and plates before proposing a correction. We left both identifiers as found. A stale export or transcription error remains possible.

## Boundaries of review

For the other pairs, the [review table](result.md#bounded-review) relies on the pinned descriptions and notes. BM.46280 names the other two Love Lyrics witnesses and BM.34138 cites Lambert (1975), p. 126. The references in those notes were not all independently collated. Consult the underlying edition before extending that interpretation. A [history of Babylonian astronomy](https://www.cambridge.org/core/books/cambridge-history-of-science/science-and-ancient-mesopotamia/C48D6E70188ED938863F479B692D465B) explains the compilation of Goal-Year texts, without identifying a relationship between the two records in our table.

Catalogue sites, subject indexes and copies of an edition can repeat the same observation. We found far fewer than twenty independent sources addressing this exact pair. The decisive evidence is the published line alignment. Neither unsuccessful keyword searches nor lack of a visible live catalogue entry establishes novelty.
