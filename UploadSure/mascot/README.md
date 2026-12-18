# UploadSure mascots (boy + girl)

- `boy/boy.png`, `girl/girl.png`: full body, transparent, 1800x2800
- `*-talking.png`: same pose, mouth open
- `*-avatar.png`: round head avatar, 1024x1024
- `*-mouth-*.png`: lip-sync set (closed / half / wide, each with a blink version), 900x1400
- `*.svg`: editable vector master
- `source/chibi.py`: generator. Brand colours are function arguments: boy(main, main2, trim, pants), girl(main, sleeve, tee, trim, pants). Swap `icon.png` for another site's logo icon to make that site's version.
- `source/reel-lipsync.py`: builds a talking Reel from a voice file (python3 reel-lipsync.py voice.mp3 boy)
