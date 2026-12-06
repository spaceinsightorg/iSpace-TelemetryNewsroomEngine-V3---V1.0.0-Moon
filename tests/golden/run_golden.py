#!/usr/bin/env python3
"""
Golden-frame perceptual-hash test suite covering all 28 Zone 3 motion modules (Act 3.2).
Renders each module at p=0.5, computes a 64-bit DCT pHash (pure NumPy + Pillow, zero extra deps),
and asserts Hamming distance <= MAX_HAMMING against tests/golden/hashes.json.

Usage:
  python3 tests/golden/run_golden.py --update   # Regenerate hashes.json
  python3 tests/golden/run_golden.py --verify   # Assert all 28 modules match golden hashes
"""
import argparse
import json
import math
import os
import sys
import tempfile
import numpy as np
from PIL import Image

REPO_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'core', 'scripts'))
import render_python  # noqa: E402

SCHEMA_PATH = os.path.join(REPO_ROOT, 'core', 'engine', 'episode.schema.json')
HASHES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hashes.json')
HERO_STILL = os.path.join(REPO_ROOT, 'examples', 'demo-minimal', 'assets', 'orbital_hero.png')
MAX_HAMMING = 4

# Precompute 32x32 1D DCT-II basis matrix (no scipy/imagehash required)
_N = 32
_DCT = np.array([
    [math.cos(math.pi * (2 * x + 1) * u / (2 * _N)) * (math.sqrt(1 / _N) if u == 0 else math.sqrt(2 / _N))
     for x in range(_N)]
    for u in range(_N)
], dtype=np.float64)


def compute_phash64(png_path: str) -> str:
    im = Image.open(png_path).convert('L').resize((32, 32), Image.LANCZOS)
    pixels = np.asarray(im, dtype=np.float64)
    dct2 = _DCT @ pixels @ _DCT.T
    low = dct2[:8, :8].flatten()
    med = np.median(low[1:])  # exclude DC term
    bits = ''.join('1' if v > med else '0' for v in low)
    return f"{int(bits, 2):016x}"


def hamming_hex(h1: str, h2: str) -> int:
    return bin(int(h1, 16) ^ int(h2, 16)).count('1')


def build_minimal_z3(viz_name: str) -> dict:
    samples = {
        'crew_roster': {'dateLabel': 'APRIL 6, 2026', 'vessel': 'ORION INTEGRITY', 'crew': [{'name': 'REID WISEMAN', 'role': 'CDR', 'revealAt': 0.1}, {'name': 'VICTOR GLOVER', 'role': 'PLT', 'revealAt': 0.2}]},
        'quote_timeline': {'quoteLines': ['"WELCOME BACK."'], 'attrib': '-- COMMANDER', 'quoteRevealAt': 0.0, 'startYear': '1970', 'endYear': '2026', 'spanLabel': '56 YEARS', 'timelineRevealAt': 0.2},
        'quote_card': {'line1': '"MAKE SURE THIS RECORD', 'line2': 'DOES NOT LIVE LONG."', 'attrib': '-- CREW'},
        'viewfinder_tribute': {'labelTop': 'CRATER NAMED', 'heroText': 'CAROL', 'heroRevealAt': 0.1, 'sub1': 'MEMORIAL', 'sub2': 'NO WIND', 'sub2RevealAt': 0.2},
        'orange_banner': {'eyebrow': 'MILESTONE', 'lines': ['FIRST UPPER STAGE', 'CAUGHT FROM ORBIT']},
        'strikethrough_reframe': {'struckText': 'RANDOM?', 'strikeAt': 0.1, 'reframeLines': ['ENGINEERED', 'DECISION'], 'footerArrow': 'DETAILS'},
        'binary_verdict': {'leftTitle': 'OLD', 'leftYear': '1970', 'leftLines': ['WENT WRONG'], 'rightTitle': 'NEW', 'rightYear': '2026', 'rightLines': ['WENT RIGHT'], 'flipAt': 0.4},
        'triple_poll': {'columns': [{'num': '01', 'title': 'HEAT', 'sub': '1400 C'}, {'num': '02', 'title': 'FLIP', 'sub': '90 DEG'}, {'num': '03', 'title': 'AIM', 'sub': 'TOWER'}], 'activateAt': [0.1, 0.4, 0.7]},
        'crossed_failure': {'icon': 'lander', 'eyebrowRed': 'DAY 2', 'headlineLines': ['TANK #2', 'RUPTURED'], 'sub': 'ABORTED', 'stamp': 'NO LANDING', 'strikeAt': 0.1},
        'survival_gauges': {'gauges': [{'label': 'POWER', 'startVal': 100, 'endVal': 12, 'unit': '%', 'color': '#EF4444'}, {'label': 'WATER', 'startVal': 100, 'endVal': 18, 'unit': '%', 'color': '#38BDF8'}]},
        'signal_loss': {'minutes': 40, 'flatAt': 0.2, 'reconnectAt': 0.8, 'statusLoss': 'LOSS OF SIGNAL', 'subLoss': 'NO CONTACT'},
        'free_return_arc': {'labelTop': 'ONLY WAY HOME', 'labelBottom': 'FREE-RETURN ARC', 'startAt': 0.05},
        'checklist_stamp': {'items': [{'label': 'BOOSTER', 'status': 'LOST', 'ok': False, 'revealAt': 0.1}, {'label': 'SHIP', 'status': 'CAUGHT', 'ok': True, 'revealAt': 0.2}], 'boxText': 'HALF-SUCCESS', 'boxRevealAt': 0.3},
        'proximity_fuel': {'leftCraft': 'LINK', 'rightCraft': 'SWIFT', 'distanceLabel': '~15 KM', 'fuelStart': 45, 'fuelEnd': 5, 'statusLabel': 'APPROACH'},
        'odometer_stamp': {'sub': 'DISTANCE', 'targetNumber': 248655, 'unit': 'MILES', 'lockAt': 0.3, 'stampText': 'FAILURE RECORD', 'stampRevealAt': 0.35},
        'gap_bar': {'years': 56, 'unit': 'YEARS', 'leftLabel': '1970', 'rightLabel': '2026', 'caption': 'HIATUS'},
        'record_surpass': {'oldLabel': 'OLD', 'newLabel': 'NEW', 'oldVal': 248655, 'newVal': 252756, 'unit': 'MI', 'deltaLabel': '+4,111 MI', 'deltaAt': 0.2, 'secondaryLabel': '4,067 MI ALT', 'secondaryAt': 0.3},
        'lifespan_bar': {'designVal': 2, 'actualVal': 22, 'unit': 'YRS', 'caption': '11X DESIGN LIFE'},
        'stat_triplet': {'stats': [{'value': 22.5, 'decimals': 1, 'label': 'HOURS', 'sub': 'ORBIT'}, {'value': 14, 'decimals': 0, 'label': 'ORBITS', 'sub': 'EARTH'}, {'value': 26, 'decimals': 0, 'label': 'SATS', 'sub': 'DEPLOYED'}]},
        'multiplier_compare': {'leftTitle': 'BOOSTER', 'leftSub': '6.5 MIN', 'rightTitle': 'SHIP', 'rightSub': '22.5 H', 'multiplier': '~30x', 'caption': 'ENERGY PER KG'},
        'line_chart': {'points': [{'x': 0, 'y': 9}, {'x': 0.5, 'y': 8}, {'x': 0.65, 'y': 2}, {'x': 1, 'y': 1.47}], 'yStartLabel': '9 DEG/S', 'yEndLabel': '1.47 DEG/S', 'eventX': 0.55, 'eventLabel': 'SOFTWARE'},
        'roadmap_grid': {'items': [{'num': '1', 'title': 'SPEED'}, {'num': '2', 'title': 'HEAT'}, {'num': '3', 'title': 'FLAPS'}, {'num': '4', 'title': 'FLIP'}, {'num': '5', 'title': 'AIM'}, {'num': '6', 'title': 'PINS'}], 'hookIndex': 3, 'highlightAt': 0.2},
        'step_bars': {'steps': [{'label': 'BURN', 'sub': 'IGN'}, {'label': '13 ENG', 'sub': 'DECEL'}, {'label': 'HOVER', 'sub': 'ZERO'}, {'label': 'CATCH', 'sub': 'LOCK'}], 'punchLines': ['NO MARGIN?', 'NO CATCH.'], 'punchAt': 0.3},
        'energy_grid': {'leftVal': '~1 MJ', 'leftLabel': 'BOOSTER', 'rightVal': '~28 MJ', 'rightLabel': 'SHIP', 'cols': 7, 'rows': 4},
        'thermal_meter': {'minVal': 0, 'maxVal': 1600, 'startVal': 1100, 'endVal': 1400, 'unit': 'C', 'label': 'BOW SHOCK'},
        'orbit_loop': {'planetLabel': 'EARTH', 'metric1Label': 'ORBITS', 'metric1Start': 10, 'metric1End': 14, 'metric2Label': 'HOURS', 'metric2Start': 15.3, 'metric2End': 22.5},
        'engine_cluster': {'rings': [3, 10, 20], 'failedIndices': [28], 'headline': '32 / 33 RELIT', 'sub': '1 LOST', 'gaugeStart': 60, 'gaugeEnd': 12},
        'altitude_scale': {'checkpoints': [{'alt': '600 KM', 'label': 'ORBIT', 'color': '#38BDF8'}, {'alt': '345 KM', 'label': 'DECAY', 'color': '#F59E0B'}, {'alt': '275 KM', 'label': 'LOSS', 'color': '#EF4444'}], 'horizonLabel': 'ATMOSPHERE'},
    }
    cfg = dict(samples[viz_name])
    cfg['viz'] = viz_name
    cfg['category'] = viz_name.upper()
    return cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--update', action='store_true', help='Generate/update tests/golden/hashes.json')
    ap.add_argument('--verify', action='store_true', help='Verify all 28 modules against hashes.json')
    args = ap.parse_args()

    schema = json.load(open(SCHEMA_PATH, encoding='utf-8'))
    viz_names = schema['$defs']['vizBlock']['properties']['viz']['enum']
    assert len(viz_names) == 28, f"Expected 28 viz modules, found {len(viz_names)}"

    computed = {}
    with tempfile.TemporaryDirectory() as td:
        for viz in viz_names:
            ep = {
                'title': f'Golden_{viz}', 'width': 1080, 'height': 1920, 'fps': 30, 'duration': 2.0,
                'audioFile': '', 'totalParts': 1,
                'scenes': [{
                    'id': f'g_{viz}', 'start': 0.0, 'end': 2.0, 'layout': 'standard', 'splitY': 1055, 'part': 1,
                    'eyebrow': 'GOLDEN TEST', 'headline': [viz.upper().replace('_', ' ')],
                    'z2': {'type': 'image', 'src': HERO_STILL, 'badgeSource': 'GOLDEN', 'badgeDesc': viz},
                    'z3': build_minimal_z3(viz),
                    'z4': {'type': 'image', 'src': HERO_STILL, 'badgeSource': 'GOLDEN', 'badgeDesc': 'CONTEXT'}
                }]
            }
            ep_path = os.path.join(td, f'{viz}.json')
            out_png = os.path.join(td, f'{viz}.png')
            json.dump(ep, open(ep_path, 'w', encoding='utf-8'))
            render_python.render_episode(ep_path, out_png, fps_override=1.0)  # p = 0.5
            computed[viz] = compute_phash64(out_png)

    if args.update:
        payload = {'engine': 'python-v1.1', 'max_hamming': MAX_HAMMING, 'hashes': computed}
        with open(HASHES_PATH, 'w', encoding='utf-8') as f:
            json.dump(payload, f, indent=2)
            f.write('\n')
        print(f"[OK] Updated {HASHES_PATH} with {len(computed)} golden perceptual hashes.")
        return

    expected = json.load(open(HASHES_PATH, encoding='utf-8'))['hashes']
    failures = []
    for viz in viz_names:
        dist = hamming_hex(computed[viz], expected[viz])
        if dist > MAX_HAMMING:
            failures.append(f"{viz}: hamming={dist} (got {computed[viz]}, expected {expected[viz]})")
    if failures:
        print("[FAIL] Golden perceptual-hash drift detected:")
        for fmsg in failures:
            print("  -", fmsg)
        raise SystemExit(1)
    print(f"[PASS] All {len(viz_names)} golden-frame modules verified (max Hamming <= {MAX_HAMMING}).")


if __name__ == '__main__':
    main()
