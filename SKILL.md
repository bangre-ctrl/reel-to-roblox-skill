# Reel to Roblox Animation

Turn a short Facebook reel conversation into a Roblox-style vertical animation that uses the original audio, word-synced karaoke captions and one finished file. The method was proven on four reels: PRNDL, My Computer and How to Cook on 2026-12-05, and Indian on 2026-12-06. Each one went from link to finished render in the same chat.

## Analyse the reel first

- Decode the share link with `/opt/hatch/bin/facebook-cli link-sharing decode-url --url '<share link>'` and read the post with `/opt/hatch/bin/facebook-cli post read --url '<reel url>'`.
- Record the creator, the caption, the date and the Facebook transcript when one is returned.
- Download the audio with `~/workspace/bin/yt-dlp -f 'bestaudio/best' --extract-audio --audio-format mp3 -o '<slug>-reel.%(ext)s' '<reel url>'` and the video with `~/workspace/bin/yt-dlp -f 'best[ext=mp4]/best' -o '<slug>-reel.mp4' '<reel url>'`.
- Align every word with `scripts/align_words.py <mp3>` in this skill. It uses faster-whisper with the PyAV patch from the render skill, so read that skill before you run it.
- Send the timestamp list and the mp3 to the user first. The list is in English, one line per spoken line, with the speaker and the start and end time. Then render right away. Do not wait for the user to say ok or yes. The user set this on 2026-12-06: every reel link goes straight from timestamps to a finished render.
- Save the audio as `<slug>-reel-audio.mp3` and the timestamp list as `<slug>-timestamps-en.srt` under `~/workspace/your_files/`.

## Verify the burned text and censor bad words

- Read `references/verification.md` before you write any caption. It holds the rule and the four proven cases.
- Extract frames from the video with ffmpeg and read the burned-in text on them. The burned text outranks the Facebook transcript and the Whisper transcript.
- Correct every Whisper mishearing from the burned text. Fast speech makes Whisper hear the wrong word, and the wrong word is what the user will correct later.
- Censor every bad word in captions and stickers. Replace the vowel with an asterisk, for example Hell becomes H*LL. Keep the audio untouched.
- Spell it PRNDL in every caption, sticker, script and file name you create.

## Plan the assets and render right away

- Decide the assets yourself and render immediately after sending the timestamps and mp3. Do not ask for a yes on the plan. Describe the plan in the delivery message instead, next to the finished file.
- Name the characters, the places, the hero props, the camera and the caption colours. Map each speaker to a place, an outfit and a caption colour. The caption colour follows the shirt colour unless the user says otherwise; for cats with no shirt, use the original burned-text colour.
- Use one place for a one-room conversation and two places for a two-location call. Never put two speakers who are in different places into one shot.
- Name the hero prop for each joke. The PRNDL plate, the My Computer icon and the 500 pound cottage cheese wedge are the props the camera must zoom to.

## Render and deliver one file

- Read `references/render.md` before you render. It holds the size, the caption style, the quality checks and the traps from the render skill.
- Use the original audio as the voice track. Never generate TTS for a reel remake.
- Render 480x854 at 30 fps with the roblox-reels skill. Copy an existing proven project, never the template, and change the world, the cast and the story in the copy.
- Deliver one file only, the captioned render. Do not build a clean copy and do not build a phone copy unless the user asks for them.
- Give the user one title and hashtags for YouTube, in short form only. Never give a long caption and tag list unless the user asks for one.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for decoding share links and reading reel posts.
- [Roblox Reels Rendering](~/workspace/custom-skills/roblox_reels_rendering/SKILL.md) for the render traps, the frame naming, the sizing and the karaoke captions.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
