# Render and deliver

## Size and format

- Render 480x854 at 30 fps. That is 9:16 vertical.
- Change the size in both Root.tsx and src/hat/HatTown.tsx. HatTown hardcodes a ThreeCanvas size, so changing one file is not enough.
- A 22 second render is about 663 frames, a 29 second render is about 872 frames and a 34 second render is about 1016 frames. At concurrency 4 a full render takes about 5 to 10 minutes.

## Audio and captions

- Use the original mp3 as the voice track. Never generate TTS for a reel remake.
- Build karaoke captions in chunks of 2 to 3 words. Use the captions_karaoke.py script from a proven project, never the stock captions.py, because the stock script cannot highlight the spoken word.
- The default highlight is the active word in white and the rest in the speaker colour. How to Cook uses the opposite rule the user asked for: the unspoken words are white and the spoken word turns yellow.
- Keep captions in the Shorts safe zone and keep the outline black.

## Quality checks

- Check for 0 black frames, 0 frozen spans of 12 frames or more and 0 zero-byte frames before you deliver.
- Check the duration against the audio duration. A mismatch of more than 0.1 seconds means the encode is wrong.
- Spot-check the frames for the hero prop, the censored word and the final line.
- A video that was not watched in full is reported as checked by metrics and spot frames only. Say that plainly.

## Traps

- Read the Roblox Reels Rendering skill before you render. It holds the PyAV patch, the frame naming trap, the resume rename and the Chrome reinstall after a VM restart.
- Chrome does not survive a VM restart. Reinstall it from the cached .deb in ~/workspace/.tmp/ when the render fails to start.
- Deliver one file only, the captioned render. Keep a backup of an earlier version under a versioned name when you re-render.

## YouTube metadata

- Give one title and hashtags only, in short form.
- PRNDL title is "Dad Teaches Daughter to Drive... She Calls It PRNDL" with hashtags roblox, robloxanimation, prndl, shorts, funny and drivinglesson.
- My Computer title is "Double Click on My Computer... From My Computer?" with hashtags roblox, robloxanimation, mycomputer, shorts, funny and techsupport.
