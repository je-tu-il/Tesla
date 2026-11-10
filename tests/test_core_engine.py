import unittest
from core_engine import generate_hls_stream_profile

class TestTesla(unittest.TestCase):
    def test_profile(self):
        p = generate_hls_stream_profile(4000, 256, "1080p")
        self.assertEqual(p["bandwidth_bps"], 4256000)
        self.assertIn("1080", p["ffmpeg_cmd"])

if __name__ == "__main__":
    unittest.main()
