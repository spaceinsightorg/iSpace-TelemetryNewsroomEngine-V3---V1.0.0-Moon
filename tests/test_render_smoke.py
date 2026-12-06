import json
import os
import sys
import tempfile
import unittest
import cv2
import numpy as np

REPO_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'core', 'scripts'))
import render_python  # noqa: E402


class TestRenderSmoke(unittest.TestCase):
    def test_demo_minimal_2s_smoke_render(self):
        demo_ep_path = os.path.join(REPO_ROOT, 'examples', 'demo-minimal', 'episode_python.json')
        ep = json.load(open(demo_ep_path, encoding='utf-8'))
        # Trim to 2.0s @ 10fps for a fast CI smoke render
        ep['duration'] = 2.0
        ep['scenes'] = [ep['scenes'][0]]
        ep['scenes'][0]['end'] = 2.0
        ep['audioFile'] = ''

        with tempfile.TemporaryDirectory() as td:
            ep_file = os.path.join(td, 'smoke.json')
            out_mp4 = os.path.join(td, 'smoke.mp4')
            # Point clip to absolute path inside demo-minimal/assets
            ep['scenes'][0]['z2']['src'] = os.path.join(REPO_ROOT, 'examples', 'demo-minimal', 'assets', 'ascent_clip.mp4')
            json.dump(ep, open(ep_file, 'w', encoding='utf-8'))

            render_python.render_episode(ep_file, out_mp4, fps_override=10)
            cap = cv2.VideoCapture(out_mp4)
            w, h, n = int(cap.get(3)), int(cap.get(4)), int(cap.get(7))
            cap.release()
            self.assertEqual((w, h), (1080, 1920))
            self.assertEqual(n, 20)

    def test_scene_boundary_frame_150_at_30fps_shows_scene_2(self):
        """Act 1.1 boundary test: scene 1 ends at t=5.000, scene 2 starts at t=5.000 -> frame 150 must render scene 2."""
        hero = os.path.join(REPO_ROOT, 'examples', 'demo-minimal', 'assets', 'orbital_hero.png')
        ep = {
            'title': 'Boundary_Test', 'width': 1080, 'height': 1920, 'fps': 30, 'duration': 6.0,
            'audioFile': '', 'totalParts': 2,
            'scenes': [
                {
                    'id': 'scene_1', 'start': 0.0, 'end': 5.0, 'layout': 'standard', 'part': 1,
                    'eyebrow': 'PART 1', 'headline': ['SCENE ONE'],
                    'z2': {'type': 'image', 'src': hero, 'badgeSource': 'S1', 'badgeDesc': ''},
                    'z3': {'viz': 'quote_card', 'line1': 'DARK CANVAS'},
                    'z4': {'type': 'image', 'src': hero, 'badgeSource': 'S1', 'badgeDesc': ''}
                },
                {
                    'id': 'scene_2', 'start': 5.0, 'end': 6.0, 'layout': 'standard', 'part': 2,
                    'eyebrow': 'PART 2', 'headline': ['SCENE TWO'],
                    'z2': {'type': 'image', 'src': hero, 'badgeSource': 'S2', 'badgeDesc': ''},
                    'z3': {'viz': 'orange_banner', 'lines': ['BOUNDARY HIT']},
                    'z4': {'type': 'image', 'src': hero, 'badgeSource': 'S2', 'badgeDesc': ''}
                }
            ]
        }
        with tempfile.TemporaryDirectory() as td:
            ep_file = os.path.join(td, 'boundary.json')
            png_150 = os.path.join(td, 'frame_150.png')
            json.dump(ep, open(ep_file, 'w', encoding='utf-8'))
            # Frame 150 at 30 fps is t = 150 / 30 = 5.000s
            render_python.render_episode(ep_file, png_150, fps_override=150 / 30.0)
            img = cv2.imread(png_150)[:, :, ::-1]  # RGB
            # Zone 3 (y=1200, x=60) must be bright orange (#FD591E) from scene_2's orange_banner, NOT dark #080D15 from scene_1!
            px = img[1200, 60]
            self.assertGreater(int(px[0]), 200, f"Frame 150 did not render scene 2 orange_banner! pixel={px}")

    def test_unknown_viz_raises_value_error(self):
        """Act 1.7: unknown viz name must raise ValueError immediately instead of returning None."""
        hero = os.path.join(REPO_ROOT, 'examples', 'demo-minimal', 'assets', 'orbital_hero.png')
        ep = {
            'title': 'Bad_Viz', 'width': 1080, 'height': 1920, 'fps': 24, 'duration': 1.0,
            'audioFile': '', 'totalParts': 1,
            'scenes': [{
                'id': 'bad', 'start': 0.0, 'end': 1.0, 'layout': 'standard', 'part': 1,
                'eyebrow': 'TEST', 'headline': ['BAD'],
                'z2': {'type': 'image', 'src': hero, 'badgeSource': 'T', 'badgeDesc': ''},
                'z3': {'viz': 'nonexistent_module'},
                'z4': {'type': 'image', 'src': hero, 'badgeSource': 'T', 'badgeDesc': ''}
            }]
        }
        with tempfile.TemporaryDirectory() as td:
            ep_file = os.path.join(td, 'bad.json')
            out_png = os.path.join(td, 'bad.png')
            json.dump(ep, open(ep_file, 'w', encoding='utf-8'))
            with self.assertRaises(ValueError):
                render_python.render_episode(ep_file, out_png, fps_override=0.5)


if __name__ == '__main__':
    unittest.main()
