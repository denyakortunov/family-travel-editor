#!/usr/bin/env python3
"""Extract a local review copy with handles. No upload or model calls."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

from project import save_new, sha256


def probe(path, ffprobe):
    result = subprocess.run(
        [ffprobe, '-v', 'error', '-protocol_whitelist', 'file', '-show_entries',
         'format=duration:stream=index,codec_type,codec_name,start_time,duration,avg_frame_rate,channels'
         ':stream_disposition=attached_pic', '-of', 'json', str(path)],
        check=True, stdout=subprocess.PIPE, text=True)
    info = json.loads(result.stdout)
    if not any(s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic')
               for s in info.get('streams', [])):
        raise ValueError('Expected a video stream')
    duration = float(info.get('format', {}).get('duration', 'nan'))
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError('Expected a known, positive duration')
    return {'duration_s': duration, 'streams': info['streams']}


def extract(source, output, start, end, handles=2.0, ffmpeg='ffmpeg', ffprobe='ffprobe'):
    """Times are seconds from playback start. The offset is a guide, not an edit point."""
    if not all(math.isfinite(v) for v in (start, end, handles)) or not 0 <= start < end or handles < 0:
        raise ValueError('Use finite seconds with 0 <= start < end and handles >= 0')
    source = Path(source).resolve()
    output = Path(output).absolute()
    if not source.is_file():
        raise ValueError('Expected a local video file')
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    original = probe(source, ffprobe)
    if end > original['duration_s']:
        raise ValueError('End exceeds source duration')
    left = max(0.0, start - handles)
    right = min(original['duration_s'], end + handles)
    clip = output / 'clip.mp4'
    note = output / 'review.json'
    output.mkdir(mode=0o700)
    try:
        subprocess.run(
            [ffmpeg, '-nostdin', '-v', 'error', '-xerror', '-n', '-protocol_whitelist', 'file',
             '-ss', str(left), '-i', str(source), '-t', str(right - left),
             '-map', '0:V:0', '-map', '0:a:0?', '-map_metadata', '-1', '-map_chapters', '-1',
             '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-vsync', 'vfr',
             '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(clip)], check=True)
        copy = probe(clip, ffprobe)
        if copy['duration_s'] + 0.05 < end - left:
            raise ValueError('Review copy ends before the requested range')
        original['sha256'] = sha256(source)
        copy['sha256'] = sha256(clip)
        record = {'source': original, 'clip': copy, 'target_source_s': [start, end],
                  'requested_source_window_s': [left, right],
                  'approx_target_in_clip_s': [start - left, end - left]}
        save_new(note, record)
        return record
    except BaseException:
        note.unlink(missing_ok=True)
        clip.unlink(missing_ok=True)
        output.rmdir()
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--start', type=float, required=True, help='Target start in seconds')
    parser.add_argument('--end', type=float, required=True, help='Target end in seconds')
    parser.add_argument('--handles', type=float, default=2.0, help='Extra seconds on each side (default 2)')
    parser.add_argument('--output', type=Path, required=True, help='New folder under an existing directory')
    parser.add_argument('--ffmpeg', default='ffmpeg')
    parser.add_argument('--ffprobe', default='ffprobe')
    try:
        record = extract(**vars(parser.parse_args()))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'Review clip failed: {exc}', file=sys.stderr)
        return 1
    tracks = ', '.join(s['codec_type'] for s in record['clip']['streams'])
    print(f'Created clip.mp4 ({tracks}) and review.json. Check exact timing on the original.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
