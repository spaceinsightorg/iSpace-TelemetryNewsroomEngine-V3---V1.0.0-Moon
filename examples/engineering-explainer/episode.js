// Showcase: Investigative & Engineering Listicle (cold_open_full, z2_split, elastic splitY, 28 modules)
export const EPISODE = {
  "title": "Engineering_Explainer_Showcase",
  "width": 1080,
  "height": 1920,
  "fps": 30,
  "duration": 120.0,
  "audioFile": "assets/voiceover.mp3",
  "totalParts": 6,
  "theme": {
    "bg": "#080D15",
    "cardBg": "#0D1422",
    "grid": "#10171F",
    "divider": "#1E293B",
    "orange": "#FD591E",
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
      "end": 8.0,
      "layout": "cold_open_full",
      "part": 0,
      "eyebrow": "SPACEX - STARSHIP FLIGHT 15",
      "headline": [
        "ONE BLEW UP AT SEA.",
        "THE OTHER WAS CAUGHT."
      ],
      "headlineAccentLine": 1,
      "z2": {
        "type": "video",
        "src": "assets/hero_launch.mp4",
        "clipStart": 0.0,
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "FLIGHT 15 LIFTOFF"
      },
      "sfx": "woosh"
    },
    {
      "id": "split_checklist",
      "start": 8.0,
      "end": 18.0,
      "layout": "standard",
      "splitY": 962,
      "part": 0,
      "eyebrow": "TWO STAGES - ONE MISSION",
      "headline": [
        "HALF-SUCCESS?"
      ],
      "z2_split": {
        "left": {
          "type": "image",
          "src": "assets/booster_abort.jpg",
          "pos": "50% 45%",
          "badgeType": "film",
          "badgeSource": "BOOSTER 22",
          "badgeDesc": "ABORT"
        },
        "right": {
          "type": "image",
          "src": "assets/ship_catch.jpg",
          "pos": "50% 35%",
          "badgeType": "nasa",
          "badgeSource": "SHIP 42",
          "badgeDesc": "CAUGHT"
        }
      },
      "z3": {
        "category": "MISSION OUTCOME",
        "viz": "checklist_stamp",
        "items": [
          {
            "label": "BOOSTER 22",
            "status": "DESTROYED",
            "ok": false,
            "revealAt": 0.14
          },
          {
            "label": "SHIP 42",
            "status": "CAUGHT",
            "ok": true,
            "revealAt": 0.4
          }
        ],
        "boxText": "HEADLINES: \"HALF-SUCCESS\"",
        "boxRevealAt": 0.68
      },
      "z4": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 50%",
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "STARBASE PAD 2"
      },
      "sfx": "click"
    },
    {
      "id": "myth_reframe",
      "start": 18.0,
      "end": 26.0,
      "layout": "standard",
      "splitY": 1055,
      "part": 0,
      "eyebrow": "WHAT ACTUALLY HAPPENED",
      "headline": [
        "NOT AN ACCIDENT."
      ],
      "z2": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 40%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "PAD 2 TOWER ARMS"
      },
      "z3": {
        "category": "FLIGHT COMPUTER",
        "viz": "strikethrough_reframe",
        "struckText": "RANDOM?",
        "strikeAt": 0.22,
        "reframeLines": [
          "A DECISION MADE",
          "BY THE ROCKET ITSELF"
        ],
        "footerArrow": "SIX REASONS IT WORKED"
      },
      "z4": {
        "type": "image",
        "src": "assets/ship_catch.jpg",
        "pos": "50% 40%",
        "badgeType": "onboard",
        "badgeSource": "ONBOARD",
        "badgeDesc": "SHIP 42 TELEMETRY"
      },
      "sfx": "ping"
    },
    {
      "id": "six_roadmap",
      "start": 26.0,
      "end": 35.0,
      "layout": "standard",
      "splitY": 838,
      "part": 0,
      "eyebrow": "30X HARDER THAN A BOOSTER",
      "headline": [
        "6 REASONS WHY"
      ],
      "z2": {
        "type": "image",
        "src": "assets/ship_catch.jpg",
        "pos": "50% 35%",
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "ORBITAL RETURN"
      },
      "z3": {
        "category": "ROADMAP",
        "viz": "roadmap_grid",
        "items": [
          {
            "num": "1",
            "title": "SPEED SQUARED"
          },
          {
            "num": "2",
            "title": "NOT FRICTION"
          },
          {
            "num": "3",
            "title": "ENGINE MARGIN"
          },
          {
            "num": "4",
            "title": "THE FLIP"
          },
          {
            "num": "5",
            "title": "THE ORBITS"
          },
          {
            "num": "6",
            "title": "THE CATCH"
          }
        ],
        "highlightIndex": 3,
        "highlightAt": 0.48
      },
      "z4": {
        "type": "image",
        "src": "assets/booster_abort.jpg",
        "pos": "50% 50%",
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "BOOSTER VS SHIP"
      },
      "sfx": "chapter"
    },
    {
      "id": "p1_multiplier",
      "start": 35.0,
      "end": 44.0,
      "layout": "standard",
      "splitY": 1241,
      "part": 1,
      "eyebrow": "REASON 1 OF 6",
      "headline": [
        "SPEED, SQUARED"
      ],
      "z2_split": {
        "left": {
          "type": "image",
          "src": "assets/booster_abort.jpg",
          "pos": "50% 45%",
          "badgeType": "film",
          "badgeSource": "SUPER HEAVY",
          "badgeDesc": "6.5 MIN"
        },
        "right": {
          "type": "image",
          "src": "assets/ship_catch.jpg",
          "pos": "50% 45%",
          "badgeType": "onboard",
          "badgeSource": "SHIP 42",
          "badgeDesc": "ORBITAL"
        }
      },
      "z3": {
        "category": "KINETIC ENERGY",
        "viz": "multiplier_compare",
        "leftTitle": "BOOSTER 22",
        "leftSub": "6.5 MIN SUBORBITAL",
        "rightTitle": "SHIP 42",
        "rightSub": "22.5 H IN ORBIT",
        "multiplier": "~30x",
        "caption": "ENERGY TO SHED - PER KG"
      },
      "z4": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 50%",
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "STARBASE TEXAS"
      },
      "sfx": "chapter"
    },
    {
      "id": "p1_energy_grid",
      "start": 44.0,
      "end": 54.0,
      "layout": "standard",
      "splitY": 931,
      "part": 1,
      "eyebrow": "REASON 1 OF 6",
      "headline": [
        "SPEED, SQUARED"
      ],
      "z2": {
        "type": "image",
        "src": "assets/ship_catch.jpg",
        "pos": "50% 40%",
        "badgeType": "onboard",
        "badgeSource": "ONBOARD",
        "badgeDesc": "MACH 25 RE-ENTRY"
      },
      "z3": {
        "category": "ENERGY PER KILOGRAM",
        "viz": "energy_grid",
        "leftVal": "~1 MJ",
        "leftLabel": "BOOSTER",
        "rightVal": "~28 MJ",
        "rightLabel": "SHIP - ORBITAL RE-ENTRY",
        "cols": 7,
        "rows": 4,
        "caption": "DOUBLE THE SPEED = 4X THE ENERGY"
      },
      "z4": {
        "type": "image",
        "src": "assets/booster_abort.jpg",
        "pos": "50% 45%",
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "BOOSTER RETURN"
      },
      "sfx": "click"
    },
    {
      "id": "p2_thermal",
      "start": 54.0,
      "end": 64.0,
      "layout": "standard",
      "splitY": 1055,
      "part": 2,
      "eyebrow": "REASON 2 OF 6",
      "headline": [
        "NOT FRICTION"
      ],
      "headlineAccentLine": 0,
      "z2": {
        "type": "image",
        "src": "assets/heat_tiles.jpg",
        "pos": "50% 50%",
        "kenBurns": [
          1.0,
          1.08
        ],
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "18,000 HEXAGONAL TILES"
      },
      "z3": {
        "category": "SHOCK WAVE HEATING",
        "viz": "thermal_meter",
        "minVal": 0,
        "maxVal": 1600,
        "startVal": 1120,
        "endVal": 1420,
        "unit": "C",
        "label": "COMPRESSED PLASMA BOW SHOCK",
        "subLabel": "18,000 CERAMIC TILES ABSORB THE LOAD"
      },
      "z4": {
        "type": "image",
        "src": "assets/ship_catch.jpg",
        "pos": "50% 40%",
        "badgeType": "onboard",
        "badgeSource": "ONBOARD",
        "badgeDesc": "SHIP 42 FLAP VIEW"
      },
      "sfx": "alert"
    },
    {
      "id": "p3_engine_cluster",
      "start": 64.0,
      "end": 75.0,
      "layout": "standard",
      "splitY": 931,
      "part": 3,
      "eyebrow": "REASON 3 OF 6",
      "headline": [
        "32 OF 33 RELIT"
      ],
      "headlineAccentLine": 0,
      "z2": {
        "type": "image",
        "src": "assets/booster_abort.jpg",
        "pos": "50% 45%",
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "BOOSTER 22 BURN"
      },
      "z3": {
        "category": "RAPTOR ARRAY",
        "viz": "engine_cluster",
        "rings": [
          3,
          10,
          20
        ],
        "failedIndices": [
          28
        ],
        "headline": "32 / 33 RELIT",
        "sub": "1 OUTER ENGINE LOST - BURN SHORT",
        "gaugeLabel": "FUEL MARGIN",
        "gaugeStart": 64,
        "gaugeEnd": 11,
        "gaugeSub": "AUTO-ABORT DIVERTED OFFSHORE"
      },
      "z4": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 50%",
        "badgeType": "hypothetical",
        "badgeSource": "WHAT IF",
        "badgeDesc": "PROTECTING PAD 2 TOWER"
      },
      "sfx": "alert"
    },
    {
      "id": "p4_step_bars",
      "start": 75.0,
      "end": 85.0,
      "layout": "standard",
      "splitY": 1055,
      "part": 4,
      "eyebrow": "REASON 4 OF 6",
      "headline": [
        "THE RULE"
      ],
      "z2": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 45%",
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "AUTONOMOUS CATCH CHECK"
      },
      "z3": {
        "category": "CATCH COMMIT SEQUENCE",
        "viz": "step_bars",
        "steps": [
          {
            "label": "BURN",
            "sub": "IGNITION",
            "revealAt": 0.08
          },
          {
            "label": "13 ENG",
            "sub": "DECEL",
            "revealAt": 0.24
          },
          {
            "label": "HOVER",
            "sub": "ALIGN",
            "revealAt": 0.4
          },
          {
            "label": "CATCH",
            "sub": "ARMS LOCK",
            "revealAt": 0.56
          }
        ],
        "punchLines": [
          "NO MARGIN?",
          "NO CATCH. NO GAMBLE."
        ],
        "punchAt": 0.7
      },
      "z4": {
        "type": "image",
        "src": "assets/booster_abort.jpg",
        "pos": "50% 45%",
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "OFFSHORE SPLASHDOWN"
      },
      "sfx": "click"
    },
    {
      "id": "p5_orbit_and_stats",
      "start": 85.0,
      "end": 97.0,
      "layout": "standard",
      "splitY": 993,
      "part": 5,
      "eyebrow": "REASON 5 OF 6",
      "headline": [
        "22.5 HOURS LATER"
      ],
      "z2": {
        "type": "image",
        "src": "assets/ship_catch.jpg",
        "pos": "50% 40%",
        "badgeType": "onboard",
        "badgeSource": "ONBOARD",
        "badgeDesc": "14 ORBITS COMPLETE"
      },
      "z3": {
        "category": "ORBITAL TELEMETRY",
        "viz": "orbit_loop",
        "planetLabel": "EARTH",
        "metric1Label": "ORBITS COMPLETED",
        "metric1Start": 10,
        "metric1End": 14,
        "metric1Decimals": 0,
        "metric1Suffix": "",
        "metric2Label": "MISSION TIME",
        "metric2Start": 15.3,
        "metric2End": 22.5,
        "metric2Decimals": 1,
        "metric2Suffix": " H",
        "laps": 2.4
      },
      "z4": {
        "type": "image",
        "src": "assets/heat_tiles.jpg",
        "pos": "50% 50%",
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "RE-ENTRY PREP"
      },
      "sfx": "ping"
    },
    {
      "id": "p6_milestone_slab",
      "start": 97.0,
      "end": 108.0,
      "layout": "standard",
      "splitY": 1335,
      "part": 6,
      "eyebrow": "REASON 6 OF 6",
      "headline": [
        "THE CATCH"
      ],
      "z2": {
        "type": "image",
        "src": "assets/ship_catch.jpg",
        "pos": "50% 35%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "film",
        "badgeSource": "SPACEX",
        "badgeDesc": "SHIP 42 TOWER CATCH"
      },
      "z3": {
        "category": "MILESTONE",
        "viz": "orange_banner",
        "eyebrow": "HISTORY MADE",
        "lines": [
          "FIRST UPPER STAGE EVER",
          "CAUGHT RETURNING FROM ORBIT"
        ]
      },
      "z4": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 50%",
        "badgeType": "nasa",
        "badgeSource": "PHOTO",
        "badgeDesc": "PAD 2 CHOPSTICKS"
      },
      "sfx": "stamp"
    },
    {
      "id": "outro_triple_poll",
      "start": 108.0,
      "end": 120.0,
      "layout": "standard",
      "splitY": 993,
      "part": 0,
      "eyebrow": "YOUR TURN",
      "headline": [
        "THE HARDEST PART?"
      ],
      "z2_split": {
        "left": {
          "type": "image",
          "src": "assets/heat_tiles.jpg",
          "pos": "50% 50%",
          "badgeType": "nasa",
          "badgeSource": "HEAT SHIELD",
          "badgeDesc": "1,400 C"
        },
        "right": {
          "type": "image",
          "src": "assets/ship_catch.jpg",
          "pos": "50% 35%",
          "badgeType": "film",
          "badgeSource": "SHIP 42",
          "badgeDesc": "CATCH"
        }
      },
      "z3": {
        "badgeType": "poll",
        "badgeSource": "YOU",
        "category": "PICK ONE",
        "viz": "triple_poll",
        "columns": [
          {
            "num": "01",
            "title": "THE HEAT",
            "sub": "1,400 C PLASMA"
          },
          {
            "num": "02",
            "title": "THE FLIP",
            "sub": "90 DEG AT ZERO"
          },
          {
            "num": "03",
            "title": "THE AIM",
            "sub": "ORBIT TO ARMS"
          }
        ],
        "activateAt": [
          0.14,
          0.45,
          0.74
        ]
      },
      "z4": {
        "type": "image",
        "src": "assets/starbase_pad.jpg",
        "pos": "50% 50%",
        "badgeType": "nasa",
        "badgeSource": "COMMENT",
        "badgeDesc": "DROP YOUR PICK BELOW"
      },
      "sfx": "ping"
    }
  ]
};
