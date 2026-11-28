# -*- coding: utf-8 -*-
"""Story data for the Friday 27 November 2026 world-news broadsheet.

Every fact was verified against wire/official sources on 29 Nov 2026 UTC:
Reuters, BBC, Guardian, AP, Al Jazeera, Bloomberg, SCMP, CNA, Kyiv Post,
Ukrinform, DW, AFP, EFE, FAO/WFP, INSEE, Electoral Commission NZ, SCC,
ISU, US Figure Skating, LA Times, India Today/Indian Express, NBC.
Tiers: OFFICIAL = an authority's own word or count; CONFIRMED = 2+ wire
outlets; REPORTED = 1 outlet or one side; CLAIM = one side's account.
"""

# region -> (label, hex colour). High-separation palette, no near-duplicates.
REGIONS = [
    ("W.EUROPE",   "#1D4ED8"),
    ("E.EUROPE",   "#B45309"),
    ("MID.EAST",   "#B91C1C"),
    ("AFRICA",     "#047857"),
    ("S.ASIA",     "#7C3AED"),
    ("E.ASIA",     "#C2410C"),
    ("SE.ASIA",    "#0891B2"),
    ("OCEANIA",    "#DB2777"),
    ("N.AMERICA",  "#374151"),
    ("GLOBAL",     "#57534E"),
]
REGION_COLOR = {k: v for k, v in REGIONS}

# tier styles
TIERS = {
    "OFFICIAL":  {"bg": "#12315E", "fg": "#FFFFFF", "border": "#12315E"},
    "CONFIRMED": {"bg": "#FFFFFF", "fg": "#12315E", "border": "#12315E"},
    "REPORTED":  {"bg": "#FFF7E6", "fg": "#8A4B0F", "border": "#B45309"},
    "CLAIM":     {"bg": "#B91C1C", "fg": "#FFFFFF", "border": "#B91C1C"},
}

# ---------------------------------------------------------------- leads
LEADS = [
    dict(
        num=1, kind="lead", region="MID.EAST", place="GULF OF OMAN", field="WAR",
        illo="ship",
        headline="US says it disabled a blockade runner",
        body="CENTCOM says a strike stopped the Palau-flagged Pacific Archer "
             "after it left Bandar Abbas to run the Iran blockade; its crew "
             "is unharmed.",
        why="The blockade\u2019s 6th interdiction since July",
        src="CENTCOM \u00b7 AP \u00b7 Al Jazeera", tier="OFFICIAL",
        lon=57.8, lat=24.4,
    ),
    dict(
        num=2, kind="lead", region="E.ASIA", place="SHANGHAI", field="MARKETS",
        illo="chart_up",
        headline="Beijing\u2019s pledge sends Chinese shares soaring",
        body="A rare midday State Council pledge of stronger \u201cnational team\u201d "
             "support lifted the CSI 300 4.2% \u2014 its best day since October "
             "2024 \u2014 as the Star 50 jumped 13%.",
        why="Beijing rallied its market at midday",
        src="State Council \u00b7 Bloomberg \u00b7 CNA", tier="OFFICIAL",
        lon=121.5, lat=31.2,
    ),
    dict(
        num=3, kind="lead", region="OCEANIA", place="WELLINGTON", field="ELECTION",
        illo="chamber",
        headline="Final count leaves Luxon one seat short",
        body="Official results give National, ACT and NZ First 65 of 130 "
             "seats; National fell two to 40 and Labour won the party vote, "
             "so the Opportunity Party\u2019s 7 MPs decide.",
        why="Another vote is possible",
        src="Electoral Commission \u00b7 RNZ \u00b7 Guardian", tier="OFFICIAL",
        lon=174.8, lat=-41.3,
    ),
]

# ---------------------------------------------------------------- cards
CARDS = [
    dict(
        num=4, region="E.EUROPE", place="KYIV", field="WAR", illo="drones",
        headline="Russia fires 155 drones at rail and power",
        body="Ukraine\u2019s air force says 155 drones, 83 jet-powered, hit "
             "railways and energy in 9 regions; the Nizhyn toll rose to 7.",
        why="The grid is hit again before winter",
        src="Ukrainian Air Force \u00b7 Kyiv Post", tier="OFFICIAL",
        lon=31.0, lat=51.0,
    ),
    dict(
        num=5, region="W.EUROPE", place="LONDON", field="CYBER", illo="padlock",
        headline="Cyber attack shuts UK benefits sites",
        body="The DWP took nearly all online services offline after a "
             "\u201clive and ongoing\u201d incident; UC and pension portals are "
             "down, though payments continue.",
        why="Millions rely on the portals",
        src="DWP \u00b7 BBC \u00b7 Guardian", tier="OFFICIAL",
        lon=-1.5, lat=52.0,
    ),
    dict(
        num=6, region="W.EUROPE", place="BERLIN", field="BUDGET", illo="parliament",
        headline="Bundestag passes record \u20ac556bn budget",
        body="MPs backed the 2027 budget 317\u2013260, with near \u20ac140bn for "
             "defence and \u20ac12bn more for Ukraine; borrowing is second "
             "only to 2021\u2019s.",
        why="Defence hits near \u20ac140bn",
        src="Bundestag \u00b7 Reuters \u00b7 DW", tier="OFFICIAL",
        lon=13.4, lat=52.5,
    ),
    dict(
        num=7, region="AFRICA", place="MOMBASA", field="JUSTICE", illo="gavel",
        headline="Starvation-cult pastor guilty of 123 deaths",
        body="A Kenyan court found Paul Mackenzie guilty of manslaughter "
             "over 123 Shakahola forest deaths; he is already serving a "
             "200-year term.",
        why="The verdict covers 2021\u201323 deaths",
        src="High Court \u00b7 Reuters \u00b7 BBC", tier="OFFICIAL",
        lon=39.7, lat=-3.4,
    ),
    dict(
        num=8, region="S.ASIA", place="NEW DELHI", field="POLITICS", illo="seats",
        headline="Cabinet clears bills for a 50% bigger Lok Sabha",
        body="Three bills would lift the house to about 850 seats and bring "
             "the 33% women\u2019s quota into force; shares freeze to 2051.",
        why="The women\u2019s quota takes effect",
        src="Union Cabinet \u00b7 India Today \u00b7 PRS", tier="OFFICIAL",
        lon=77.2, lat=28.6,
    ),
    dict(
        num=9, region="MID.EAST", place="GAZA CITY", field="WAR", illo="clinic",
        headline="Strike on MSF clinic kills 2 staff",
        body="An Israeli strike hit a building at an MSF clinic in Gaza "
             "City, killing two guards; MSF says its coordinates were "
             "shared, and the IDF is looking into it.",
        why="Aid sites hit again",
        src="MSF \u00b7 IDF \u00b7 Al Jazeera", tier="CONFIRMED",
        lon=34.5, lat=31.5,
    ),
    dict(
        num=10, region="E.ASIA", place="TOKYO", field="SPORT", illo="skater",
        headline="Malinin skates to a world-record 114.81",
        body="Ilia Malinin\u2019s NHK Trophy short program beat Nathan Chen\u2019s "
             "113.97 from the 2022 Olympics; his technical mark was 68.40.",
        why="First man past 114 points",
        src="ISU \u00b7 Reuters \u00b7 US Figure Skating", tier="OFFICIAL",
        lon=139.7, lat=35.7,
    ),
    dict(
        num=11, region="W.EUROPE", place="PARIS", field="ECONOMY", illo="chart_down",
        headline="Revised figures put France in recession",
        body="INSEE cut its third-quarter reading to \u22120.2%, a second straight "
             "quarterly fall \u2014 the technical definition of recession.",
        why="Two quarterly falls in a row",
        src="INSEE \u00b7 Reuters", tier="OFFICIAL",
        lon=2.35, lat=48.85,
    ),
]

# ---------------------------------------------------------------- briefs
BRIEFS = [
    dict(num=13, region="N.AMERICA", place="Ottawa", field="RIGHTS",
         text="Canada\u2019s top court largely upholds Quebec\u2019s Bill 21, striking "
              "the part binding English-Montreal school-board teachers.",
         src="SCC \u00b7 BBC", tier="OFFICIAL", lon=-75.7, lat=45.4),
    dict(num=14, region="N.AMERICA", place="Mexico City", field="DIPLOMACY",
         text="Sheinbaum\u2019s government files a complaint with the US embassy over "
              "the DEA\u2019s new tip line on traffickers and corrupt officials.",
         src="Reuters \u00b7 AP", tier="OFFICIAL", lon=-99.1, lat=19.4),
    dict(num=15, region="W.EUROPE", place="Madrid", field="ELECTION",
         text="S\u00e1nchez closes Spain\u2019s campaign defying polls that give the "
              "PP\u2013Vox bloc a majority shot; the general election is Sunday.",
         src="Reuters \u00b7 EFE", tier="CONFIRMED", lon=-3.7, lat=40.4),
    dict(num=16, region="GLOBAL", place="Geneva", field="HUNGER",
         text="FAO\u2013WFP flag 16 hunger hotspots through May 2027; famine is a risk "
              "in 13 Sudan areas as El Ni\u00f1o adds new ones.",
         src="FAO\u2013WFP \u00b7 Reuters", tier="OFFICIAL", lon=6.15, lat=46.2),
    dict(num=17, region="W.EUROPE", place="El Hierro", field="MIGRATION",
         text="Eight are found dead on a drifting boat carrying about 100; "
              "Spain\u2019s sea-rescue service brings 90 people ashore.",
         src="EFE \u00b7 Al Jazeera", tier="CONFIRMED", lon=-18.0, lat=27.7),
    dict(num=18, region="E.EUROPE", place="Vladivostok", field="DEFENCE",
         text="Putin commissions Perm, the first submarine armed with Zircon "
              "hypersonic missiles; five more nuclear boats are due by 2030.",
         src="Kremlin \u00b7 Al Jazeera", tier="OFFICIAL", lon=131.9, lat=43.1),
    dict(num=19, region="E.EUROPE", place="Moscow", field="WAR",
         text="Russia says 462 Ukrainian drones flew toward the capital "
              "region from Friday evening and briefly shut its airports.",
         src="Defence Ministry \u00b7 RIA", tier="REPORTED", lon=37.6, lat=55.75),
    dict(num=20, region="N.AMERICA", place="San Francisco", field="TECH",
         text="OpenAI countersues Apple, saying it pressured hardware suppliers "
              "and set up departing staff to be accused of theft.",
         src="Reuters \u00b7 CBS", tier="CONFIRMED", lon=-122.4, lat=37.8),
    dict(num=21, region="E.ASIA", place="Tokyo", field="MARKETS",
         text="The Nikkei rebounds 2.1% to 58,711 as the week\u2019s chip-led "
              "selloff cools; Kospi and the ASX also close higher.",
         src="Reuters \u00b7 CNBC", tier="CONFIRMED", lon=139.7, lat=35.7),
    dict(num=22, region="N.AMERICA", place="New York", field="MARKETS",
         text="The S&P 500 rises 1.6% to 7,297.49 in the half-day Black "
              "Friday session and the Dow caps its best week since 2022.",
         src="WSJ \u00b7 Reuters", tier="CONFIRMED", lon=-74.0, lat=40.7),
    dict(num=23, region="SE.ASIA", place="Bogor", field="DISASTER",
         text="Indonesia calls off the search for 14 missing at the flooded "
              "illegal gold mine in West Java; the toll stands at 13.",
         src="AFP", tier="REPORTED", lon=106.8, lat=-6.6),
    dict(num=24, region="AFRICA", place="Kordofan", field="WAR",
         text="RSF raids across Sudan\u2019s Kordofan region kill 14 people "
              "this week, a monitoring group reports.",
         src="MEMO", tier="REPORTED", lon=29.9, lat=12.0),
    dict(num=25, region="AFRICA", place="Lubero", field="CONFLICT",
         text="Uganda says its troops will leave the east of DR Congo "
              "after their deployment around Lubero.",
         src="UPDF \u00b7 Nile Post", tier="REPORTED", lon=29.4, lat=0.35),
    dict(num=26, region="MID.EAST", place="Taiz", field="WAR",
         text="Houthis say a Saudi-led strike killed 11 people in Taiz; "
              "the coalition has not commented.",
         src="Houthi media", tier="CLAIM", lon=44.0, lat=13.6),
    dict(num=27, region="MID.EAST", place="Jerusalem", field="POLITICS",
         text="Eisenkot says coalition talks with Likud have stalled over "
              "portfolios ahead of the Knesset deadline.",
         src="Times of Israel", tier="REPORTED", lon=35.2, lat=31.8),
    dict(num=28, region="E.ASIA", place="Taipei", field="POLITICS",
         text="On the eve of Saturday\u2019s local votes, Taiwan\u2019s ministry "
              "logs 30 Chinese aircraft near its air zone.",
         src="MND", tier="OFFICIAL", lon=121.5, lat=25.0),
    dict(num=29, region="E.ASIA", place="Beijing", field="ECONOMY",
         text="Industrial profits rise 2.0% in the year to October, the "
              "statistics bureau says.",
         src="NBS", tier="OFFICIAL", lon=116.4, lat=39.9),
    dict(num=30, region="E.ASIA", place="Tokyo", field="ECONOMY",
         text="Tokyo\u2019s core CPI hits 2.9% in November, keeping rate-rise "
              "bets alive.",
         src="Statistics Bureau \u00b7 Reuters", tier="CONFIRMED", lon=139.7, lat=35.7),
    dict(num=31, region="N.AMERICA", place="Dallas", field="WEATHER",
         text="Storms delay and cancel flights across the central US on one "
              "of the year\u2019s busiest travel days.",
         src="NBC", tier="REPORTED", lon=-96.8, lat=32.8),
    dict(num=32, region="E.ASIA", place="Hong Kong", field="MARKETS",
         text="The Hang Seng adds 2% as Beijing\u2019s vow lifts Asian "
              "shares from a bruising month.",
         src="SCMP \u00b7 Bloomberg", tier="CONFIRMED", lon=114.2, lat=22.3),
]

# ---------------------------------------------------------------- extras
KPI = [
    ("4.2%",   "CSI 300, best day since Oct 2024"),
    ("155",    "drones fired at Ukraine"),
    ("\u20ac556bn", "Germany\u2019s 2027 budget"),
    ("65/130", "coalition seats, 66 needed"),
    ("16",     "hunger hotspots, up from 13"),
    ("114.81", "Malinin\u2019s SP world record"),
]

UTC_ITEMS = [
    "01:00 NZ final count",
    "07:00 Shanghai CSI 300 +4.2%",
    "07:45 INSEE cuts Q3 to \u22120.2%",
    "morning DWP sites go dark",
    "midday Bundestag passes \u20ac556bn",
    "18:00 Wall St early close",
]

SUBDECK = ("US says it disabled a blockade runner \u00b7 Beijing\u2019s pledge "
           "lifts Chinese shares \u00b7 NZ\u2019s coalition falls a seat short \u00b7 "
           "France slides into recession")

DATE_CHECK_LEFT = [
    "Kuwait drone debris killed 2 Italians Thu 26",
    "Thanksgiving storm blacked out 900,000 US homes Thu 26",
    "EU budget summit ended with no deal Thu 26",
    "Bank of Korea hiked rates to 3.25% Thu 26",
    "DR Congo Ebola toll reached 12,021 Thu 26",
    "Macy\u2019s parade delayed Wed 25 \u00b7 US PCE 3.8% Wed 25",
]
DATE_CHECK_NOTYET = [
    "Taiwan\u2019s local elections Sat 28",
    "Victoria\u2019s state election Sat 28",
    "Spain\u2019s general election Sun 29",
    "El Hierro toll was revised to 14 on Sat 28",
    "Russia\u2019s 1,246-drone claim came overnight into Sat 28",
]

FOOTER_NOTE = ("All 31 stories happened or were first reported on Friday "
               "27 November 2026, UTC. Drawn scenes, not photos.")

def all_stories():
    return LEADS + CARDS + BRIEFS

def region_tally():
    tally = {label: 0 for label, _ in REGIONS}
    for s in all_stories():
        tally[s["region"]] += 1
    return tally

def field_count():
    return len({s["field"] for s in all_stories()})
