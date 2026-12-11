# Method: preregistration in AI-assisted exploratory mathematics — a case study

*Draft, 2026-12-11. The skeleton of a write-up of this repository's methodological (not mathematical) contribution.*

> [Türkçe](../tr/25-yontem-vaka-calismasi.md)

## Why

In experimental mathematics (numerical exploration, pattern hunting, OEIS-style observations) whether a result looks "interesting" depends on how many things were tried to find it. The preregistration practice of the experimental sciences was developed against exactly this problem: the prediction, the threshold and the refutation condition are written before the result is seen. In AI-assisted research the problem grows: trying something costs almost nothing, and the narrative comes out fluent. This repository is a record of applying the same discipline to exploratory work in number theory.

## Practices applied

| Practice | Where | How to verify |
|---|---|---|
| Prediction, threshold and refutation condition locked before the result | `audit/ksNN-protocol-*.md` | The protocol's hash in the result JSON |
| Instrument gates: if a gate fails, the targets do not run | the top of every protocol | `instrument_gate` in the result JSON |
| Broken controls: a control that must break | KS-12, 13, 14a/b, 16 | In the report tables |
| Evidence tiers [K]/[H]/[S] | every article | `audit/en/mizan-audit.md` |
| Refutations kept | README "Refuted hypotheses"; articles 21, 22 | git history |
| Protocols and scripts bound by hash | all KS results | `python -I code/hash_dogrula.py` |
| Idea generation separated from audit | Kıyas seeds (`docs/kiyas-seeds-*.yaml`), Mizan audit | seed records stay [S] |
| Published claims read at source level | article 11 (the Lean archive with Röntgen) | line citations |

## Incidents on the record

The value of the method shows when things go wrong. The record has six incidents:

1. **A preregistered claim was refuted (KS-13).** The threshold was 90 %; the result was 86.4 %. The threshold was not changed afterwards. Why it failed (the 1/10 proxy being too strict for small numbers) was written only descriptively. The preregistration had already noted this weakness as its "breaking point".
2. **A control design was wrong and reported as such (KS-14a).** Shuffling within blocks keeps the cumulative sum at block boundaries, so it could not remove the signal. The main result stayed a strong sign but was not counted as supported under the protocol ([H]). The next experiment (KS-16) built its control with this lesson in mind. In KS-14c the control was rebuilt under a new preregistration that separated the seen from the unseen parts; the result moved to [K].
3. **A protocol was changed before running, and this was noted (KS-14a).** The first draft's control would have failed for the wrong reason. The change was made before the first run and written into the protocol with a date.
4. **A gate failed on the first run (KS-10).** A value in the protocol was wrong; the instrument was right. It was corrected by a dated amendment before any target ran; the failed run was kept in a separate file.
5. **A record-integrity problem was found and fixed.** Hashes had been taken from two line-ending forms; the KS-05–08 records could not be verified until then. It was fixed without changing content or records (`.gitattributes`, a verification script).
6. **The literature search corrected two overstatements.** "The κ measurement may be new" (Pasten 2022 built the same programme) and "Pasten derivatives have never been computed" (Laniewski–Müller 2026 computed them for five triples). The second was checked by independently reproducing all five of the note's results.

## Outcome table (KS-05–16)

| Outcome | Experiments |
|---|---|
| Preregistered targets held | KS-05, 06, 07, 08, 09, 11, 12, 14b, 15 |
| Expected negative result held | KS-16 (same as Seed 4) |
| Gate failed on first run, held after correction | KS-10 |
| Preregistered claim refuted | KS-13 |
| Main target held, control did not work; control rebuilt under a new preregistration and held | KS-14a → KS-14c |

Of the four seeds of the July round, three gave negative results (articles 01, 04–07).

## Lessons specific to working with AI

- **Fluency ≠ evidence.** The model quickly produces a well-built narrative. Sentences like "this may be new" should count as [S] until a literature search is done. On this record they turned out wrong twice.
- **Control design may be the model's weakest point.** The KS-14a error was subtle but elementary. What a control actually destroys should be questioned separately before running.
- **Cheap experiments make preregistration more necessary.** Writing and running an experiment takes minutes. The temptation to tune a threshold after the result grows in proportion.
- **The human researcher's role is direction.** Every question in this work (radicals, the absolute shtuka, the table derivative, the r → 1 limit) came from the human researcher. The model did the derivations, the code and the audit.

## Limits

- One study, one researcher, one model family.
- Preregistrations were written in the same session, minutes before the result. Timestamps and hashes show the binding, but no external preregistration server was used.
- The judge class is mostly `runtime` (deterministic computation). There is no independent human referee.

## Next steps toward a paper

- Related literature: experimental mathematics (Borwein–Bailey), preregistration in science (Nosek et al.), AI for mathematics (Lean, automated proof; the Alpöge announcements). Not searched for this draft.
- Turn the incident table into a timeline (from the git history).
- Suitable venues: experimental-mathematics journals or arXiv math.HO.
