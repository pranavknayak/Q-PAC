# Q-PAC supplementary evaluation

Additional bug–fix pairs for **Numerical Instability** and **Incorrect Circuit Access**, the first two patterns raised in the review. The Q-PAC detector is unchanged.

| Dataset | Pairs | Purpose |
|---|---:|---|
| `targeted/` | 190 | Synthetic examples: 95 per pattern, in five families each |
| `open/` | 40 | Synthetic tasks covering circuits, decoding, statistics and API use |
| `upstream/` | 14 | Bug–fix candidates from Bugs4Q, with original sources |

**The synthetic tests show which forms the detectors catch. The upstream candidates are not yet verified additional real-world positives for these two patterns.**

## Run

From the repository root, in a Python 3.12 virtual environment:

```sh
python -m pip install -r new/QPAC_extra/requirements.txt
python -B new/QPAC_extra/verify.py
python -B new/QPAC_extra/run.py > results.csv
```

`verify.py` checks pair uniqueness, targeted sample counts, means and circuit ordering, and runs the open tasks. `run.py` uses the existing Q-PAC pipeline, writes per-case results and exits nonzero on exceptions.

`reference.csv` holds saved predictions. Matches require the complete label set to agree; `UnknownPattern` is unscored. Report each dataset separately.

Keep `-B`: bytecode directories interfere with the stock runner. Q-PAC executes input code; use the `.py` excerpts rather than the archived `.txt` sources.

## Targeted results

NI = Numerical Instability (`IncorrectNumberOfSamples`).
ICA = Incorrect Circuit Access (`IncorrectDecisionToMeasure`).
Counts below are detections out of 19 cases per family, from the saved results.

| IDs | NI: form tested | Hits | ICA: form tested | Hits |
|---|---|---:|---|---:|
| 001–019 | Inline `numpy.mean` | 19 | Forward index | 19 |
| 020–038 | Inline `statistics.mean` | 19 | Negative index, no measurement | 0 |
| 039–057 | Tuple with `statistics.mean` | 0 | Constant changed to loop index | 19 |
| 058–076 | Named list with `numpy.mean` | 19 | Reverse traversal | 19 |
| 077–095 | Named list with `fmean` | 0 | Cyclic shift | 19 |

These variations were developed with access to the detector: report coverage by family. The ICA detector requires `measure` in the buggy source; adding measurements to ICA020–038 gives 19 detections. The NI tuple family avoids an unrelated array-shape error.

For NI, averaging *n* independent batches of *s* Bernoulli shots has variance *p*(1−*p*)/(*sn*). The fix uses all *m* batches, reducing variance; a particular realized error need not decrease.

## Open tasks and labels

The tasks were written before labeling, without label quotas or selection based on detector results. The author knew the taxonomy; this is not a blind or representative real-world test.

`intent.txt` states each task. Labels follow the manuscript rules. S07 and S18 have two labels; `UnknownPattern` means no supported repair was assigned.

## Upstream sources

Source: [Bugs4Q at bb853b8](https://github.com/Z-928/Bugs4Q/tree/bb853b888c752f90f2a6515c6776e020e2e59d01), [Apache 2.0](Bugs4Q-LICENSE.txt). Each case preserves the original `.txt` files and source URLs. The `.py` files are modified excerpts; successful detection does not establish that they execute correctly.

All 14 candidates meeting these rules were kept: Qiskit in the buggy source, at most 32 lines per side, distinct parseable syntax trees, and no identical buggy syntax tree in this checkout or earlier candidates. Repeated issues and renamed copies may remain.

Labels need independent review. Cases 11950 and 9514 do not establish either targeted pattern; fixes 7317 and 11355 are questionable. Before adding cases to Table 3, check issue overlap, reproduce the original behavior and review labels.
