# pattern-index

All five observed pattern applications held at review. The two most recent came
from AI Field Brief. On December 8, 95 days after the gates landed, an invalid
extraction mode in a copy of a W49 evidence cell failed schema validation.
Removing a falsification test from a copy of the issue made the other gate name
the affected signal. [Matrix review](patterns/eval-as-gate/applications/ai-field-brief-DEC-MTRX-009.md) · [Brief-fields review](patterns/eval-as-gate/applications/ai-field-brief-DEC-PUB-013.md)

The index covers 15 applications across nine repos. Ten are illustrative seed
rows used to test the workflow. They account for six of the eleven `worked`
outcomes in the table below.

## What it does

A pattern that works in one repo keeps showing up in another. `eval-as-gate` was a
RAG habit before it became a procurement one; typed-artifact discipline went the other
way. None of that gets written down at the time, so the same lesson gets re-learned
per repo and the control plane upstream has no record of what actually transferred.

pattern-index reads the DEC records already sitting in each repo's `decisions/`
directory, finds the ones that borrow a principle from another domain or cite a prior
decision from another repo, and files each as a pattern application. Then it adds the
field nobody writes upfront: the outcome, ninety days later. A pattern with two
applications and no closed reviews is a hunch. A pattern that transferred twice and
held both times is a rule. The mining is static analysis of DEC record fields — no model
in the loop for that step.

Today that mining finds nothing in the sibling ledgers. The miner parses their records,
but it marks a record cross-domain only from a `domain:` or `references:` field, and no
current sibling record carries either one. `mine` on any of them prints
`No cross-domain DEC candidates found.` The `mine` example below shows the command and
the record formats it reads; it does not produce candidates from today's ledgers.

The artifact is `patterns/<pattern_id>/applications/<case>.md` plus one quarterly
`pattern_index_retro.md`. The cadence is quarterly because ninety days is the point.

## Try it

One command, no setup. It reads the committed corpus and ranks it:

```bash
python -m pattern_index show
```

```
cross-domain pattern index
15 applications  -  5 patterns  -  9 source repos  -  15 closed reviews

pattern                      apps repos worked  outcomes
--------------------------------------------------------
eval-as-gate                    5     4      5  worked 5
typed-artifact-discipline       4     4      3  worked 3, did-not-work 1
voice-lint-as-spec-check        2     2      2  worked 2
citation-faithful-extraction    2     2      1  worked 1, did-not-work 1
dec-then-implement              2     2      0  abandoned 2

finding: of 15 closed reviews, 11/15 transferred and held: citation-faithful-extraction (seed only), eval-as-gate, typed-artifact-discipline, voice-lint-as-spec-check (seed only). 'eval-as-gate' shows the widest reach (4 repos, 5 applications).
seed: 10 of 15 applications are illustrative seed rows (provenance: seed-illustrative), not observed applications; they account for 10 closed reviews and 6 worked outcomes in these counts.
```

The list is ranked by how many applications each pattern carries, then by how many
worked. The `repos` column shows reach. The ten applications marked
`provenance: seed-illustrative` were written
into the v0.1 seed to exercise the workflow: nine of the ten cite DEC ids that do not
exist in their source repos, nine have `applied_at` dates before the source repo's
first commit, and four have outcome dates before the file was committed. Treat them
as worked examples of the format. The five unmarked applications are observed ones,
and their outcomes are corpus observations backed by the evidence lines in each file;
they are not independent proof of every downstream domain claim.

Run `python -m pattern_index show --as-of 2026-12-07` to see the day before
the two Field Brief reviews. That view has 13 closed reviews and nine `worked`
outcomes. Both Field Brief gates still appear as `still-open`. The date filter
excludes later applications and keeps a closed outcome open until it has an
observation date on or before the cutoff.

This prevents later outcome observations from entering an earlier summary. It
filters the current files; it cannot recover deleted applications or prior edits.
Use a retained Git revision for an actual historical corpus snapshot.

## live demo

A streamlit card browser over the same committed corpus: a ranked pattern table plus a
per-application card (source repo, decision, target domain, 90-day outcome, narrative).

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Deploy on Streamlit Community Cloud from repo `AthenaTheOwl/pattern-index`,
branch `main`, main file `streamlit_app.py`.

<!-- live-url: -->

## How it connects

The corpus is mined out of the sibling ledgers and fed back to the control plane:

- [procurement-negotiation-lab](https://github.com/AthenaTheOwl/procurement-negotiation-lab)
  — the richest DEC ledger, and the first one worth mining.
- [supplier-risk-rag-agent](https://github.com/AthenaTheOwl/supplier-risk-rag-agent)
  — where the eval-discipline patterns started before they crossed over.
- [ai-field-brief](https://github.com/AthenaTheOwl/ai-field-brief)
  — origin of the voice-and-traceability patterns.
- Any CDCP / control-plane app consumes the mined corpus as principle-to-application
  data to learn from.

## Run it in full

All five verbs run against the committed `patterns/` corpus.

```bash
# ranked, readable summary of the committed corpus (read-only, no args)
python -m pattern_index show

# validate the corpus schema + 90-day outcome rules, and flag dates that precede
# the record's first commit or the source repo's first commit (checked from git
# history when it is available; seed rows get a warning)
python -m pattern_index validate

# mine a sibling repo's decisions/ for cross-domain candidates
# (today's sibling ledgers give none: no record carries domain: or references:)
python -m pattern_index mine \
  --repo ../procurement-negotiation-lab \
  --out patterns/

# write a quarterly retro
python -m pattern_index retro \
  --quarter 2026-Q3 \
  --out patterns/2026-Q3-retro.md

# list still-open applications due for 90-day outcome review
python -m pattern_index worklist --as-of 2026-07-05 --horizon-days 30
```

A pattern application is, concretely, a DEC record in some repo's `decisions/`
directory that either names a principle from a different domain than its host repo, or
cites a prior DEC record from another repo as its origin. The miner detects both shapes
from the record's `domain:` and `references:` fields, read from front matter or from
`**Field:**` lines under its title. Other fields (`id`, `date`, `status`) are also read
from plain `Field:` lines and `## Status` / `## Date` sections.

## Layout

```
pattern-index/
  README.md
  LICENSE
  AGENTS.md
  .gitignore
  specs/
    0001-foundation/
      requirements.md
      design.md
      tasks.md
      acceptance.md
  docs/
    first-pr.md
  patterns/              # mined entries land here
  src/pattern_index/     # mine / retro / validate / show / worklist
  streamlit_app.py       # interactive card browser
```

## License

MIT. See [LICENSE](LICENSE).
