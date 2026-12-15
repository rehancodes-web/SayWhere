# Can a short approach identify the witness’s level?

[Reproduction script](Tests/Level_Replay.py) · [All traces and estimates](Tests/Level_Results.csv) · [Crossing records](Crossings.csv)

The initial question is about the phone. A second person on a different road cannot be located from the phone’s height alone. The [question-order study](Test_Methods.md) instead models the road the witness wants to describe.

## Method

1. Take each of 45 crossing pairs in the Silk Board extract. Treat each side in turn as a witness approach. Follow node order, reversing negative one-way tags. Do not extend a short approach across way boundaries or simulate both directions on a two-way way.
2. Sample one point at 30, 20, 10 and 0 metres before the crossing. For each nonzero shift, displace all four together in eight equally spaced directions. This gives 720 trials per setting, including 232 with too little preceding geometry. At zero shift there are only 90 trials.
3. Use a local planar approximation. Compare mean point-to-line distances for all road ways within 75 m of the known crossing. Group by mapped layer, assume zero where missing, and use each group’s minimum cost. The search has access to the true neighbourhood, which favours this experiment.
4. Return unknown for fewer than three samples, less than 15 m end-to-end displacement, fewer than two layers, best cost above 12 m or separation below the chosen margin. Separate short approaches from other abstentions in the raw file. Tests include missing, stationary and two-point histories.
5. Count a hit only when the selected layer equals the source way’s layer. This differs from matching a specific road. Layer is a map ordering tag, not altitude. The same geometry generates and scores the traces. There is no independent ground truth.

| Shift | Margin | Correct | Wrong | Unknown including short |
|---:|---:|---:|---:|---:|
| 0 m | 4 m | 59 | 0 | 31 |
| 4 m | 4 m | 393 | 0 | 327 |
| 8 m | 4 m | 297 | 27 | 396 |
| 8 m | 10 m | 73 | 0 | 647 |
| 8 m | 16 m | 22 | 0 | 698 |
| 18 m | 4 m | 166 | 117 | 437 |
| 18 m | 10 m | 61 | 25 | 634 |
| 18 m | 16 m | 32 | 1 | 687 |

The stricter 10 m margin still makes 25 errors at the larger shift. Do not pick a production margin from these results. We have not tested sensor noise over time, wrong map tags, curved approaches beyond individual ways, out-of-area roads, pressure, handset sampling or how users react to a wrong suggestion.

## Reproduce and decide

From a separate copy of Research/Tests, run `python Level_Replay.py` with Python 3.14, NumPy 2.5 and Shapely 2.2. Compare the generated CSV before replacing any data. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0.

Use a manual default. Any future device experiment should obtain independent road labels, reserve unseen junctions, include cold starts and publish both errors and abstentions. No safety or dispatch decision may depend on this estimate.
