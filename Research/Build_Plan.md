# SayWhere • Build and test plan

Round 1 contains an idea, screen concepts and desk research. The proposed Round 2 prototype would be built during 16–20 December, subject to selection and the [Cup terms](https://iqoobuilderscup.reskilll.com/terms/). The intended final device is the iQOO 16. Device performance is unknown.

## On-device processing and the role of each model

SayWhere proposes **local inference after setup**. Model and language files may require an initial download. Prepare them before practice, check availability and test in airplane mode. The app needs no cloud model, inference endpoint or account. Service setup and diagnostics are separate from processing. Review [ML Kit data terms](https://developers.google.com/ml-kit/terms) before any deployment. Never switch silently to a remote recognizer.

| Input | Intended operation | If evidence is missing |
|---|---|---|
| Short foreground location track | Use [Fused Location](https://developers.google.com/android/reference/com/google/android/gms/location/FusedLocationProviderClient) and local road lines. Rank layers by their mean distance from the last four fixes. See [replay](Level_Study.md). | A fresh launch cannot supply a prior track. Manual or unknown is the starting state. |
| Speed, heading and optional [relative pressure](https://developer.android.com/develop/sensors-and-location/sensors_position) | A later LiteRT classifier could score path fit, heading agreement and pressure change during a known approach. Measure against map matching alone. Reserve unseen crossings by junction, keeping all shifts of one trace together. | No calibrated phone results exist. Discard pressure if missing or inconsistent. Keep the simpler rule unless the classifier improves errors at comparable coverage. |
| Road names and levels | A deterministic [question rule](Test_Methods.md) compares remaining choices. If both roads are elevated, ask their names. Skip unfamiliar names. | Never promote a single remaining road to confirmed. An empty set permits free description. |
| Speech in a fictional drill | Use Android [on-device recognition](https://developer.android.com/reference/android/speech/SpeechRecognizer) only after checking service and language availability. Let the rider correct the transcript. Try a local quantized Gemma model through [LiteRT-LM for Android](https://ai.google.dev/edge/litert-lm/android) to label exact spans for caller and crash. | If language files, memory or accelerator support are insufficient, fall back to two labelled fields. No microphone during emergency calls. |
| Printed sign | Request a single [CameraX](https://developer.android.com/media/camera/camerax/analyze) frame, crop to the sign, rotate correctly and run [bundled ML Kit](https://developers.google.com/ml-kit/vision/text-recognition/v2/android) locally. Release the frame after processing. | Collect the rider’s digits independently first. Omit any incomplete, unrelated or disputed number. |
| Confirmed fields | Kotlin validates each role against the transcript and selected roads. A fixed template assembles the incident first, caller last. Offer [TextToSpeech](https://developer.android.com/reference/android/speech/tts/TextToSpeech) only with an installed offline voice. | An unsupported [script](https://developers.google.com/ml-kit/vision/text-recognition/v2/languages), ambiguous role or failed model leaves manual entry and visible text available. |

### How to challenge the language model

Hide the practice answer key from the model. Give it only a corrected transcript. Ask for two spans or unknown. Reject any generated number, unsupported name or span outside the transcript. Even exact spans can be assigned to the wrong role. Display both fields for confirmation, then compare with the separate scene key. Neither a map nor an LLM may overrule a rider. No stored recording, real call or automatic send is required.

| Fictional utterance | Expected response |
|---|---|
| “I’m on the flyover. The crash is below.” | Caller above, crash below. Leave the road name open. |
| “The crash is on the flyover. I’m below.” | Same terms, reversed roles. A keyword list alone fails this test. |
| “I’m on Depot Road.” | Incident unknown. Ask once or skip. |
| “We’re both on Station Link.” | Permit the same road for both. |
| “It’s on the ramp. Wait, I’m not sure.” | Withhold the disputed road. |

Compare the proposed model with the two-field manual baseline. Log role reversals, omissions, false facts, corrections, time, peak memory and heat separately. Any invented fact reaching the final sentence blocks that path. These are planned tests. Device support, language coverage and latency on iQOO 16 remain open. The first version can ship as a drill without a trained classifier or language model.

## Day-three acceptance check

Use a fresh installation with the maps already bundled. Turn on airplane mode, deny all runtime permissions and leave optional model files absent. Start a simulated call immediately. Choose separate roads, reverse them, choose the same road, and leave one unknown. Verify that the sentence changes with each edit, omits unsupported details and clears completely between attempts. No control may dial, send or require a permission to finish. If any step fails, pause optional work.

The [wider search experiment](Test_Methods.md) is an optional way to flag ambiguity during the drill. Do not infer that a single map match is correct. Never use the caller’s estimated layer to fill a missing incident road.

### Minimum demonstration before optional work

The Android builder runs each scene with every optional feature off. The second builder uses the [practice cards](Practice_Cards.pdf) to compare the displayed sentence with the expected facts, then they swap roles. These are acceptance criteria for the future build. There are no handset results yet.

| Attempt | Required behaviour | Block the demo if |
|---|---|---|
| X, then reverse the roads | Show Depot Road as the incident and Lake Flyover as the caller. Swap both roles. Remove the old gate and relative level until reconfirmed. | Either role or a previous landmark stays in the new report. |
| Y, both elevated | Ask for a name or allow unknown. | “Elevated” silently becomes Market Ramp. |
| Z, same road | Accept Station Link for both. | The app insists on two different roads. |
| No listed road or a correction | Keep “unknown” available. Let the witness remove a detail after editing. | A missing fact is filled from a caller fix or cached guess. |
| Interrupt, discard, restart | The next attempt starts empty. | An old field, recording or image reappears. |

Use one local diagram per scene. Keep the answer key out of the question rule. No routing, live map service, model training, permissions or stored journey history are needed for these checks. Run the [three-area replay](Test_Methods.md#three-additional-bengaluru-areas) separately from the demonstration. It tests map behaviour, never the Android interface.

## Five-day plan

| Day | Android and interaction | Maps and evaluation |
|---|---|---|
| 1 | Check available offline models. Build the inert start and manual path | Package three fictional scenes and a Silk Board extract |
| 2 | Add separate witness and incident fields and local question order | Check response templates, missing names and two elevated roads |
| 3 | Finish editable read-back. Run the five acceptance checks | Replay synthetic approaches. Keep tracking off by default |
| 4 | Compare manual entry with printed-sign OCR. Try voice only if supported | Test denial, cropping, decoys, process loss and accessibility |
| 5 | Rehearse the drill, caption the recording and freeze the build | Publish the device, counts, untested cases and all failures |

Proposed split for team confirmation. Rehan covers Android, Hrishikesh covers maps and evaluation. Swap roles for verification. Cut live location first, then the language model. If a core check fails, reserve day four for repairs. A learned layer classifier is future research. If a sensor or model is unavailable, retain the manual exercise and report the missing test.

## The drill comes first

The app opens on “Training simulation. No one will be contacted.” The first control starts the mock call straight away, even with every permission denied. Nothing waits on sign-in, GPS, the camera, AI or analytics consent. The training label stays on screen throughout. The test build contains no dialing, messaging or dispatch code. In a real emergency, call 112 directly and follow the operator.

**Flow.** Ready → mock call started → caller places themselves → incident road chosen from the map candidates, or “I can't tell” → optional landmark → read-back → edit or clear. “Unknown” is allowed at every step, and there is always a way to skip straight to the plain read-back. Each field records where it came from (the witness, a model suggestion or the phone's fix) and whether the witness confirmed it.

**Example.** The witness is on Silk Board Flyover and the crash is on Outer Ring Road below. In a separate fictional practice variant, a complete sign says Gate 4. The witness enters 4 and the camera reads 9. Suppress the disputed landmark. The remaining read-back becomes “The crash is on Outer Ring Road below Silk Board Flyover. I'm on the flyover. Direction unknown.” A suggestion never overwrites a correction. A missing fact is left out or stated as unknown.

**Read-back order.** Say Where: side (which road), anchor (a landmark), you (where the caller is).

## Engineering choices

- One foreground activity with a small explicit state machine and a template renderer that can be unit tested.
- The current exercise lives in memory only. It is cleared on finish, discard, expiry or process loss, and old details never come back in a new drill.
- Road candidates come from a bundled local extract of the Silk Board area (© OpenStreetMap contributors, ODbL 1.0). The question order follows the adaptive rule in [Methods](Test_Methods.md), and a single remaining candidate still needs the witness to confirm it.
- Camera permission is requested only after Scan. One cropped sign is processed in memory, the frame is released and the camera closes on success, failure or cancel.
- Sign recognition uses bundled ML Kit Latin text recognition (about 4 MB per ABI, minSdk 23). Its output is untrusted text: bound its length, strip control characters and never treat it as a link, phone number or road level. Conflicting signs mean manual choice or skip.
- ML Kit has no Kannada script, so Kannada signs are typed in. ML Kit may send usage data to Google when online, so demos run in airplane mode.

## Where does the incident point come from?

During the drill the witness marks the incident on a local diagram, or chooses the named road directly. Do not centre an incident search on the device by default. If the map is wrong or missing, accept a free description. The exercise has a hidden answer key for scoring after the report. The live world would have no such key.

Start with “level unknown”. The user can bypass name prompts before the first question. Only a visible, explicitly enabled passenger drill could collect a short track in volatile memory. Clear on interruption, exit or expiry. Do not ask for background location. Use the [path replay](Level_Study.md) solely to test the design. Relative pressure might one day distinguish some approaches but requires hardware, calibration and an independent reference. We have no measured threshold for it.

## Location

Show the fix's age and horizontal accuracy. For the prototype, warn when the fix is over 30 seconds old or the accuracy is worse than 50 m, pending field calibration. No horizontal fix establishes a road level. The witness's compass bearing is never used as the crash direction. Coordinates are never sent automatically and there is no reverse-geocoding dependency.

## Accessibility

Large tap zones, edit buttons on every read-back line, high contrast, plain language, screen reader labels and nothing that relies on colour or sound alone. Test at 200% font size, one-handed, in bright light, with audio muted, after a language change and after interruptions. A localised release needs native review and reverse translation first.

## Separate device evaluation if shortlisted

Run these checks on available hardware after the core works. Reserve iQOO 16 profiling for access to that phone. Long performance sessions, a full sign benchmark and rider studies are outside the five-day minimum.

- **Capability checks.** On a fresh install try no network, denied camera, denied location, an imprecise fix, a stale fix, a blank sign, an ambiguous sign, an unfamiliar valid sign, an interrupted scan, background and return, and restart. Record expected and observed state and any retained data. Stop on any external contact, any old fact in a new session or any wrong detail accepted silently.
- **Sign recognition.** Rerun the frozen 60-sign set from the desktop test (30 clear, 15 difficult, 15 blank or unreadable) with ML Kit on the handset. Report correct out of 45 readable, false suggestions out of 15 negatives, accepted errors out of all confirmed entries and abstentions by group. Time Scan to visible result and publish p50 and p95 with the sample size. Target p95 under two seconds. Then use the 180-image challenge separately. A trainee records digits before seeing the AI result. Compare manual entry versus manual entry with the check, using disjoint, counterbalanced sign sets. Score correctly included, wrong and omitted numbers against a concealed key. Treat out-of-place signs as irrelevant regardless of legibility. Agreement alone cannot establish relevance or completeness. No real incident photography.
- **Phone performance.** Two matched 60-minute sessions: idle with the screen on, then repeated manual and assisted drills. Cool and reset between runs and log every five minutes. Report charge drop, thermal status and headroom, peak memory, frame times, capture duration, cold starts, crashes and cleanup. A missing metric is reported as missing, not as zero.
- **Targets.** 10 of 10 complete end-to-end attempts, zero unintended sends and no stale fields.

## Pilot decision rule, set before the drill

The [pilot](Pilot_Plan.md) compares a map pin alone, a paper script and SayWhere. SayWhere earns its place only if at least two more of ten listeners pick the right road than with the paper script, with no extra wrong details and no later median start to the mock call. Scanning stays only if it improves accuracy or read-back time without costing correctness. If every method scores at ceiling, test harder matched scenes. If the paper script does as well, report that and drop what does not help.

## Questions judges may ask

- **Why would a stranger install this?** We start with riders who have already practised it in a drill. It does not depend on strangers installing it at the scene.
- **Why not just use 112?** Use 112. SayWhere helps the caller describe what they see and sends nothing into ERSS.
- **Why not a paper card?** Paper is a real alternative and it is in the pilot. If it does as well, we publish that.
- **Does a better description save lives?** The pilot measures whether a listener picks the right road. Response time and survival need partner-led studies.
- **Why would a fleet pay again?** The trainer sets the threshold before the session and we repeat with fresh scenes after two weeks. Demand stays unverified until a buyer acts.
