#!/usr/bin/env python3
"""Decompose a video into timestamped frames + transcript for Claude Code analysis.

Usage:
    python analyse_video.py <video_file> [--fpm 1] [--whisper-model base]
    python analyse_video.py <video_file> --auto          # auto-calculate fpm from duration
    python analyse_video.py <video_file> --interval 60   # direct interval in seconds
"""

import argparse
import subprocess
import sys
import shutil
from pathlib import Path


def check_deps(need_whisper=True):
    if not shutil.which("ffmpeg"):
        print("Error: ffmpeg not found. Install with: brew install ffmpeg (macOS) or apt install ffmpeg (Linux)")
        sys.exit(1)
    if need_whisper:
        try:
            import whisper  # noqa: F401
        except ImportError:
            print("Error: openai-whisper not found. Install with: pip install openai-whisper")
            sys.exit(1)


def get_duration(video_path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(video_path)],
        capture_output=True, text=True,
    )
    return float(result.stdout.strip())


def auto_fpm(duration_secs):
    """Calculate sensible frames-per-minute based on video duration."""
    mins = duration_secs / 60
    if mins < 5:
        return 2.0
    elif mins < 15:
        return 1.0
    elif mins < 45:
        return 0.5
    elif mins < 90:
        return 1.0 / 3.0
    else:
        return 0.2


def fpm_to_interval(fpm):
    """Convert frames-per-minute to interval in seconds."""
    return 60.0 / fpm


def fmt_timestamp(seconds, sep="m"):
    h, rem = divmod(int(seconds), 3600)
    m, s = divmod(rem, 60)
    if sep == "m":
        return f"{h:02d}h{m:02d}m{s:02d}s" if h else f"{m:02d}m{s:02d}s"
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def extract_frames(video_path, output_dir, interval):
    frames_dir = output_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    subprocess.run([
        "ffmpeg", "-i", str(video_path),
        "-vf", f"fps=1/{interval},scale=-1:720",
        "-q:v", "2",
        str(frames_dir / "frame_%04d.jpg"),
        "-y", "-loglevel", "warning",
    ], check=True)

    # Rename with timestamps
    frames = sorted(frames_dir.glob("frame_*.jpg"))
    renamed = []
    for i, frame in enumerate(frames):
        secs = i * interval
        ts = fmt_timestamp(secs)
        new_name = f"frame_{i:04d}_{ts}.jpg"
        frame.rename(frames_dir / new_name)
        renamed.append((secs, new_name))
    return renamed


def transcribe(video_path, output_dir, model_name):
    import whisper

    print(f"  Loading whisper model '{model_name}'...")
    model = whisper.load_model(model_name)
    print("  Transcribing audio...")
    result = model.transcribe(str(video_path))

    transcript_path = output_dir / "transcript.md"
    with open(transcript_path, "w") as f:
        f.write("# Transcript\n\n")
        for seg in result["segments"]:
            ts = fmt_timestamp(seg["start"], sep=":")
            f.write(f"**[{ts}]** {seg['text'].strip()}\n\n")

    return transcript_path


def write_summary(output_dir, video_name, duration, frames, interval, fpm_val):
    summary_path = output_dir / "summary.md"
    with open(summary_path, "w") as f:
        f.write(f"# Video Analysis: {video_name}\n\n")
        f.write(f"- **Duration:** {fmt_timestamp(duration, sep=':')}\n")
        f.write(f"- **Frame interval:** every {interval:.0f}s ({fpm_val:.2g} fpm)\n")
        f.write(f"- **Frames extracted:** {len(frames)}\n\n")
        f.write("## Frames\n\n")
        for secs, name in frames:
            ts = fmt_timestamp(secs, sep=":")
            f.write(f"- `{ts}` — [frames/{name}](frames/{name})\n")
        f.write("\n---\n\n")
        f.write("Read `transcript.md` for the full timestamped transcript.\n")
        f.write("Look at images in `frames/` for visual context.\n")


def main():
    parser = argparse.ArgumentParser(
        description="Decompose video for Claude Code analysis",
    )
    parser.add_argument("video", help="Path to video file")

    rate_group = parser.add_mutually_exclusive_group()
    rate_group.add_argument(
        "--fpm", type=float, default=None,
        help="Frames per minute (e.g. 1 = one frame every 60s, 0.5 = every 2min)",
    )
    rate_group.add_argument(
        "--auto", action="store_true",
        help="Auto-calculate frame rate based on video duration",
    )
    rate_group.add_argument(
        "--interval", type=float, default=None,
        help="Seconds between frame captures (direct control)",
    )

    parser.add_argument(
        "--whisper-model", "-w", default="base",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Whisper model size (default: base)",
    )
    parser.add_argument("--output", "-o", help="Output directory (default: {video-stem}-analysis/)")
    parser.add_argument(
        "--no-transcribe", action="store_true",
        help="Skip transcription (frames only)",
    )
    args = parser.parse_args()

    video_path = Path(args.video).resolve()
    if not video_path.exists():
        print(f"Error: {video_path} not found")
        sys.exit(1)

    check_deps(need_whisper=not args.no_transcribe)

    output_dir = Path(args.output) if args.output else Path(f"{video_path.stem}-analysis")
    output_dir.mkdir(parents=True, exist_ok=True)

    duration = get_duration(video_path)

    # Determine frame interval
    if args.interval is not None:
        interval = args.interval
        fpm_val = 60.0 / interval
    elif args.fpm is not None:
        fpm_val = args.fpm
        interval = fpm_to_interval(fpm_val)
    else:
        # Default: auto mode
        fpm_val = auto_fpm(duration)
        interval = fpm_to_interval(fpm_val)

    expected = int(duration / interval) + 1
    print(f"Video:    {video_path.name}")
    print(f"Duration: {fmt_timestamp(duration, sep=':')} ({duration/60:.1f} min)")
    print(f"Rate:     {fpm_val:.2g} fpm (every {interval:.0f}s) — ~{expected} frames")

    print("Extracting frames...")
    frames = extract_frames(video_path, output_dir, interval)
    print(f"  {len(frames)} frames saved")

    if not args.no_transcribe:
        print("Transcribing...")
        transcribe(video_path, output_dir, args.whisper_model)
        print("  Done")

    write_summary(output_dir, video_path.name, duration, frames, interval, fpm_val)

    print(f"\nOutput: {output_dir}/")
    print(f"  summary.md    — overview + frame index")
    if not args.no_transcribe:
        print(f"  transcript.md — timestamped transcript")
    print(f"  frames/       — {len(frames)} jpg stills")


if __name__ == "__main__":
    main()
