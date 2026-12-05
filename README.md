# Reel to Roblox Animation

Turn a short Facebook reel conversation into a Roblox-style vertical animation that uses the original audio, word-synced karaoke captions and one finished file.

Proven on three reels on 2026-12-05: PRNDL, My Computer and How to Cook.

## How to use

Copy this folder to `~/.claude/skills/reel_to_roblox/` or to your project's `.claude/skills/`, then ask your agent to turn a Facebook reel into a Roblox animation.

Read `SKILL.md` first. It holds the full workflow: decode the reel link, download the audio and video, align the words, verify the burned text in the video frames, plan the assets, render with roblox-reels and deliver one captioned file. Auto-execute: send the timestamps and mp3 to the user, then render right away. Never wait for an ok or yes before rendering.

## Rules that matter most

- The burned text in the video decides the spelling. PRNDL, Low and F.M. beat the transcript.
- Censor bad words in captions and stickers only. Hell becomes H*LL. Keep the audio untouched.
- Use the original audio. Never generate TTS for a reel remake.
- Deliver one file only, the captioned render.

## Layout

- `SKILL.md` - the workflow
- `skill.yaml` - metadata
- `references/verification.md` - burned-text verification and the three proven cases
- `references/render.md` - size, captions, quality checks and traps
- `scripts/align_words.py` - word alignment with faster-whisper
- `examples.md` - the three proven reels with their audio, timestamps and renders
