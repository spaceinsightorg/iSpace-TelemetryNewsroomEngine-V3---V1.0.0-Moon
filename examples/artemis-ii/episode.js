// Reference Episode: Artemis II - The 56-Year Record (178.13s exact audio sync)
export const EPISODE = {
  "title": "Artemis_II_Apollo_13_Record_Reel",
  "width": 1080,
  "height": 1920,
  "fps": 30,
  "duration": 178.13,
  "audioFile": "assets/ElevenLabs_2026-11-30T22_45_11_Jacob L. - Authentic UGC & Social Media_eleven_v3.mp3",
  "totalParts": 6,
  "theme": {
    "bg": "#080D15",
    "grid": "#10171F",
    "divider": "#1E293B",
    "orange": "#F8581B",
    "red": "#EF4444",
    "green": "#22C55E",
    "blue": "#38BDF8",
    "amber": "#F59E0B",
    "white": "#FFFFFF",
    "muted": "#8B95A5",
    "slate": "#94A3B8"
  },
  "scenes": [
    {
      "id": "cold_open",
      "start": 0.0,
      "end": 11.53,
      "layout": "hook_full",
      "part": 0,
      "eyebrow": "NASA · ARTEMIS II · APRIL 2026",
      "headline": [
        "THE VOICE THAT WOKE THEM",
        "WAS ALREADY GONE."
      ],
      "headlineAccentLine": 1,
      "z2": {
        "type": "video",
        "src": "assets/Artemis-II-Launches-SnapYT.App.mp4",
        "clipStart": 100.0,
        "badgeType": "nasa",
        "badgeSource": "NASA ANIMATION",
        "badgeDesc": "ORION LUNAR FLYBY"
      },
      "z4": {
        "type": "image",
        "src": "assets/Artemis_2_Crew_Portrait.jpg",
        "pos": "50% 22%",
        "kenBurns": [
          1.0,
          1.04
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA PHOTO",
        "badgeDesc": "ARTEMIS II CREW"
      },
      "sfx": "woosh"
    },
    {
      "id": "p1_crew",
      "start": 11.53,
      "end": 32.65,
      "layout": "standard",
      "part": 1,
      "eyebrow": "PART 1 OF 6",
      "headline": [
        "THE WAKE-UP"
      ],
      "z2": {
        "type": "video",
        "src": "assets/Artemis-II-Launches-SnapYT.App.mp4",
        "clipStart": 48.0,
        "badgeType": "nasa",
        "badgeSource": "NASA",
        "badgeDesc": "ARTEMIS II · FLIGHT DAY 6"
      },
      "z3": {
        "category": "MISSION MANIFEST",
        "viz": "crew_roster",
        "dateLabel": "APRIL 6, 2026 · DAY 6 OF ARTEMIS II",
        "vessel": "ORION CAPSULE “INTEGRITY”",
        "crew": [
          {
            "name": "REID WISEMAN",
            "role": "COMMANDER · NASA",
            "revealAt": 0.59
          },
          {
            "name": "VICTOR GLOVER",
            "role": "PILOT · NASA",
            "revealAt": 0.65
          },
          {
            "name": "CHRISTINA KOCH",
            "role": "SPECIALIST · NASA",
            "revealAt": 0.71
          },
          {
            "name": "JEREMY HANSEN",
            "role": "SPECIALIST · CSA",
            "revealAt": 0.77
          }
        ],
        "alertBanner": "HOUSTON MISSION CONTROL · PLAYING WAKE-UP CALL...",
        "alertAt": 0.84
      },
      "z4": {
        "type": "image",
        "src": "assets/The_Artemis_II_crew_completing_Post_Insertion_and_Deorbit_Preparation_training_(jsc2025e004086).jpg",
        "pos": "50% 45%",
        "kenBurns": [
          1.0,
          1.05
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA",
        "badgeDesc": "INSIDE ORION INTEGRITY"
      },
      "sfx": "chapter"
    },
    {
      "id": "p1_lovell",
      "start": 32.65,
      "end": 52.43,
      "layout": "standard",
      "part": 1,
      "eyebrow": "PART 1 OF 6",
      "headline": [
        "THE WAKE-UP"
      ],
      "z2": {
        "type": "image",
        "src": "assets/S70-34268~large.jpg",
        "pos": "50% 24%",
        "kenBurns": [
          1.02,
          1.09
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "JIM LOVELL · APOLLO 13 (1970)"
      },
      "z3": {
        "category": "WAKE-UP TRANSMISSION",
        "viz": "quote_timeline",
        "preTitle": "JIM LOVELL",
        "preSub": "COMMANDER · APOLLO 13",
        "quoteLines": [
          "“WELCOME TO MY",
          "OLD NEIGHBORHOOD.”"
        ],
        "attrib": "— JIM LOVELL, APOLLO 13 COMMANDER (1928–2025)",
        "quoteRevealAt": 0.5,
        "startYear": "1970",
        "endYear": "2026",
        "spanLabel": "56 YEARS UNBROKEN",
        "timelineRevealAt": 0.64
      },
      "z4": {
        "type": "image",
        "src": "assets/baf3eb4fcb53b4de31c7ab7854f39576.jpg.webp",
        "pos": "50% 26%",
        "kenBurns": [
          1.0,
          1.05
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA",
        "badgeDesc": "ARTEMIS II AT APOLLO 11 CAPSULE"
      },
      "sfx": "ping"
    },
    {
      "id": "p2_accident",
      "start": 52.43,
      "end": 65.83,
      "layout": "standard",
      "part": 2,
      "eyebrow": "PART 2 OF 6",
      "headline": [
        "THE ACCIDENT"
      ],
      "headlineAccentLine": 0,
      "z2": {
        "type": "image",
        "src": "assets/Apollo_13_Service_Module_(lossless_crop) (1).jpg",
        "pos": "50% 42%",
        "kenBurns": [
          1.0,
          1.08
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "APOLLO 13 SERVICE MODULE · 1970"
      },
      "z3": {
        "category": "FAILURE ANALYSIS",
        "viz": "crossed_failure",
        "icon": "lander",
        "eyebrowRed": "DAY 2 · 200,000 MILES FROM EARTH",
        "headlineLines": [
          "OXYGEN TANK #2",
          "RUPTURED"
        ],
        "sub": "MISSION ABORTED · LUNAR LANDING GONE",
        "stamp": "NO LANDING",
        "strikeAt": 0.83
      },
      "z4": {
        "type": "image",
        "src": "assets/1970_Mission_Control_Apollo_13.jpg",
        "pos": "50% 35%",
        "kenBurns": [
          1.0,
          1.05
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "HOUSTON MISSION CONTROL · 1970"
      },
      "sfx": "alert"
    },
    {
      "id": "p2_survival",
      "start": 65.83,
      "end": 80.21,
      "layout": "double_deck",
      "part": 2,
      "eyebrow": "PART 2 OF 6",
      "headline": [
        "THE ACCIDENT"
      ],
      "headlineAccentLine": 0,
      "z2_deck": {
        "category": "CABIN TELEMETRY · AQUARIUS LIFEBOAT",
        "viz": "survival_gauges",
        "gauges": [
          {
            "label": "ELECTRICAL POWER",
            "startVal": 100,
            "endVal": 12,
            "unit": "%",
            "color": "#EF4444",
            "startAt": 0.02
          },
          {
            "label": "POTABLE WATER",
            "startVal": 100,
            "endVal": 18,
            "unit": "%",
            "color": "#38BDF8",
            "startAt": 0.14
          },
          {
            "label": "CABIN TEMPERATURE",
            "startVal": 72,
            "endVal": 38,
            "unit": "°F",
            "color": "#F59E0B",
            "startAt": 0.28
          }
        ]
      },
      "z3": {
        "category": "EMERGENCY TRAJECTORY",
        "viz": "free_return_arc",
        "labelTop": "THE ONLY WAY HOME WAS FORWARD",
        "labelBottom": "LUNAR GRAVITY SLINGSHOT · FREE-RETURN ARC",
        "startAt": 0.46
      },
      "z4": {
        "type": "image",
        "src": "assets/Apollo_13_Hasselblad_image_from_film_magazine_62-JJ_(cropped).jpg",
        "pos": "50% 35%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "FREEZING CABIN · APOLLO 13"
      },
      "sfx": "alert"
    },
    {
      "id": "p3_record1970",
      "start": 80.21,
      "end": 94.59,
      "layout": "standard",
      "part": 3,
      "eyebrow": "PART 3 OF 6",
      "headline": [
        "248,655 MILES"
      ],
      "z2": {
        "type": "image",
        "src": "assets/apollo_13_lunar_module.jpg",
        "pos": "50% 45%",
        "kenBurns": [
          1.0,
          1.07
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "LUNAR MODULE AQUARIUS · 1970"
      },
      "z3": {
        "category": "FARTHEST HUMANS IN HISTORY",
        "viz": "odometer_stamp",
        "sub": "LOVELL · HAISE · SWIGERT",
        "targetNumber": 248655,
        "unit": "MILES FROM EARTH",
        "lockAt": 0.56,
        "stampText": "BORN OUT OF FAILURE",
        "stampColor": "#EF4444",
        "stampRevealAt": 0.75
      },
      "z4": {
        "type": "image",
        "src": "assets/Apollo13_apparatus.jpg",
        "pos": "50% 30%",
        "kenBurns": [
          1.0,
          1.05
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "IMPROVISED CO2 SCRUBBER"
      },
      "sfx": "ping"
    },
    {
      "id": "p3_wait",
      "start": 94.59,
      "end": 103.28,
      "layout": "standard",
      "part": 3,
      "eyebrow": "PART 3 OF 6",
      "headline": [
        "248,655 MILES"
      ],
      "z2": {
        "type": "image",
        "src": "assets/S70-34852~large.jpg",
        "pos": "50% 52%",
        "kenBurns": [
          1.06,
          1.0
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "SATURN V · APRIL 11, 1970"
      },
      "z3": {
        "category": "DEEP SPACE HIATUS",
        "viz": "gap_bar",
        "years": 56,
        "unit": "YEARS",
        "leftLabel": "1970 · APOLLO 13",
        "rightLabel": "2026 · ARTEMIS II",
        "caption": "NOBODY FLEW THAT FAR AGAIN."
      },
      "z4": {
        "type": "image",
        "src": "assets/Mission_Control_Celebrates_-_GPN-2000-001313.jpg",
        "pos": "50% 35%",
        "kenBurns": [
          1.0,
          1.05
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "SAFE RETURN · APRIL 17, 1970"
      },
      "sfx": "click"
    },
    {
      "id": "p4_broken",
      "start": 103.28,
      "end": 121.89,
      "layout": "standard",
      "part": 4,
      "eyebrow": "PART 4 OF 6",
      "headline": [
        "THE NEW RECORD"
      ],
      "headlineAccentLine": 0,
      "z2": {
        "type": "video",
        "src": "assets/2-wyjVWAYO81_SD2.mp4",
        "clipStart": 29.0,
        "badgeType": "nasa",
        "badgeSource": "NASA TRACKING",
        "badgeDesc": "ARTEMIS II ASCENT & TELEMETRY"
      },
      "z3": {
        "category": "DISTANCE COMPARISON",
        "viz": "record_surpass",
        "oldLabel": "APOLLO 13 (1970) — 248,655 MI",
        "newLabel": "ARTEMIS II (2026) — NEW RECORD",
        "oldVal": 248655,
        "newVal": 252756,
        "unit": "MI",
        "deltaLabel": "+4,111 MILES PAST APOLLO 13",
        "deltaAt": 0.58,
        "secondaryLabel": "4,067 MI ABOVE LUNAR SURFACE",
        "secondaryAt": 0.74
      },
      "z4": {
        "type": "image",
        "src": "assets/Earth_From_the_Perspective_of_Artemis_II.jpg",
        "pos": "50% 50%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA PHOTO",
        "badgeDesc": "EARTH FROM ORION · ARTEMIS II"
      },
      "sfx": "chapter"
    },
    {
      "id": "p5_blackout",
      "start": 121.89,
      "end": 136.74,
      "layout": "standard",
      "part": 5,
      "eyebrow": "PART 5 OF 6",
      "headline": [
        "THE FAR SIDE"
      ],
      "z2": {
        "type": "image",
        "src": "assets/Mare_Moscoviense_AS13-60-8648.jpg",
        "pos": "50% 50%",
        "kenBurns": [
          1.0,
          1.08
        ],
        "badgeType": "archive",
        "badgeSource": "NASA PHOTO",
        "badgeDesc": "LUNAR FAR SIDE · MARE MOSCOVIENSE"
      },
      "z3": {
        "category": "RADIO TELEMETRY",
        "viz": "signal_loss",
        "minutes": 40,
        "unit": "MINUTES",
        "flatAt": 0.18,
        "reconnectAt": 0.79,
        "statusLoss": "LOSS OF SIGNAL · BEHIND THE MOON",
        "subLoss": "NO VOICE FROM EARTH. NO HELP.",
        "statusGain": "SIGNAL ACQUIRED · CREW TRANSMISSION",
        "subGain": "THE CREW HAD SOMETHING TO REPORT."
      },
      "z4": {
        "type": "video",
        "src": "assets/Artemis-II-Launches-SnapYT.App.mp4",
        "clipStart": 126.0,
        "badgeType": "nasa",
        "badgeSource": "NASA",
        "badgeDesc": "ORION SOLAR ARRAY CAMERA"
      },
      "sfx": "alert"
    },
    {
      "id": "p5_carol",
      "start": 136.74,
      "end": 159.73,
      "layout": "standard",
      "part": 5,
      "eyebrow": "PART 5 OF 6",
      "headline": [
        "THE FAR SIDE"
      ],
      "z2": {
        "type": "image",
        "src": "assets/Mare_Moscoviense_AS13-60-8648.jpg",
        "pos": "42% 45%",
        "kenBurns": [
          1.08,
          1.18
        ],
        "badgeType": "nasa",
        "badgeSource": "LUNAR FAR SIDE",
        "badgeDesc": "250,000 MILES FROM EARTH"
      },
      "z3": {
        "category": "CREW REPORT · REID WISEMAN",
        "viz": "viewfinder_tribute",
        "labelTop": "NEW LUNAR CRATER NAMED",
        "preLabel": "40 MINUTES OF SILENCE",
        "heroText": "CAROL",
        "heroRevealAt": 0.38,
        "sub1": "FOR HIS WIFE · PASSED AWAY IN 2020",
        "sub2": "WHERE NO WIND WILL EVER WEAR IT AWAY",
        "sub2RevealAt": 0.73
      },
      "z4": {
        "type": "image",
        "src": "assets/Earth_From_the_Perspective_of_Artemis_II.jpg",
        "pos": "50% 50%",
        "kenBurns": [
          1.04,
          1.1
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA PHOTO",
        "badgeDesc": "EARTH SEEN FROM ARTEMIS II"
      },
      "sfx": "ping"
    },
    {
      "id": "p6_challenge",
      "start": 159.73,
      "end": 169.43,
      "layout": "standard",
      "part": 6,
      "eyebrow": "PART 6 OF 6",
      "headline": [
        "THE CHALLENGE"
      ],
      "z2": {
        "type": "image",
        "src": "assets/55183645373-7d4537f635-o.jpg",
        "pos": "50% 42%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA PHOTO",
        "badgeDesc": "LAUNCH SPECTATORS · KENNEDY SPACE CENTER"
      },
      "z3": {
        "category": "CSA · JEREMY HANSEN",
        "viz": "quote_card",
        "line1": "“MAKE SURE THIS RECORD",
        "line2": "DOES NOT LIVE LONG.”",
        "accentRevealAt": 0.38,
        "attrib": "— JEREMY HANSEN · CHALLENGE TO THIS GENERATION & THE NEXT"
      },
      "z4": {
        "type": "image",
        "src": "assets/Artemis_II_Launch_(NHQ20260401_admin_0032).jpg",
        "pos": "50% 35%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA",
        "badgeDesc": "SLS LIFTOFF · APRIL 1, 2026"
      },
      "sfx": "chapter"
    },
    {
      "id": "outro_verdict",
      "start": 169.43,
      "end": 178.13,
      "layout": "standard",
      "part": 0,
      "eyebrow": "APOLLO 13 · ARTEMIS II",
      "headline": [
        "56 YEARS APART."
      ],
      "z2": {
        "type": "image",
        "src": "assets/Artemis_II_Recovery_(NHQ202604100018).jpg",
        "pos": "50% 45%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "nasa",
        "badgeSource": "NASA PHOTO",
        "badgeDesc": "ARTEMIS II SPLASHDOWN · 2026"
      },
      "z3": {
        "category": "THE VERDICT",
        "viz": "binary_verdict",
        "leftTitle": "APOLLO 13",
        "leftYear": "1970 · 56 YRS",
        "leftLines": [
          "BECAUSE SOMETHING",
          "WENT WRONG."
        ],
        "rightTitle": "ARTEMIS II",
        "rightYear": "2026 · NEW RECORD",
        "rightLines": [
          "BECAUSE EVERYTHING",
          "WENT RIGHT."
        ],
        "flipAt": 0.56
      },
      "z4": {
        "type": "image",
        "src": "assets/S70-35638~large.jpg",
        "pos": "50% 22%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "archive",
        "badgeSource": "NASA ARCHIVE",
        "badgeDesc": "APOLLO 13 SPLASHDOWN · 1970"
      },
      "sfx": "ping"
    }
  ]
};
