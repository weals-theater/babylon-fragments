# BF-38 · Is the K.6552 parallel already published?

**24 December 2026 · Exploratory bibliographic review · [Plan](plan.md) · [BF-37](../beyond-formulas/result.md)**

## Question and scope

BF-37 found a close omen-text parallel between K.6552 lines 2′–4′ and
K.3683+ reverse 12–14. This follow-up asks whether an accessible edition,
article or catalogue explicitly aligns those passages. The candidate was
already known, so this is an exploratory publication check, not a blind
test or a claim of priority.

The current run used an earlier model version than some previous project
work. Model-generated readings were treated as leads. I checked the line
locations against the saved eBL records and compared the publication trail
against the Chicago Assyrian Dictionary (CAD) and the eBL catalogue.

## Findings

- The eBL entry for K.3683 cites Lenormant, *Choix de textes cunéiformes
  inédits ou incomplètement publiés*, pp. 231 ff., no. 88, under the old
  number K.3686. CAD S, p. 18, cites Lenormant no. 88 for K.3683+ reverse
  12 and then cites reverse 13. This documents the K.3683 side of the
  candidate. It does not cite K.6552 or establish the proposed three-line
  alignment.
- The eBL entry for K.6552 records a 13-line fragment, a tentative
  *Šumma Ḫašû* classification, and possible joins to K.2692+ and K.7141.
  Its Borger catalogue note points to “WGL Omens 67.” The public entry
  does not name K.3683 or align K.6552 lines 2′–4′ with it. The possible
  K.2692+/K.7141 joins do not establish a K.6552–K.3683 join.
- The shorthand “Lenormant Choix” here means Lenormant’s 1873–75
  *Choix de textes cunéiformes…*. A separate bibliography uses “Choix”
  for A. Boissier’s later *Choix des textes relatifs à la divination
  assyro-babylonienne*. These are different books; their citations must
  not be merged.

In the sources checked, I found no explicit published comparison of
K.6552 lines 2′–4′ with K.3683+ reverse 12–14. The exact parallel remains
unresolved. This bounded check cannot establish that no such comparison
exists, and it does not show that the pairing is new.

## Reading and limitations

On K.3683, the first two outcomes concern one party entering enemy land
and the opposing party entering the speaker’s land. A following omen says
that the addressee and enemy seek peace. K.6552 preserves similar wording
at lines 2′–4′, but its opening conditions are lost, line 2′ includes a
restored destination sign, line 3′ has a pronoun variant, and line 4′ has
a singular verb with its subject missing. These are divinatory outcomes
attached to signs on a sacrificial lung. They do not describe a verified
historical campaign.

The eBL catalogue and CAD agree on the Lenormant no. 88 publication trail
for K.3683. CAD directly cites reverse 12–13; the full three-line scope
comes from the eBL transcript and the BF-37 review. This is bibliographic
cross-checking, not an independent collation of either tablet. I did not
inspect the physical tablets or the underlying “WGL Omens 67” note, and
I did not locate an accessible specialist edition of K.6552 lines 2′–4′.

## Verification

- Compared K.6552 and K.3683 line locations in the saved eBL records used
  by BF-37 with the current eBL catalogue metadata.
- Checked CAD S, p. 18, for its cited witness and line scope.
- Checked the Lenormant title and date against its digitized catalogue
  record, and checked the separate Boissier abbreviation in the SAA VIII
  bibliography.
- Ran `python3 match.py` and
  `python3 -m unittest discover -s tests -v` (311 tests passed); these
  check the repository’s matcher and tests, not the philological
  attribution.
- Ran `git diff --check`.

A published edition explicitly pairing both witnesses at these lines, or
a specialist collation of the surviving signs, could resolve the lead.
