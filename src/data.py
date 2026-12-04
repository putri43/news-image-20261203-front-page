# Story data for the Thursday 3 December 2026 front page.
# Every item was verified against primary reporting on 4 Dec 2026 (Reuters,
# AP, BBC, NASA/JPL, Antara/BNPB, European Commission, CNBC, Chess.com).
# Badge meanings: OFFICIAL = the authority's own words; CONFIRMED = 2+ outlets;
# REPORTED = one outlet or preliminary data; CLAIM = one side, unverified.
# Regions: North America, South America, Caribbean, Europe, Middle East,
# Africa, South Asia, Southeast Asia, East Asia, Oceania, Space, Global.

DATE_LINE = "THURSDAY 3 DECEMBER 2026"
SUBHEAD = ("Kim ends China visit  ·  Kyiv mall hit on third day of strikes  ·  "
           "Clipper slingshots past Earth")

# 13 illustrated panels: 3 leads + 10 small. Each has a map pin (lat, lon).
PANELS = [
    dict(n=1, lead=True, region="East Asia", field="Politics",
         badge="CONFIRMED", scene="kim",
         kicker="CHINA \u00b7 TIANJIN", lat=39.1, lon=117.2,
         headline="KIM ENDS CHINA VISIT",
         body=("First state visit in 44 years ends in Tianjin; Xi pledges "
               "deeper ties as Kim tours the port and a dairy plant."),
         source="Reuters \u00b7 KCNA"),
    dict(n=2, lead=True, region="Europe", field="Conflict",
         badge="CONFIRMED", scene="kyiv",
         kicker="UKRAINE \u00b7 KYIV", lat=50.45, lon=30.52,
         headline="KYIV MALL HIT, 4 KILLED",
         body=("Missile strikes the Oasis mall in Obolon on a third straight "
               "day of daytime attacks; 12 wounded, after 24 killed on Wednesday."),
         source="Reuters \u00b7 AP"),
    dict(n=3, lead=True, region="Space", field="Science",
         badge="OFFICIAL", scene="clipper",
         kicker="SPACE \u00b7 WEST OF AFRICA", lat=5.0, lon=-25.0,
         headline="CLIPPER SLINGSHOTS PAST EARTH",
         body=("NASA probe passes about 3,200 km overhead at 20:14 UTC; "
               "its last gravity assist on the way to Jupiter, arrival April 2030."),
         source="NASA \u00b7 JPL"),
    dict(n=4, region="Middle East", field="Conflict",
         badge="CLAIM", scene="hormuz",
         kicker="STRAIT OF HORMUZ", lat=26.5, lon=56.5,
         headline="IRGC CLAIMS 5TH TANKER MINED",
         body=("Guards say a tanker hit a sea mine; no vessel named, "
               "no proof; the US disputes the claims."),
         source="Reuters \u00b7 IRGC"),
    dict(n=5, region="South Asia", field="Disaster",
         badge="OFFICIAL", scene="nepal",
         kicker="NEPAL \u00b7 KATHMANDU", lat=27.7, lon=85.3,
         headline="NEPAL DECLARES 3,915 DEAD",
         body=("August flood missing declared dead; "
               "toll rises to 5,366, incl. 623 foreigners."),
         source="AP \u00b7 Reuters"),
    dict(n=6, region="South Asia", field="Politics",
         badge="CONFIRMED", scene="india",
         kicker="INDIA \u00b7 NEW DELHI", lat=28.6, lon=77.2,
         headline="INDIA EXPANDS PARLIAMENT",
         body=("Rajya Sabha passes delimitation 177\u201365; Lok Sabha ceiling "
               "to 850, plus a women's quota."),
         source="Live Law \u00b7 The Hindu"),
    dict(n=7, region="Europe", field="Defence",
         badge="CONFIRMED", scene="shield",
         kicker="FRANCE \u00b7 PARIS", lat=48.85, lon=2.35,
         headline="DENMARK JOINS FRENCH NUCLEAR SHIELD",
         body=("Frederiksen and Macron sign a nuclear deterrence "
               "declaration; no weapons on Danish soil."),
         source="Reuters \u00b7 \u00c9lys\u00e9e"),
    dict(n=8, region="Africa", field="Migration",
         badge="REPORTED", scene="boat",
         kicker="OFF MAURITANIA", lat=20.9, lon=-17.0,
         headline="BOAT TOLL FEARED 100+",
         body=("Senegal pirogue reaches Mauritania, 176 survive; "
               "IOM fears 100+ dead; 224 unconfirmed."),
         source="BBC \u00b7 IOM"),
    dict(n=9, region="Global", field="Climate",
         badge="REPORTED", scene="climate",
         kicker="GLOBAL \u00b7 COPERNICUS", lat=50.85, lon=4.35,
         headline="NOVEMBER FIRST MONTH PAST 2\u00b0C",
         body=("November +2.05\u00b0C above pre-industrial, "
               "a first in Copernicus records; preliminary data."),
         source="Copernicus"),
    dict(n=10, region="North America", field="Technology",
         badge="CONFIRMED", scene="chip",
         kicker="USA \u00b7 WASHINGTON", lat=38.9, lon=-77.0,
         headline="HUANG: CHIPS SMUGGLED TO CHINA",
         body=("Nvidia chief tells the Senate that computers "
               "with its chips are being smuggled to China."),
         source="AP \u00b7 Reuters"),
    dict(n=11, region="Middle East", field="Conflict",
         badge="CONFIRMED", scene="gaza",
         kicker="GAZA \u00b7 RAFAH", lat=31.3, lon=34.25,
         headline="GAZA FORCE IN 60 DAYS",
         body=("Up to 500 troops to Rafah in 60 days; "
               "rain floods tents; a boy, 5, drowns."),
         source="Reuters \u00b7 UN"),
    dict(n=12, region="Global", field="Markets",
         badge="CONFIRMED", scene="markets",
         kicker="GLOBAL \u00b7 MARKETS", lat=40.7, lon=-74.0,
         headline="BITCOIN SINKS, GOLD HOLDS",
         body=("Bitcoin \u22129.28% as NSA, tech firms urge post-quantum "
               "encryption; gold $3,759; Brent $90.15."),
         source="Reuters \u00b7 One Turn"),
    dict(n=13, region="Southeast Asia", field="Disaster",
         badge="OFFICIAL", scene="sumatra",
         kicker="INDONESIA \u00b7 N. SUMATRA", lat=3.6, lon=98.7,
         headline="SUMATRA FLOODS HIT 4,715 HOMES",
         body=("BNPB: floods hit 4,715 households in 7 districts; "
               "toll 712 dead, 507 missing (2 Dec)."),
         source="Antara \u00b7 BNPB"),
]

# 31 more dated stories, one line each (numbers 14-44).
# Tuple: (number, headline, source, region, field).
ALSO = [
    (14, "EU ministers agree tighter Russian visas", "Reuters", "Europe", "Politics"),
    (15, "Germany summons Russian envoy over Kyiv embassy damage", "Reuters", "Europe", "Politics"),
    (16, "Russia cites \u2018fake\u2019 Macron\u2013Burnham transcript; both deny it", "Reuters", "Europe", "Conflict"),
    (17, "Russia says it hit 2 cargo ships off Odesa", "Reuters \u00b7 CLAIM", "Europe", "Conflict"),
    (18, "Ukraine drones hit Nizhnekamsk hub; Russia claims 918 downed", "Reuters", "Europe", "Conflict"),
    (19, "Kharkiv strike injures 9 overnight", "Reuters", "Europe", "Conflict"),
    (20, "Papua unrest: 10 dead, toll disputed", "Reuters", "Oceania", "Conflict"),
    (21, "Record storm floods Southern California and Tijuana", "One Turn", "North America", "Disaster"),
    (22, "Tesla\u2013SpaceX in \u2018heated\u2019 merger talks; chair: no deal yet", "CNBC", "North America", "Markets"),
    (23, "EC: Meta failed to tackle scam ads; fine up to 6% possible", "European Commission", "Europe", "Technology"),
    (24, "UK to ban ransom payments by hospitals, schools, councils", "The Record", "Europe", "Justice"),
    (25, "UK cyber agency confirms new encryption threat", "NCSC", "Europe", "Technology"),
    (26, "Fort Hood shooter\u2019s execution set for Saturday after stay lifted", "AP", "North America", "Justice"),
    (27, "Houthi missile debris hits Riyadh tower; 4 hurt", "QNA", "Middle East", "Conflict"),
    (28, "4 Syrian officers die at Saudi naval base; cause disputed", "AP", "Middle East", "Conflict"),
    (29, "Senate clears Epstein files bill II unanimously; to Trump\u2019s desk", "Reuters", "North America", "Justice"),
    (30, "US Treasury moves to cut UBL\u2019s UAE branches off dollar access", "Treasury", "South Asia", "Markets"),
    (31, "Eisenkot back on track to form Israeli government", "Just Security", "Middle East", "Politics"),
    (32, "Army review: drone evaded all sensors in Kuwait strike, 6 killed", "AP", "Middle East", "Conflict"),
    (33, "Nvidia chips trained Iran satellite AI that targeted US bases", "CNBC", "Middle East", "Technology"),
    (34, "Gukesh\u2013Sindarov Game 8 drawn; Sindarov leads 5\u20133", "Chess.com", "Europe", "Sport"),
    (35, "Cambodia seized 3 ships with N. Korean cargo, US document shows", "Yonhap", "Southeast Asia", "Politics"),
    (36, "Haitian, Salvadoran troops retake facilities from gangs", "Reuters", "Caribbean", "Conflict"),
    (37, "Pope condemns settler attacks on West Bank churches", "Tempo", "Middle East", "Faith"),
    (38, "Vatican panel finds abuse in religious orders", "One Turn", "Europe", "Faith"),
    (39, "France to announce 8 new nuclear reactors", "One Turn", "Europe", "Energy"),
    (40, "World\u2019s largest wildlife crossing opens near Los Angeles", "One Turn", "North America", "Climate"),
    (41, "Ethiopia approves shift to presidential system", "One Turn", "Africa", "Politics"),
    (42, "Venezuela\u2019s Gonz\u00e1lez returns from exile", "One Turn", "South America", "Politics"),
    (43, "UN: Israel likely committed war crimes in Lebanon", "One Turn", "Middle East", "Conflict"),
    (44, "El Salvador begins mass trial of 500+ Barrio 18 suspects", "One Turn", "North America", "Justice"),
]

REGIONS_ORDER = ["Europe", "Middle East", "North America", "South Asia",
                 "Southeast Asia", "East Asia", "Africa", "Oceania",
                 "Caribbean", "South America", "Space", "Global"]

# Big numbers for the statistics strip: (number, label).
STATS = [
    ("4", "KILLED AT KYIV MALL"),
    ("3,915", "DECLARED DEAD \u00b7 NEPAL"),
    ("177\u201365", "RAJYA SABHA VOTE"),
    ("500", "TROOPS IN 60 DAYS"),
    ("+2.05\u00b0C", "NOVEMBER vs PRE-INDUSTRIAL"),
    ("3,200 KM", "CLIPPER FLYBY"),
]

# The day in UTC (time, event). All times verified from reporting.
TIMELINE = [
    ("04:06", "Boat toll reported"),
    ("07:53", "Kyiv air-raid alert"),
    ("13:08", "Syrian officers killed"),
    ("20:14", "Clipper flyby"),
    ("22:04", "Tesla chair speaks"),
]

# Stories deliberately left out: they happened on other days, or are unproven.
LEFT_OUT = [
    ("Warren Buffett dies at 96", "2 Dec \u2014 tributes"),
    ("Michael Caine dies at 93", "1 Dec"),
    ("Kim Keon Hee verdict upheld", "19 Nov"),
    ("Fort Hood shooting reports", "1 Dec"),
    ("UAE leaves Sudan Quad", "2 Dec"),
    ("Bougainville, PNG", "2 Dec"),
    ("Epstein estate settlement", "2 Dec \u2014 not the Senate bill"),
    ("Zelensky ceasefire offer", "2 Dec"),
]

SOURCES_LINE = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 AFP \u00b7 NASA/JPL \u00b7 "
                "Antara/BNPB \u00b7 European Commission \u00b7 CNBC \u00b7 Chess.com \u00b7 "
                "Copernicus \u00b7 One Turn")
