# SayWhere • Build and test plan

Round 1 contains an idea, screen concepts and desk research. The proposed Round 2 prototype would be built during 16–20 December, subject to selection and the [Cup terms](https://iqoobuilderscup.reskilll.com/terms/). The intended final device is the iQOO 16. Device performance is unknown.

## Five-day plan

| Day | Android and interaction | Maps and evaluation |
|---|---|---|
| 1 | Build the inert start screen and editable manual path | Package three fictional scenes and a Silk Board extract |
| 2 | Add separate witness and incident fields with unknown options | Check response templates, missing names and two elevated roads |
| 3 | Integrate the prompt order and explicit reject button | Replay synthetic approaches. Keep tracking off by default |
| 4 | Compare an independent entry with bundled sign recognition | Test denial, cropping, decoys, process loss and accessibility |
| 5 | Rehearse the drill, caption the recording and freeze the build | Publish the device, counts, untested cases and all failures |

Proposed split for team confirmation. Rehan covers Android, Hrishikesh covers maps and evaluation. Swap roles for verification. Cut live location first. If a sensor or model is unavailable, retain the manual exercise and report the missing test.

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

## Device tests on the competition phone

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
