import os
import sys
import tempfile
import unittest

REPO_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(REPO_ROOT, 'core', 'scripts'))
import analyze_audio  # noqa: E402


class TestAnalyzeAudio(unittest.TestCase):
    def test_5s_mp3_fixture_duration_within_20ms(self):
        fixture = os.path.join(REPO_ROOT, 'tests', 'fixtures', 'sample_5s.mp3')
        res = analyze_audio.analyze_mp3(fixture)
        self.assertLess(abs(res['duration'] - 5.0), 0.02, f"Expected ~5.00s, got {res['duration']}s")
        self.assertEqual(res['sample_rate'], 44100)
        self.assertEqual(res['channels'], 1)

    def test_vtt_export_writes_valid_webvtt(self):
        with tempfile.NamedTemporaryFile(suffix='.vtt', delete=False) as tf:
            vtt_path = tf.name
        try:
            analyze_audio.write_vtt(['Line one.', 'Line two.'], 5.0, [{'mid': 2.4}], vtt_path)
            content = open(vtt_path, encoding='utf-8').read()
            self.assertTrue(content.startswith('WEBVTT'))
            self.assertIn('00:00:02.400 --> 00:00:05.000', content)
        finally:
            if os.path.exists(vtt_path):
                os.remove(vtt_path)


if __name__ == '__main__':
    unittest.main()
