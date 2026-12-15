# SayWhere • Geographic evidence

## A reproducible geographical test

**One fixed point.** See row 2 of Crossings.csv. Way 27555707 (Outer Ring Road, missing layer treated as zero) crosses way 40696221 (Silk Board Flyover, layer 1). Encoding the calculated longitude and latitude gives 4P3-JM5-6MP8. Both road descriptions are compatible with that horizontal point. This is a constructed counterexample to location alone resolving road identity. It does not establish how often this happens. The earlier 4P3-JM5-64KJ belongs to a different example at 12.9180 N and 77.6224 E.

**Second fixed point.** A crossing of ways 40696221 and 1254771465 yields 4P3-JM5-T9J4. Both ways have explicitly tagged elevated layers. “On a flyover” alone fails this example. A more useful prompt would ask which named road or ramp the person saw.

**Local extract.** 15 December 2026 IST. [OpenStreetMap map API](https://api.openstreetmap.org/api/0.6/map.json?bbox=77.618,12.914,77.628,12.922). The included Silk_Board.geojson retains selected road types, geometry, ordered node references, selected tags and named bus stops. It excludes person metadata. The local download contains full ways, some extending beyond the box. Length calculations clip them. It has 292 road ways and 20 named stop nodes, including repeated names. A stop is an optional cue. Never infer that a reported incident is at a stop.

**Local crossing logic.** Within the box, take unordered road-way pairs with at least one bridge=yes, different effective layer values and no shared node. Keep line crossings. Missing layer defaults to zero. One way pair may contribute more than one intersection. The 45 crossing records occupy 44 distinct DIGIPIN cells. Three records use explicit nonzero tags on both roads. The remaining 42 depend on a ground assumption and could include errors. Missing links, incorrect elevation tags, access restrictions, construction and near-overlaps require manual validation. These are map observations, never crash or dispatch counts.

**Uncertainty test.** Sensitivity.csv varies illustrative range and angle. Cross-track distance from an intended target to a misdirected sightline equals range × sin(angle). Count distinct local OSM way IDs whose closest point is inside that radius around the example. At 30 m and 20°, 10.26 m contains five way IDs. They may be pieces of the same road. This is a stress test, not a measured phone error distribution, search radius recommendation or a list of legal approaches.

**Inherited Bengaluru file.** The supplied 14 December snapshot has 186 cluster anchors and 200 long bridge sections. Its stored crossing counts sum to 1,231. Original stack2.js groups a crossing with the first existing anchor less than 150 m away. The result depends on input order and bridge segmentation. It is neither a count of distinct junctions nor a lower bound. The 186-point layer cannot direct traffic. Raw roads.json was absent, so we verified the exported counts independently but did not recreate the original extraction.

## Additional study areas for slides 17 and 19

We selected the three largest cluster counts remaining in the supplied city file after excluding Silk Board (S26). We selected areas before replaying the rule. These anchors were chosen for density. They are not a representative sample of Bengaluru. The original cluster counts are only for selection. New shapes and a fresh crossing count come from the local OpenStreetMap extracts below.

| Anchor | Selection count | Road ways in extract | Crossing pairs in inner box | Pairs relying on assumed ground |
|---|---:|---:|---:|---:|
| [S54, Electronic City Flyover area](https://api.openstreetmap.org/api/0.6/map.json?bbox=77.670201,12.840650,77.678201,12.848650) | 29 | 182 | 15 | 15 |
| [S28, NICE Road area](https://api.openstreetmap.org/api/0.6/map.json?bbox=77.473149,13.051644,77.481149,13.059644) | 26 | 146 | 10 | 10 |
| [S65, Hebbal Flyover area](https://api.openstreetmap.org/api/0.6/map.json?bbox=77.586720,13.039667,77.594720,13.047667) | 25 | 141 | 27 | 24 |

The bundled [three-area extract](Tests/Transfer_Roads.geojson) contains only road geometry, node and way IDs, relevant tags and site codes from the 15 December 2026 map reads. Each box extends 0.004° either side of its anchor. Only crossings within 0.003° of each anchor on both axes are scored. The buffer reduces edge effects. We used the Silk Board crossing logic with a fixed local planar approximation. Of 52 pairs, 49 depend on the missing-layer convention. Mapped access restrictions and usable approaches were not verified. A road label in the file is not field confirmation.

The [study script](Tests/Transfer.py) reads the frozen extract by default. To regenerate it in a separate copy, save the linked API responses as S54.json, S28.json and S65.json in one folder and pass that folder as the script’s sole argument. Live map edits can change the results. Keep raw API metadata out of the public repository. © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/).

## Re-run

The map data and derived databases are © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Retain attribution and share the derived databases accordingly. The geographic tables and scripts support independent verification.

1. In a separate working copy of research use Python 3.14 with numpy, shapely 2.2 and osmium 4.4. Running Verify.py regenerates Crossings.csv and Sensitivity.csv from the two bundled geographic files. Silk_Board_Audit.py regenerates Silk_Board_Results.json.
2. See [Methods](Test_Methods.md) for the simulation protocol and [Sources](Sources.md) for every source behind the deck.
