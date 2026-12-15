# SayWhere • What the numbers mean

The presentation compares two ways of ordering questions. Neither has been tested on emergency calls. The model uses map labels as the answers, so it tests distinguishability under ideal replies. It does not test a witness's ability to identify a road, a phone's real bearing accuracy or ambulance response.

## Deck slides 9, 11 and 13 • Up to two questions

[Source data](Tests/Red_Team_Results.csv) · [Follow-up counts](Tests/Second_Questions.csv) · [Reproduction script](Tests/Red_Team.py) · [Geography and sources](Geography.md)

Take 45 crossing records, use either road as the target, then move the estimated centre in eight directions. That gives 720 cases for each setting. The same cases appear in every comparison. Distances are assumptions, not handset readings. A single remaining map way is correct only if its ID equals the target. No match and multiple remaining ways both count as unresolved. A way ID does not establish a navigable route.

The level-first rule checks bridge status, then name when useful. The adaptive rule switches to names first only when no candidate is worse off and some would retain fewer alternatives. It offers the other question if useful. Each question requires two to four distinct known options. A missing label can keep a choice open. A witness who cannot tell should say so even if one option remains.

| Shift / radius | Level-first correct / wrong / open | Adaptive correct / wrong / open | Level-first cases with two questions | Adaptive cases with two questions |
|---|---|---|---:|---:|
| 8 / 10 m | 433 / 0 / 287 | 433 / 0 / 287 | 124 | 45 |
| 18 / 10 m | 157 / 215 / 348 | 157 / 215 / 348 | 28 | 22 |
| 18 / 20 m | 301 / 0 / 419 | 301 / 0 / 419 | 272 | 200 |
| 18 / 30 m | 203 / 0 / 517 | 203 / 0 / 517 | 399 | 376 |

At the 8 m shift, 124 minus 45 gives 79 fewer cases requiring a second question. No timing was measured. At 18 m with a 10 m search, 454 cases exclude the target entirely. A wrong singleton is possible in both strategies. At 20 m or 30 m the target is inside by construction. The assumptions favour good labels. Rerunning on the same city is not independent validation.

To replicate, use a separate copy with Python 3.14 and Shapely 2.2. Run python Red_Team.py from Research/Tests. Rows both and follow are the level-first and adaptive two-step strategies. The script now writes follow-up and total prompt counts to Second_Questions.csv. A prompt counts if it offers a valid split, even when the answer is unknown. No available split means no prompt. For example, a name can be the only question offered. Do not assume that every case has a first question.

## If the witness can answer only once

At the 8 m shift and 10 m search radius, the [first-answer rows](Tests/Red_Team_Results.csv) labelled adaptive and level isolated 414 and 338 correct way IDs respectively. This is 76 additional exact matches in the simulation. The final counts after up to two prompts are the same for both orders. An ideal map label may be hard for a person to know. Never present this as a gain in dispatch accuracy.

## Can a false match be flagged without asking again?

[Run the experiment](Tests/Radius_Check.py) · [Full results](Tests/Radius_Check.csv)

A pin just outside a search area can leave exactly one wrong road inside it. When the 10 m rule leaves one way, apply only the replies already obtained to the ways within 20 m. If another way remains plausible, withhold the suggestion. A missing map attribute keeps the alternative in play. The second check cannot add a suggestion or ask for a new answer.

| Shift and assumed replies | Original exact / wrong / open | After check, exact / wrong / open | Prompts in either case |
|---|---|---|---:|
| 8 m, ideal | 433 / 0 / 287 | 192 / 0 / 528 | 765 |
| 18 m, ideal | 157 / 215 / 348 | 60 / 0 / 660 | 406 |
| 25 m, ideal | 97 / 281 / 342 | 46 / 48 / 626 | 321 |
| 18 m, all names unknown | 128 / 208 / 384 | 46 / 0 / 674 | 423 |
| 18 m, level always reversed when asked | 69 / 291 / 360 | 12 / 55 / 653 | 406 |

Each row reuses 45 mapped crossings, two target ways and eight offset directions. The script checks that the 8 m and 18 m baselines agree with the earlier experiment. In the reversed-level stress condition the simulation flips a known bridge or ground reply whenever asked. A missing level remains unknown. These scenarios do not estimate the frequency of witness errors.

The 20 m window includes the intended crossing by construction at 8 m and 18 m. With ideal answers the target survives that check, which explains the zero wrong results. At 18 m this costs 97 correct suggestions. Outside the larger window, even ideal replies left 48 errors. When a witness reverses the level, wrong matches can persist even inside the window.

**Design decision.** Treat this as a warning experiment. A wider search with fresh questions is a different strategy. At 18 m, starting at 20 m isolated 301 correct ways with 920 prompts, compared with 60 retained ways and 406 prompts for the second check. If the witness can give another detail, invite clarification. Otherwise let the witness describe the road manually or say unknown. Neither radius is a production setting. Always require confirmation.

To reproduce, run `python Tests/Radius_Check.py` from Research with Python 3.14 and Shapely 2.2. It writes only its own summary. It uses the bundled OpenStreetMap data described in [Geography](Geography.md). This is a deterministic desk exercise. No handset measurements or human trials were used.

## Which detail could distinguish two roads?

[Pair audit](Tests/Drill_Audit.csv) · [Reproduce with Python 3.10 or later](Tests/Drill_Audit.py)

For slide 13, take just the two roads at each of 45 mapped crossings. Require two present, distinct normalised names for a name contrast. Compare positive layer with ground for a coarse level contrast. In 24 pairs one or both names are absent, 18 offer both contrasts, and three have two elevated roads with different names. One example is Silk Board Flyover and Silk Board Interchange at 4P3-JM5-T9J4. In 42 pairs a missing layer was assumed to mean ground. Remove that assumption and only the 21 name contrasts remain. This describes potential training questions, not field identification or 45 separate junctions. It differs from the larger-radius prompt experiment, which includes other roads nearby.

## How much does road-name knowledge matter?

In the 8 m shift and 10 m search, ideal answers save 79 prompts out of 844 (9.36% overall). The often larger-looking 79/124 figure concerns second questions alone. It cannot be applied to time or accuracy. Both rules finish with the same 433 correct targets.

In a second replay the witness always answers “unknown” to a name and still supplies the mapped level when asked. Adaptive order then uses 891 prompts versus 844 for fixed order. Both end with 338 exact, zero wrong and 382 unresolved. The [full results](Tests/Unknown_Names.csv) show higher prompt counts for adaptive order in all four such conditions.

If whole cases independently switch between those two behaviours with probability p of withholding the name, expected savings per 720 cases are 79 − 126p. They disappear near 63% in that simple mixture. Real name knowledge may depend on the exact road, so this is a sensitivity calculation. No proportion of real callers is inferred. The proposed opt-out for unfamiliar roads needs a separate test that counts its own interaction cost.

See [witness level replay](Level_Study.md) for the separate question of where the phone is. Scripts regenerate tables, so preserve original files before rerunning.

## Three additional Bengaluru areas

[Selection and attribution](Geography.md#additional-study-areas-for-slides-17-and-19) · [Study code](Tests/Transfer.py) · [Full table](Tests/Transfer.csv) · [Frozen map](Tests/Transfer_Roads.geojson)

The original question rule was developed around Silk Board. We reused its ordering and missing-label logic without retuning, via Radius_Check.py. This separate study uses the original 10 m search only. It does not apply the 20 m suppression experiment. Run `python Tests/Transfer.py` from Research with Python 3.14 and Shapely 2.2. The script needs no network.

The 52 new crossing pairs yield 832 trials per setting (52 × 2 targets × 8 directions). Each row below reuses the same targets. Counts are correlated. Both methods reached identical final counts in each row. Only the order and number of valid prompts can differ.

| 8 m shift, ideal answers | Trials | First exact, fixed / adaptive | Final exact / wrong / unresolved | Prompts, fixed / adaptive |
|---|---:|---:|---:|---:|
| S54 | 240 | 124 / 124 | 149 / 0 / 91 | 268 / 268 |
| S28 | 160 | 92 / 92 | 92 / 0 / 68 | 172 / 172 |
| S65, Hebbal | 432 | 171 / 184 | 200 / 0 / 232 | 500 / 480 |
| All three | 832 | 387 / 400 | 441 / 0 / 391 | 940 / 920 |

The 20-prompt reduction across these three areas came entirely from Hebbal. When every name was unknown, Hebbal changed from 500 to 510 prompts and the other two areas still tied. The 18 m stress test with ideal replies gave both methods 136 exact, 295 wrong and 401 unresolved. At 8 m the crossing is within the 10 m circle by construction. No method may rely on the apparent zero error count.

A prompt count cannot establish a time saving, learning benefit or service outcome. Keep name skipping and manual confirmation. Compare a Hebbal-inspired exercise with one from an area where prompts tied before assuming that the benefits of a location-specific exercise generalise. The three fictional pilot cards remain a separate controlled comparison.

## Development history • One question only

The remaining sections show the earlier, single-question experiments and the sign test. The 414 and 338 results below precede the follow-up in the presentation. They answer a different question from the 433 final matches.

## 1. Which question should come first?

**Baseline.** Take the two road-way IDs at each of 45 candidate intersections as two possible targets. Centre a search on the exact horizontal crossing. A target is one map way, not a verified drivable approach. Each scenario assumes the witness knows the target's mapped attributes. Repeated scenarios are correlated. There is no real call, person or model trained on outcomes.

**Ablation.** The fixed rule asks bridge versus ground. The name rule asks the mapped road name. Unknown names stay possible. A missing bridge and tunnel tag is treated as ground, which may be wrong. Only questions with 2–4 distinct known answers are available. If the target has no answer, keep all options. For both rules an “unknown” reply keeps every possibility.

**First attempt.** Choose the question with the smallest worst remaining group, defaulting to level on ties. At 30 m that left 8 single matches versus 10 for a fixed level question. A better worst case can make individual choices worse.

**Revision.** Start with level. Try the road-name question against every possible target in the candidate set. Switch only if it leaves no more options for every target and strictly fewer for at least one. This guards against losing specificity under ideal knowledge. It cannot establish that a name is easier to answer. When the name is unavailable or unfamiliar, fall back to level or unknown. If a single option remains, check it with the witness. Never auto-send.

| Radius | Level only | Name only | First attempt | Revised |
|---|---:|---:|---:|---:|
| 5 m | 71 | 37 | 79 | 79 |
| 10 m | 52 | 30 | 62 | 63 |
| 20 m | 16 | 12 | 20 | 23 |
| 30 m | 10 | 4 | 8 | 13 |

Each cell counts single correct targets out of 90. The revised rule is designed to do at least as well here. This comparison motivated the rule and is not an independent validation set. “Bridge” is a map attribute, not a witness’s guaranteed interpretation. The comparison does not test service road, travel direction, ramp classification, response time or human effort.

## 2. What happens when the point is wrong?

Apply offsets in eight equal directions to each crossing. Each row reuses 720 cases. Report one exact way ID as correct or wrong. No result or multiple options are unresolved. The assumed centre represents the estimated incident, not the witness. The offsets and radii are stress conditions. They are not sensor specifications.

| Shift / search | True way absent | Level only correct / wrong / unresolved | Revised correct / wrong / unresolved |
|---|---:|---:|---:|
| 8 / 10 m | 0 | 338 / 0 / 382 | 414 / 0 / 306 |
| 18 / 10 m | 454 | 128 / 208 / 384 | 149 / 210 / 361 |
| 18 / 20 m | 0 | 167 / 0 / 553 | 222 / 0 / 498 |
| 18 / 30 m | 0 | 68 / 0 / 652 | 84 / 0 / 636 |

The assisted rule improves the first condition by 76 single matches out of 720. When the target lies outside the radius, it can yield **more wrong single matches**. The zero wrong counts in the larger windows arise because the crossing is inside those windows by construction and the answers are ideal. A real phone does not know its true offset.

**Product decision.** Treat the initial circle as a display hint. Expand it when the estimated uncertainty warrants it and compare alternatives before proposing a road. If a wider plausible area introduces another plausible level or side, demote the answer to “check road”. No reliable uncertainty estimate means manual selection or unknown. Never infer that a single map candidate proves road identity.

## 3. Can a sign reading be trusted?

Windows OCR (en-US) processed generated images locally. The first batch used 30 clear, 15 difficult and 15 controls. Thirty clear and seven difficult labels matched exactly after uppercasing and normalizing whitespace. The first test revealed that a fragment could contain a plausible number. For the second batch we required GATE, EXIT or PILLAR followed by one to three digits and no other content. These are desktop synthetic tests, not photographs or Android ML Kit results.

| Second batch | Correct and relevant | Withheld | Misleading if used |
|---|---:|---:|---:|
| 60 clear | 60 | 0 | 0 |
| 60 stress | 26 | 19 | 15 |
| 30 control strings | 0 | 30 | 0 |
| 30 valid signs assigned to the wrong place | 0 | 0 | 30 |

The 15 stress failures deliberately hide the last digit. The image no longer contains it. The model read the visible characters. Mistaking partial evidence for a complete identifier is the failure. All 30 decoys are legible by design and carry no location evidence. Their failure illustrates a missing relevance check. No observed false-acceptance rate for people follows from either condition. See [the original](Figures/Sign_Original.png) and [masked test 064](Figures/Sign_Covered.png).

**Product decision.** Check proximity to the incident, ask whether the entire sign can be seen and collect the digits independently before showing a suggestion. If those checks fail or the numbers disagree, omit the number. Do not ask someone to move closer or keep scanning. Keep camera input optional. A second read of the same occlusion is not independent evidence. If independent confirmation slows the call, drop the sign step. This revised human interaction remains untested.

## Reproduction

In Research/Tests use Python 3.14 with Shapely 2.2 and Pillow. Run GPS_Offset_Test.py to regenerate both map CSVs from the sibling GeoJSON and crossing table. Run Sign_Score.py to reconstruct the OCR grade tables from the captured readings and labels. To recreate the synthetic PNGs on Windows with the listed system fonts, run Sign_Test.py and Hard_Sign_Test.py. The second set uses seed 15122026. The provided Windows PowerShell recognizer script processes the first set. The companion challenge script processes the second. Both use a locally installed en-US recognizer. Compare to the supplied readings before replacing them. A different recognizer, font version or device may change results.

No bootstrap confidence interval or statistical significance is claimed. This is a deterministic test of geometry and assumptions. © OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright. See Geography.md for the source extract, filtering and full technical limitations.
