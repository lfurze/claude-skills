# Video Analyse — Claude Code Skill

A Claude Code skill that analyses video files by extracting timestamped frames and a Whisper transcript, then producing a structured analysis document. Point Claude at any video and get a full breakdown: timeline summary, key decisions, action items, and visual reference points.

## What it does

1. Extracts frames from a video at smart intervals (auto-calculated based on duration)
2. Transcribes audio using OpenAI Whisper
3. Reads both frames and transcript into Claude's context
4. Writes a structured `analysis.md` with timestamps, participant identification, and key takeaways

Works with meetings, lectures, tutorials, presentations — anything with video.

## Prerequisites

- **Python 3.7+**
- **ffmpeg** — install with `brew install ffmpeg` (macOS) or `apt install ffmpeg` (Linux)
- **openai-whisper** — install with `pip install openai-whisper`

## Installation

Copy the skill folder to your Claude Code skills directory:

```bash
# Clone the repo (or download just this folder)
git clone https://github.com/lfurze/claude-skills.git

# Copy the skill into place
cp -r claude-skills/claude-code-video-transcription ~/.claude/skills/video-analyse
```

Or if you prefer a symlink:

```bash
ln -s "$(pwd)/claude-skills/claude-code-video-transcription" ~/.claude/skills/video-analyse
```

The folder **must** be named `video-analyse` inside `~/.claude/skills/` for the skill to work.

After installation, your structure should look like:

```
~/.claude/skills/
  video-analyse/
    SKILL.md
    analyse_video.py
    requirements.txt
```

## Usage

Once installed, Claude Code will automatically detect the skill. Just ask:

- "Analyse this video"
- "What happens in this video?"
- "Summarise this recording"
- "Get meeting notes from this video"

You can also pass options:

- **Custom frame rate:** "Analyse this video at 2 frames per minute"
- **Better transcription:** "Analyse this video with the medium whisper model"
- **Frames only:** "Extract frames from this video, skip transcription"

## Output

For each video, the skill creates:

```
{video-name}-analysis/
  summary.md         — metadata and frame index
  transcript.md      — timestamped Whisper transcript
  frames/            — JPEG stills with timestamps in filenames
analysis.md          — the full structured analysis (in your working directory)
```

## Frame rate auto-selection

The script automatically picks a sensible frame interval based on video duration:

| Duration | Interval | Approx frames |
|----------|----------|---------------|
| < 5 min | 30s | ~10 |
| 5–15 min | 60s | ~15 |
| 15–45 min | 2 min | ~15–22 |
| 45–90 min | 3 min | ~15–30 |
| 90+ min | 5 min | ~18–24 |

## Whisper model sizes

| Model | Size | Speed | Accuracy |
|-------|------|-------|----------|
| tiny | ~40 MB | Fastest | Basic |
| base | ~140 MB | Fast | Good (default) |
| small | ~460 MB | Moderate | Better |
| medium | ~1.5 GB | Slow | High |
| large | ~3 GB | Slowest | Best |

Use `small` or `medium` for difficult audio (accents, background noise, technical jargon).

## License

MIT
