# BF-02 · Source and reuse record

Accessed 21 December 2026. [Analysis](result.md) · [Prior plan](plan.md)

## Input

Electronic Babylonian Library (eBL), [transliterated-fragments example](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments/blob/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/ebl/fragments.json), revision `e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2`, Git blob `318d172babc654ac04866f2bdd4b75c6e618f466`. The exact 4,066,322 bytes form a top-level JSON list. Use the file rather than the illustrative object in the [README](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments/blob/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/README.md). No equivalence to a particular Zenodo release or to today's live catalogue has been established.

Yunus Cobanoglu, Jussi Laasonen, Fabian Simonjetz, Ilya Khait, Sophie Cohen, Zsombor Földi, Aino Hätinen, Adrian Heinrich, Tonio Mitto, Geraldina Rozzi, Luis Sáenz and Enrique Jiménez (2024), [Transliterated Cuneiform Tablets of the Electronic Babylonian Library Platform](https://doi.org/10.5334/johd.148), [data and software terms, p. 5](https://oa-fund.ub.uni-muenchen.de/id/eprint/1179/2/65ce03d0e876f.pdf#page=5).

The paper gives [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) for the data, MIT for the upstream software and separate terms for images. Apply the data restrictions to this example. This noncommercial audit uses counts, record locators and newly annotated exclusion positions. To the extent those annotations adapt the data, they are shared under CC BY-NC-SA 4.0. The original file, edited lines, translations and images are excluded from this repository. No endorsement is implied.

## Reading the notation

- eBL [ATF grammar, presence](https://github.com/ElectronicBabylonianLiterature/ebl-api/blob/1f9802421d2f51849e9a8960c802f4395bd5726d/docs/ebl-atf.md#L276-L299) and [flags](https://github.com/ElectronicBabylonianLiterature/ebl-api/blob/1f9802421d2f51849e9a8960c802f4395bd5726d/docs/ebl-atf.md#L569-L581). Breaks may fall inside a grapheme. A damaged reading and an entirely restored sign carry different information. Excluding both is a conservative decision.
- [Sign-export tests](https://github.com/ElectronicBabylonianLiterature/ebl-api/blob/1f9802421d2f51849e9a8960c802f4395bd5726d/ebl/tests/transliteration/test_signs_visitor.py#L32-L61) include a bracketed restoration that still emits codes. [Line export](https://github.com/ElectronicBabylonianLiterature/ebl-api/blob/1f9802421d2f51849e9a8960c802f4395bd5726d/ebl/fragmentarium/application/transliteration_update_factory.py#L13-L25) joins text lines with newlines. These sources explain the risk. The exact build that produced the sample is unknown.
- Simonjetz et al. (2024), [Reconstruction of Cuneiform Literary Texts as Text Matching, p. 4](https://aclanthology.org/2024.lrec-main.1197.pdf#page=4), on conversion of readings and compounds to identifiers. Different transliterations can legitimately produce the same code.

## External catalogue check

Krisztián Simkó (2024), [Catalogue of Campbell Thompson’s Assyrian Medical Texts (1923–2024)](https://cdli.mpiwg-berlin.mpg.de/articles/cdlp/26.0.pdf), CDLP 26.0, entry **AMT 51/7**, associates K 10395 with BAM 572 and lists **K 16761** under joins. [CDLI publication index](https://cdli.earth/publications/1788026), entry P398664, also cross-references BAM 6, 572 and K 16761. The two catalogue references may share scholarship. This is a warning for grouping, not independent verification of a join. We have not examined the physical pieces.

The two compared eBL records carry CDLI identifiers P422835 and P398664 and British Museum object IDs W_1929-1012-728 and W_K-10395 respectively. The pair was selected from an editorial note, which must be kept out of retrieval features. External object images and the side of the first fragment remain unchecked.
