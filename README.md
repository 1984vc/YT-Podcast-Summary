# yt-summary-skill

A Claude Code skill + helper script that turns a YouTube URL into a shareable, chronologically-ordered markdown brief with clickable timestamped links. Drop the URL in, get back a document where every bullet jumps straight to that moment in the video.

Built for skimming podcasts and interviews — the output is meant to be pasted into Slack/email/docs as-is, not read conversationally.

## How it works

```
YouTube URL
    │
    ▼
yt-transcript.py  ──▶  yt-dlp fetches metadata + VTT captions
                       prefers manual over auto-generated
                       dedupes auto-caption roll-up overlap
                       merges cues into ~30s chunks
                       emits `[HH:MM:SS] text` lines + chapters
    │
    ▼
Claude reads the transcript (full context; fits 2h+ podcasts)
    │
    ▼
Markdown summary
  - TL;DR
  - Sections (YouTube chapters when present, else inferred)
  - 2–3 prose paragraphs per section (the narrative)
  - Bullets with [MM:SS] timestamp links (the specifics)
```

## Files

- **`yt-transcript.py`** — standalone Python script. Takes a YouTube URL, prints a timestamp-anchored transcript to stdout. Usable on its own.
- **`skill/SKILL.md`** — the Claude Code skill. Tells Claude when to invoke the pipeline, how to run the script, and the exact markdown template (prose + bullets, YouTube chapters as section boundaries, speaker attribution for interviews, bullet density targets, timestamp-grounding rules).
- **`ATt7QJgt-2k.md`** — a fully-worked sample for the [Latent Space × Notion](https://www.youtube.com/watch?v=ATt7QJgt-2k) episode (1h25m). Useful as a reference for the output shape.

## Install

Requires [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) on your PATH.

```sh
brew install yt-dlp   # or: pipx install yt-dlp
```

Symlink the skill into your Claude Code skills directory:

```sh
ln -s "$PWD/skill" ~/.claude/skills/yt-summary
```

## Use

From within Claude Code, just paste a URL:

> summarize this: https://www.youtube.com/watch?v=...

The skill auto-invokes, runs the transcript script, and writes `<video-id>.md` in the current working directory.

Or run the script directly:

```sh
python3 yt-transcript.py "https://www.youtube.com/watch?v=ATt7QJgt-2k" > transcript.txt
```

## Design choices

- **Single-pass summarization.** The full transcript of a 2-hour podcast fits comfortably in Claude's context, so the skill sends everything in one shot rather than map-reducing. Higher quality, simpler.
- **YouTube chapters as section boundaries when available.** The creator already did the segmentation work; use it.
- **Prose + bullets per section.** Prose carries the throughline (what question got asked, what got decided, how it connects to what came before). Bullets pin specific claims to timestamps. No duplication.
- **Timestamps grounded in real segments.** The script emits `[HH:MM:SS]` markers inline with the text so the model cites a timestamp that's literally a token it just saw, rather than doing arithmetic on durations.
- **Manual captions preferred.** The script falls back to auto-generated when needed and dedupes the roll-up overlap pattern, but auto-caption output mangles proper nouns and lacks punctuation — summary quality tracks input quality.
