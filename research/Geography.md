# SayWhere • Geographic evidence

## A reproducible geographical test

**One fixed point.** See row 2 of Crossings.csv. Way 27555707 (Outer Ring Road, missing layer treated as zero) crosses way 40696221 (Silk Board Flyover, layer 1). Encoding the calculated longitude and latitude gives 4P3-JM5-6MP8. Both road descriptions are compatible with that horizontal point. This is a constructed counterexample to location alone resolving road identity. It does not establish how often this happens. The earlier 4P3-JM5-64KJ belongs to a different example at 12.9180 N and 77.6224 E.

**Second fixed point.** A crossing of ways 40696221 and 1254771465 yields 4P3-JM5-T9J4. Both ways have explicitly tagged elevated layers. “On a flyover” alone fails this example. A more useful prompt would ask which named road or ramp the person saw.

**Local extract.** 15 December 2026 IST. [OpenStreetMap map API](https://api.openstreetmap.org/api/0.6/map.json?bbox=77.618,12.914,77.628,12.922). The included Silk-Board.geojson retains selected road types, geometry, ordered node references, selected tags and named bus stops. It excludes person metadata. The local download contains full ways, some extending beyond the box. Length calculations clip them. It has 292 road ways and 20 named stop nodes, including repeated names. A stop is an optional cue. Never infer that a reported incident is at a stop.

**Local crossing logic.** Within the box, take unordered road-way pairs with at least one bridge=yes, different effective layer values and no shared node. Keep line crossings. Missing layer defaults to zero. One way pair may contribute more than one intersection. The 45 crossing records occupy 44 distinct DIGIPIN cells. Three records use explicit nonzero tags on both roads. The remaining 42 depend on a ground assumption and could include errors. Missing links, incorrect elevation tags, access restrictions, construction and near-overlaps require manual validation. These are map observations, never crash or dispatch counts.

**Uncertainty test.** Sensitivity.csv varies illustrative range and angle. Cross-track distance from an intended target to a misdirected sightline equals range × sin(angle). Count distinct local OSM way IDs whose closest point is inside that radius around the example. At 30 m and 20°, 10.26 m contains five way IDs. They may be pieces of the same road. This is a stress test, not a measured phone error distribution, search radius recommendation or a list of legal approaches.

**Inherited Bengaluru file.** The supplied 14 December snapshot has 186 cluster anchors and 200 long bridge sections. Its stored crossing counts sum to 1,231. Original stack2.js groups a crossing with the first existing anchor less than 150 m away. The result depends on input order and bridge segmentation. It is neither a count of distinct junctions nor a lower bound. The 186-point layer cannot direct traffic. Raw roads.json was absent, so we verified the exported counts independently but did not recreate the original extraction.

## Independent paired-road comparison

Using a separate Southern Zone extract, we estimate **72.4%** of mapped motorway-through-secondary line length in the Bengaluru study box has an opposite-running one-way neighbour within 30 m (1363.037 of 1882.639 km). Changing the spacing from 15 to 40 m moves the result from 58.81% to 73.23%. Including tertiary brings the 30 m estimate to 45.19%. For Silk Board alone, the same narrower class definition gives 82.01% at 30 m. This sensitivity is why the pitch focuses on a named crossing rather than a universal percentage.

The original 1,501 / 1,941 km calculation lacks an exact road selection, pairing algorithm and raw data. Do not use the inherited 77% in the entry. Treat the new experiment as a separately defined measure. Each carriageway contributes its own length, so these numbers are not corridor kilometres. A one-way street alone is insufficient evidence of a physical divider.

- Use WGS84 longitudes 77.46 to 77.78 and latitudes 12.83 to 13.14 for the city box. Test a second window from 77.618 to 77.628 and 12.914 to 12.922 at Silk Board. Use a local equirectangular approximation at 12.97° N. The regional scan preselects road ways with a node inside the city bounds plus 0.01° margin. A very long way with no such nodes could be missed.
- Clip linework. Include motorway, trunk, primary and secondary. Repeat including tertiary. Exclude link classes. Count tagged one-way lines and implicit motorway directions, reversing -1. Split constituent segments into cells at most ten metres long. Weight each midpoint by its share of line length.
- Search within 15, 25, 30 or 40 m for a distinct one-way way at least 2 m away with opposite direction within 20 degrees, matching layer, tunnel and bridge flags. Count each midpoint once. Divide paired length by all selected directed and two-way line length. Two unrelated parallel streets can match. Curves, incomplete tags or unusually wide medians can fail.
- These are candidate locations to ask about direction. They do not indicate road access or incident probability. No claim of complete or current coverage.

## Re-run

The map data and derived databases are © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Retain attribution and share the derived databases accordingly. The geographic tables and scripts support independent verification.

1. In a separate working copy of research use Python 3.14 with numpy, shapely 2.2 and osmium 4.4. Running verify.py regenerates Crossings.csv and Sensitivity.csv from the two bundled geographic files. Local-audit.py regenerates local-results.json.
2. For the regional run, obtain the [dated Southern Zone PBF](https://download.geofabrik.de/asia/india/southern-zone/southern-zone-261213.osm.pbf) via Geofabrik. Published MD5 is 937ee8313f6c5ac0c3bcc9fde95d8659. Run python audit.py southern-zone-261213.osm.pbf to regenerate city-results.json. The regional source is omitted from the handoff due to its size. Newer extracts can change values.
3. See [Methods](Methods.md) for the simulation protocol and [Sources](Sources.md) for the slide references.
