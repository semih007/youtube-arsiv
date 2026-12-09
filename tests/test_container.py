from unittest import TestCase
from unittest.mock import patch

from core.formats import FormatInfo, VideoInfo
from core.single import SingleDownloader


class ContainerTest(TestCase):
    def test_mux_args(self):
        cases = [
            ("avc1.640028", "mp4a.40.2", "mp4"),
            (" HVC1.1.6.L93 ", " AAC ", "mp4"),
            ("hev1", "aac_lc", "mp4"),
            ("avc3", "mp4a.67", "mp4"),
            ("vp09.00.51.08", "opus", "webm"),
            ("vp08", "vorbis", "webm"),
            ("vp9", "opus", "webm"),
            ("av1", "vorbis", "webm"),
            ("hevc", "opus", "mkv"),
            ("h264", "mp4a.6B", "mkv"),
            ("h264", "mp4a", "mkv"),
            ("unknown-vp9", "opus", "mkv"),
            ("", "", "mkv"),
        ]
        downloader = SingleDownloader(None, None)
        with patch.object(downloader, "_common_args", return_value=[]):
            for video, audio, container in cases:
                with self.subTest(video=video, audio=audio):
                    info = VideoInfo("test", formats=[
                        FormatInfo("137", "mp4", vcodec=video),
                        FormatInfo("140", "m4a", acodec=audio),
                    ])
                    self.assertEqual(downloader.mux_args(info, "137", "140"), [
                        "-f", "137+140", "--merge-output-format", container,
                    ])
