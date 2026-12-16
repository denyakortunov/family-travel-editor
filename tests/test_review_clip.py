import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/family-travel-editor/scripts'))
from project import sha256
from review_clip import extract

TRAIN = ROOT / 'examples/train-arrival/train.mp4'
SILENT = ROOT / 'examples/grand-canyon-sunset/previews/v2.mp4'


class ReviewClip(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name) / 'review copy'

    def test_invalid_times_do_not_write(self):
        for times in [(1, 1, 0), (3, 2, 0), (-1, 2, 0), (1, 2, -1),
                      (1, float('inf'), 0), (float('nan'), 1, 0)]:
            with self.assertRaises(ValueError):
                extract(TRAIN, self.output, *times)
            self.assertFalse(self.output.exists())

    def test_existing_output_is_untouched(self):
        self.output.mkdir()
        marker = self.output / 'clip.mp4'
        marker.write_bytes(b'keep')
        with self.assertRaises(FileExistsError):
            extract(TRAIN, self.output, 1, 2)
        self.assertEqual(marker.read_bytes(), b'keep')


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Needs FFmpeg and ffprobe')
class ReviewMedia(unittest.TestCase):
    def test_public_clip_with_audio_and_handles(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / 'review copy'
            source = Path(temp) / 'source clip.mp4'
            shutil.copyfile(TRAIN, source)
            before = sha256(source)
            result = extract(source, folder, 5, 7, handles=1)
            self.assertEqual(result['requested_source_window_s'], [4, 8])
            self.assertEqual(result['approx_target_in_clip_s'], [1, 3])
            self.assertEqual([s['codec_type'] for s in result['clip']['streams']], ['video', 'audio'])
            self.assertAlmostEqual(result['clip']['duration_s'], 4, delta=0.1)
            self.assertEqual(result['source']['sha256'], before)
            self.assertEqual(sha256(source), before)
            self.assertEqual(result['clip']['sha256'], sha256(folder / 'clip.mp4'))
            note = (folder / 'review.json').read_text()
            self.assertEqual(json.loads(note), result)
            self.assertNotIn(temp, note)
            self.assertNotIn(source.name, note)
            audio = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(folder / 'clip.mp4'),
                                             '-map', '0:a:0', '-f', 's16le', '-'])
            self.assertTrue(any(audio))

    def test_silent_source_and_clamped_handles(self):
        with tempfile.TemporaryDirectory() as temp:
            result = extract(SILENT, Path(temp) / 'copy', 0.5, 1, handles=30)
            self.assertEqual(result['requested_source_window_s'], [0, result['source']['duration_s']])
            self.assertEqual(result['approx_target_in_clip_s'], [0.5, 1])
            self.assertEqual([s['codec_type'] for s in result['clip']['streams']], ['video'])

    def test_out_of_range_and_failed_encode_leave_no_output(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / 'copy'
            with self.assertRaisesRegex(ValueError, 'duration'):
                extract(TRAIN, out, 1, 300)
            self.assertFalse(out.exists())
            with self.assertRaises(FileNotFoundError):
                extract(TRAIN, out, 1, 3, ffmpeg=str(Path(temp) / 'missing'))
            self.assertFalse(out.exists())
