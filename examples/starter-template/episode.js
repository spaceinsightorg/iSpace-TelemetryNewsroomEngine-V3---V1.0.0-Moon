// Blank Annotated Starter Template — Copy to films/<your-topic>/episode.js
// Run `python3 core/scripts/analyze_audio.py films/<your-topic>/assets/voiceover.mp3` first to lock timestamps.

export const EPISODE = {
  title: "My_Topic_Documentary_Reel",
  width: 1080,
  height: 1920,
  fps: 30,
  duration: 60.0, // Replace with exact measured MP3 duration
  audioFile: "assets/voiceover.mp3",
  totalParts: 4,

  theme: {
    bg: "#080D15",
    grid: "#10171F",
    divider: "#1E293B",
    orange: "#F8581B",
    red: "#EF4444",
    green: "#22C55E",
    blue: "#38BDF8",
    amber: "#F59E0B",
    white: "#FFFFFF",
    muted: "#8B95A5",
    slate: "#94A3B8"
  },

  scenes: [
    // 1. Cold Open — Grid Break: Full-Bleed Primary Media
    {
      id: "cold_open",
      start: 0.0,
      end: 10.0,
      layout: "hook_full",
      part: 0,
      eyebrow: "AGENCY · MISSION · YEAR",
      headline: ["FIRST LINE OF HOOK", "ORANGE SECOND LINE."],
      headlineAccentLine: 1,
      z2: {
        type: "video",
        src: "assets/hero_clip.mp4",
        clipStart: 0.0,
        badgeType: "nasa",
        badgeSource: "SOURCE",
        badgeDesc: "HERO CLIP DESCRIPTION"
      },
      z4: {
        type: "image",
        src: "assets/context_photo.jpg",
        pos: "50% 25%",
        kenBurns: [1.0, 1.05],
        badgeType: "nasa",
        badgeSource: "PHOTO",
        badgeDesc: "CONTEXT DESCRIPTION"
      },
      sfx: "woosh"
    },

    // 2. Part 1 — Standard 4-Zone Telemetry
    {
      id: "part_1",
      start: 10.0,
      end: 25.0,
      layout: "standard",
      part: 1,
      eyebrow: "PART 1 OF 4",
      headline: ["THE SETUP"],
      z2: {
        type: "image",
        src: "assets/shot_01.jpg",
        pos: "50% 30%",
        kenBurns: [1.0, 1.07],
        badgeType: "archive",
        badgeSource: "ARCHIVE",
        badgeDesc: "ARCHIVAL SHOT · YEAR"
      },
      z3: {
        category: "KEY METRIC",
        viz: "odometer_stamp",
        sub: "SUBTITLE / SUBJECT",
        targetNumber: 125000,
        unit: "MILES FROM EARTH",
        lockAt: 0.55,
        stampText: "CRITICAL RECORD",
        stampColor: "#EF4444",
        stampRevealAt: 0.72
      },
      z4: {
        type: "image",
        src: "assets/shot_02.jpg",
        pos: "50% 50%",
        badgeType: "nasa",
        badgeSource: "PHOTO",
        badgeDesc: "SECONDARY PERSPECTIVE"
      },
      sfx: "chapter"
    },

    // 3. Part 2 & 3 — Add more scenes using any of the 16 modules in references/MOTION_MODULES.md
    {
      id: "part_2_crisis",
      start: 25.0,
      end: 48.0,
      layout: "double_deck",
      part: 2,
      eyebrow: "PART 2 OF 4",
      headline: ["THE CRISIS"],
      headlineAccentLine: 0,
      z2_deck: {
        category: "SUBSYSTEM TELEMETRY",
        viz: "survival_gauges",
        gauges: [
          { label: "POWER",       startVal: 100, endVal: 15, unit: "%", color: "#EF4444", startAt: 0.05 },
          { label: "PROPELLANT",  startVal: 100, endVal: 8,  unit: "%", color: "#F59E0B", startAt: 0.20 },
          { label: "SIGNAL LOCK", startVal: 100, endVal: 0,  unit: "%", color: "#38BDF8", startAt: 0.35 }
        ]
      },
      z3: {
        category: "ALTITUDE PROFILE",
        viz: "altitude_scale",
        checkpoints: [
          { alt: "600 KM", label: "INITIAL ORBIT", color: "#38BDF8" },
          { alt: "345 KM", label: "DECAY THRESHOLD", color: "#F59E0B" },
          { alt: "275 KM", label: "RE-ENTRY", color: "#EF4444" }
        ],
        horizonLabel: "ATMOSPHERIC INTERFACE"
      },
      z4: {
        type: "image",
        src: "assets/shot_02.jpg",
        pos: "50% 50%",
        badgeType: "archive",
        badgeSource: "ARCHIVE",
        badgeDesc: "CONTROL ROOM"
      },
      sfx: "alert"
    },

    // 4. Closing Split Verdict
    {
      id: "outro_verdict",
      start: 48.0,
      end: 60.0,
      layout: "standard",
      part: 0,
      eyebrow: "THEN · NOW",
      headline: ["THE VERDICT."],
      z2: {
        type: "image",
        src: "assets/shot_01.jpg",
        pos: "50% 40%",
        badgeType: "nasa",
        badgeSource: "PHOTO",
        badgeDesc: "CLOSING HERO"
      },
      z3: {
        category: "THE VERDICT",
        viz: "binary_verdict",
        leftTitle: "OPTION A",
        leftYear: "THEN",
        leftLines: ["FIRST CONTRAST", "STATEMENT."],
        rightTitle: "OPTION B",
        rightYear: "NOW",
        rightLines: ["SECOND CONTRAST", "STATEMENT."],
        flipAt: 0.52
      },
      z4: {
        type: "image",
        src: "assets/context_photo.jpg",
        pos: "50% 40%",
        badgeType: "archive",
        badgeSource: "ARCHIVE",
        badgeDesc: "HISTORICAL PARALLEL"
      },
      sfx: "ping"
    }
  ]
};
