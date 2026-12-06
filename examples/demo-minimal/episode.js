// Self-contained 10-second runnable demo (CC0 bundled assets) -- Telemetry Split-Doc V1.1
export const EPISODE = {
  "title": "Demo_Minimal_Telemetry_Reel",
  "width": 1080,
  "height": 1920,
  "fps": 30,
  "duration": 10.0,
  "audioFile": "assets/narration_10s.mp3",
  "totalParts": 2,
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
      "end": 3.5,
      "layout": "cold_open_full",
      "part": 0,
      "eyebrow": "SPACE INSIGHT ORG - DEMO",
      "headline": [
        "RENDERED IN CODE.",
        "READY IN FIVE MINUTES."
      ],
      "headlineAccentLine": 1,
      "z2": {
        "type": "video",
        "src": "assets/ascent_clip.mp4",
        "clipStart": 0.0,
        "badgeType": "film",
        "badgeSource": "DEMO CLIP",
        "badgeDesc": "PROCEDURAL ASCENT (CC0)"
      },
      "sfx": "woosh"
    },
    {
      "id": "part_1_orbit",
      "start": 3.5,
      "end": 7.0,
      "layout": "standard",
      "splitY": 1055,
      "part": 1,
      "eyebrow": "PART 1 OF 2",
      "headline": [
        "ORBITAL VELOCITY"
      ],
      "z2": {
        "type": "image",
        "src": "assets/orbital_hero.png",
        "pos": "50% 45%",
        "kenBurns": [
          1.0,
          1.06
        ],
        "badgeType": "nasa",
        "badgeSource": "DEMO STILL",
        "badgeDesc": "LOW EARTH ORBIT (CC0)"
      },
      "z3": {
        "category": "LIVE TELEMETRY",
        "viz": "odometer_stamp",
        "sub": "TARGET INSERTION SPEED",
        "targetNumber": 28000,
        "unit": "KM PER HOUR",
        "lockAt": 0.55,
        "stampText": "ORBIT LOCKED",
        "stampColor": "#22C55E",
        "stampRevealAt": 0.72
      },
      "z4": {
        "type": "video",
        "src": "assets/ascent_clip.mp4",
        "clipStart": 1.0,
        "badgeType": "onboard",
        "badgeSource": "ONBOARD",
        "badgeDesc": "ASCENT TRACKER"
      },
      "sfx": "chapter"
    },
    {
      "id": "outro_verdict",
      "start": 7.0,
      "end": 10.0,
      "layout": "standard",
      "splitY": 1055,
      "part": 0,
      "eyebrow": "TELEMETRY SPLIT-DOC V1.1",
      "headline": [
        "SHIP FAST."
      ],
      "z2_split": {
        "left": {
          "type": "video",
          "src": "assets/ascent_clip.mp4",
          "clipStart": 0.5,
          "badgeType": "film",
          "badgeSource": "ASCENT",
          "badgeDesc": "CLIP"
        },
        "right": {
          "type": "image",
          "src": "assets/orbital_hero.png",
          "pos": "50% 45%",
          "badgeType": "nasa",
          "badgeSource": "ORBIT",
          "badgeDesc": "STILL"
        }
      },
      "z3": {
        "category": "DUAL ENGINE",
        "viz": "binary_verdict",
        "leftTitle": "PLAYWRIGHT",
        "leftYear": "LOCAL - H.264",
        "leftLines": [
          "BROADCAST 30/60 FPS",
          "WITH UI SFX."
        ],
        "rightTitle": "PYTHON",
        "rightYear": "SANDBOX READY",
        "rightLines": [
          "ZERO NODE OR",
          "FFMPEG REQUIRED."
        ],
        "flipAt": 0.5
      },
      "z4": {
        "type": "image",
        "src": "assets/orbital_hero.png",
        "pos": "50% 60%",
        "badgeType": "nasa",
        "badgeSource": "SPACE INSIGHT",
        "badgeDesc": "DEMO COMPLETE"
      },
      "sfx": "ping"
    }
  ]
};
