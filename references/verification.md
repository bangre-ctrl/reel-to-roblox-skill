# Verify the burned text

The burned text in the video is the source of truth for every caption. Whisper gives timing, the Facebook transcript gives a draft, and the burned text decides the spelling.

## How to check

- Extract one frame per second with ffmpeg and read the large text on each frame.
- Match each burned word to the Whisper word at the same second.
- Keep the Whisper timing and replace the Whisper spelling with the burned spelling.
- Ask the user to correct anything the frames do not settle. The user corrected PRNDL, Low and F.M. this way on 2026-12-05.

## Censor rule

- Censor bad words in captions and stickers only. Keep the audio untouched.
- Replace a vowel with an asterisk. Hell becomes H*LL.
- Apply the rule to every later render of the same reel. The My Computer render used H*LL in the caption and in the sticker.

## Proven cases

### PRNDL

- Reel by Shercat Holmes, 2026-11-30, "What it is like when a dad teaches their child HOW TO DRIVE", 33.86 seconds.
- Dad teaches his daughter to drive. Kid is a girl. Dad caption blue, Kid caption pink.
- Whisper and the Facebook transcript wrote the wrong spellings. The burned text wrote PRNDL and Low and F.M.
- Correct lines are "You mean the PRNDL?", "I know how to spell PRNDL.", "Park, Reverse, Neutral, Drive, and Low!", "I am not a child, Dad!", "Would you like AM or F.M.!"
- The 14 to 15 second line "I am not a child, Dad!" had no caption in the first render. The frames prove it is there.
- Render is `~/workspace/video-tools/roblox-prindle/out/final/prndl.mp4`, 480x854, 33.87 seconds.

### My Computer

- Reel by Shercat Holmes, 2026-12-05, "My Computer", 29.04 seconds.
- Office gives directions, Home is confused. Office caption blue, Home caption yellow.
- Office is a suited office worker at a desk with a desktop PC. Home is a casual young man in a yellow shirt on a sofa with a laptop.
- Correct lines include "How can I click on your computer from my computer?" and "What is your computer doing on my computer?" and "I go to your house to click on your computer."
- The line "What the hell?" is captioned "What the H*LL?" with the audio untouched.
- Render is `~/workspace/video-tools/roblox-mycomputer/out/final/my-computer.mp4`, 480x854, 29.07 seconds.

### How to Cook

- Reel by Shercat Holmes Junior, 2026-10-11, "How to cook", 22.08 seconds.
- One narrator, a chef, lists what the recipe has no of, then names high protein peanut butter banana oat bars.
- Whisper wrote low-caliby, flower, fake, hot dogs and oligabas. The burned text wrote low calorie, flour, bake, dogs, hogs and oat bars.
- Correct lines include "No bake, no refrigerate, no flour", "No carbs, no fat, no women, no crying", "No dogs, no hogs", "No chicken, no turkeys, no rabbit, you name it!" and "So first take 500 pounds of cottage cheese."
- Chef is a girl with a ponytail, a white chef hat and a pink shirt. Caption starts white and turns yellow on the spoken word.
- Render is `~/workspace/video-tools/roblox-howtocook/out/final/how-to-cook.mp4`, 480x854, 22.10 seconds.

### Indian

- Reel by Shercat Holmes, 2026-11-08, "Replace the T with a D Equals Indian", 10.65 seconds.
- Three cats in one living room (green sofa, plant on the left, gold painting on the wall). Cat 1 white/brown reads the comment, Cat 2 grey/cream, Cat 3 orange laughing with paws to its face.
- The whole joke is T becomes D in the second half. The burned text proves it: Don't becomes Don'd, tell becomes Dell, to becomes do. The Facebook transcript saying "Dog" is wrong.
- Correct lines are "Replace the T with a D=Indian", "Really?", "Don't--", "Don'd", "Dell me what do do--".
- Cat 1 caption white, Cat 2 and Cat 3 caption yellow, matching the burned text.
- Timing correction (2026-12-06): Whisper mistimed the stuttered words — true times are Don't-- 4.90-5.50, Don'd 6.40-6.78, Don'd 8.60-8.94, Dell 8.94-9.16 (proven by RMS energy analysis + trimmed-segment re-transcription, not by Whisper's word timestamps). Fixed in indian-v2.mp4 with corrected words.json and SRT v3.
- Render is `~/workspace/video-tools/roblox-indian/out/final/indian-v2.mp4`, 480x854, 10.65 seconds, 320 frames.
