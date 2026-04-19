#!/usr/bin/env python3
"""Fetch a YouTube video's captions via yt-dlp and emit a timestamp-anchored
transcript that an LLM can summarize. Prefers manual captions, falls back to
auto-generated. Merges YouTube's tiny cues into ~30-second chunks and strips
the roll-up duplication that auto-captions use."""

import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TS_RE = re.compile(
    r"(\d+):(\d+):(\d+)\.(\d+)\s+-->\s+(\d+):(\d+):(\d+)\.(\d+)"
)


def get_video_id(url: str) -> str:
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})", url)
    if not m:
        sys.exit(f"Could not extract video ID from: {url}")
    return m.group(1)


def fetch_metadata(url: str) -> dict:
    r = subprocess.run(
        ["yt-dlp", "--dump-json", "--skip-download", "--no-warnings", url],
        capture_output=True, text=True, check=True,
    )
    return json.loads(r.stdout)


def fetch_subs(url: str, outdir: str) -> Path:
    base = os.path.join(outdir, "%(id)s.%(ext)s")
    subprocess.run(
        [
            "yt-dlp", "--skip-download",
            "--write-sub", "--write-auto-sub",
            "--sub-lang", "en.*,en",
            "--sub-format", "vtt",
            "--no-warnings",
            "-o", base, url,
        ],
        check=True, capture_output=True, text=True,
    )
    vtts = list(Path(outdir).glob("*.vtt"))
    if not vtts:
        sys.exit("No English captions available for this video.")
    # Prefer manual over auto. yt-dlp names auto-captions with a language
    # tag that typically sorts the manual one first, but make it explicit:
    vtts.sort(key=lambda p: ("auto" in p.name.lower(), len(p.name)))
    return vtts[0]


def parse_vtt(path: Path) -> list[dict]:
    text = path.read_text()
    entries = []
    for block in re.split(r"\n\n+", text):
        m = TS_RE.search(block)
        if not m:
            continue
        start = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
        end = int(m.group(5)) * 3600 + int(m.group(6)) * 60 + int(m.group(7))
        lines = block.split("\n")
        ts_idx = next(i for i, ln in enumerate(lines) if TS_RE.search(ln))
        payload = " ".join(lines[ts_idx + 1:])
        # Strip VTT inline timing tags (<00:00:12.345>) and styling tags (<c>).
        payload = re.sub(r"<[^>]+>", "", payload)
        payload = html.unescape(payload)
        payload = re.sub(r"\s+", " ", payload).strip()
        if payload:
            entries.append({"start": start, "end": end, "text": payload})
    return entries


def dedupe_rollup(entries: list[dict]) -> list[dict]:
    """YouTube auto-captions emit each phrase twice: first as a 'live' cue
    that stacks words one at a time, then as a settled cue. Collapse by
    keeping only cues whose text is not a prefix-substring of what we've
    already emitted in the immediate neighborhood."""
    out = []
    for e in entries:
        t = e["text"]
        if out:
            prev = out[-1]["text"]
            # Drop exact duplicates and prefix-of-prev cases.
            if t == prev or prev.endswith(t):
                continue
            # If new cue extends prev, replace prev rather than append.
            if t.startswith(prev):
                out[-1] = e
                continue
        out.append(e)
    return out


def merge_text(a: str, b: str) -> str:
    # Glue two chunks together, eating the overlap (longest suffix of a that
    # is a prefix of b). Auto-captions leave ~2-5 words of overlap per cue.
    for k in range(min(len(a), len(b), 120), 0, -1):
        if a.endswith(b[:k]):
            return a + b[k:]
    return a + " " + b


def merge_chunks(entries: list[dict], target_seconds: int) -> list[dict]:
    if not entries:
        return []
    merged = []
    cur = dict(entries[0])
    for e in entries[1:]:
        if e["start"] - cur["start"] < target_seconds:
            cur["text"] = merge_text(cur["text"], e["text"])
            cur["end"] = e["end"]
        else:
            merged.append(cur)
            cur = dict(e)
    merged.append(cur)
    return merged


def fmt_ts(s: int) -> str:
    h, rem = divmod(int(s), 3600)
    m, sec = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{sec:02d}" if h else f"{m:02d}:{sec:02d}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("url")
    ap.add_argument("--chunk-seconds", type=int, default=30,
                    help="Target merge window in seconds (default: 30)")
    args = ap.parse_args()

    vid = get_video_id(args.url)
    meta = fetch_metadata(args.url)

    with tempfile.TemporaryDirectory() as td:
        vtt = fetch_subs(args.url, td)
        is_auto = "auto" in vtt.name.lower()
        raw = parse_vtt(vtt)

    if not raw:
        sys.exit("No caption segments parsed.")

    entries = dedupe_rollup(raw) if is_auto else raw
    merged = merge_chunks(entries, args.chunk_seconds)

    print(f"TITLE: {meta.get('title', '')}")
    print(f"CHANNEL: {meta.get('uploader', '')}")
    print(f"DURATION: {fmt_ts(meta.get('duration', 0))}")
    print(f"VIDEO_ID: {vid}")
    print(f"URL: https://www.youtube.com/watch?v={vid}")
    print(f"CAPTIONS: {'auto-generated' if is_auto else 'manual'}")

    chapters = meta.get("chapters") or []
    if chapters:
        print("\nCHAPTERS:")
        for c in chapters:
            print(f"  [{fmt_ts(c['start_time'])}] {c['title']}")

    print(f"\nTRANSCRIPT ({len(merged)} segments):")
    for m in merged:
        print(f"[{fmt_ts(m['start'])}] {m['text']}")


if __name__ == "__main__":
    main()
