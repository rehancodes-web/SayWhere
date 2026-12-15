# Sources for the Round 1 deck

Every figure in [SayWhere_Presentation.pptx](../SayWhere_Presentation.pptx), by slide. Checked 15 December 2026.

## Slide 2 • Which road is the crash on?
- [© OpenStreetMap contributors • ODbL 1.0](https://www.openstreetmap.org/copyright): Silk Board Flyover (way 40696221) and Outer Ring Road (way 27555707)
- [India Post • DIGIPIN technical document](https://www.indiapost.gov.in/documents/offerings/intiatives/DIGIPIN_Technical_document.pdf): both roads give 4P3-JM5-6MP8
- [SayWhere • 45 crossing records](Crossings.csv) and [geographic methods](Geography.md)

## Slide 4 • How big is the problem?
- [MoRTH • Road Accidents in India 2024, para 1.3: 1,77,175 killed](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=34)
- [MoRTH 2024, table 4.4: two-wheeler riders 46.2% of deaths](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=98)
- [MoRTH 2024, table 6.2: Bengaluru, 894 killed in 4,769 crashes](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=120)
- [Deccan Herald • 1.46 lakh cases against delivery riders in Bengaluru, 2023–25](https://www.deccanherald.com/india/karnataka/bengaluru/traffic-violations-by-delivery-agents-soar-in-bengaluru-146-lakh-cases-between-2023-2025-3808044)
- [Madras Christian College for TNHSRP • Tamil Nadu 108 study, §5.2](https://hss.iitm.ac.in/ctap/wp-content/uploads/2023/01/108-Final-Report.pdf#page=87)

## Slide 5 • Why now?
- [Deccan Herald • Karnataka 108 fills in the caller's location](https://www.deccanherald.com/amp/story/india%2Fkarnataka%2Freal-time-tracking-gives-ambulance-services-faster-route-4016052)
- [Android • Emergency Location Service](https://www.android.com/safety/emergency-help/emergency-location-service/how-it-works/)
- [Home Affairs • ERSS 112](https://www.mha.gov.in/emergency-response-support-system-erss)
- [India Post • DIGIPIN technical document](https://www.indiapost.gov.in/documents/offerings/intiatives/DIGIPIN_Technical_document.pdf)

## Slide 6 • How does a witness use it?
- [Android • dialer intent (ACTION_DIAL)](https://developer.android.com/reference/android/content/Intent#ACTION_DIAL): opens the dialer, never calls by itself

## Slide 7 • What's new?
- [SayWhere • second questions, 124 vs 45](Tests/Second_Questions.csv), [source data](Tests/Red_Team_Results.csv) and [script](Tests/Red_Team.py)
- [SayWhere • position-shift tests](Tests/GPS_Offset_Results.csv) and [what the numbers mean](Test_Methods.md)

## Slide 7 • Prior work on elevated-road detection
- [Alibaba Cloud • Amap elevated-road recognition, 99.1% precision](https://www.alibabacloud.com/blog/amaps-transformation-from-navigation-positioning-to-high-precision-positioning_596546)
- [PolyU • barometer-assisted smartphone localization in multilayer road networks, 2023](https://research.polyu.edu.hk/en/publications/barometer-assisted-smartphone-localization-for-vehicle-navigation/)

## Slide 8 • Why does this need a phone?
- [Bosch • BMP390 pressure sensor, relative accuracy ±0.03 hPa](https://bosch-sensortec.com/products/environmental-sensors/pressure-sensors/bmp390)
- [iQOO • iQOO 15 specifications (no barometer listed)](https://iqoo.com/en/products/param/iqoo-15)
- [Android • position sensors](https://developer.android.com/develop/sensors-and-location/sensors/sensors_position)
- [ML Kit • on-device text recognition](https://developers.google.com/ml-kit/vision/text-recognition/v2/android) and [supported scripts (no Kannada)](https://developers.google.com/ml-kit/vision/text-recognition/v2/languages)
- [ML Kit • terms, including usage data](https://developers.google.com/ml-kit/terms): why the demo runs in airplane mode
- [SayWhere • desktop sign test](Tests/Hard_Sign_Graded.csv) and [first batch](Tests/Sign_Graded.csv)

## Slide 9 • Doesn't something already do this?
- [what3words • choosing another square](https://support.what3words.com/en/articles/1522114)
- [Android • Emergency Location Service](https://www.android.com/safety/emergency-help/emergency-location-service/how-it-works/)
- [Google Routes • flyover information](https://developers.google.com/maps/documentation/routes/flyover-narrow)

## Slides 10 and 11 • Build plan and pilot
- [SayWhere • build and test plan](Build_Plan.md)
- [SayWhere • pilot design](Pilot_Plan.md) and [scoring sheet](Pilot_Scores.csv)

## Slide 3 • Criteria
- [iQOO Builders Cup • Round 1 criteria](https://iqoobuilderscup.reskilll.com/)
