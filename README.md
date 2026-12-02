# hifi

A tour of one listening room, drawn in CSS 3D. No images and no canvas: every unit is built from flat HTML faces.

Live page: https://daftdoki.github.io/hifi/

The room holds CH Precision electronics on HRS stands, a Döhmann Helix turntable, Wilson Alexx V speakers with Submerge subwoofers, Shunyata mains units and PSI AVAA C20 bass traps. Tap a component to see it close up, with its base, its feet and its connections. Tap a cable to see what it joins and which cable it is.

## Files

- `page.html` is the source. It is a page fragment: a title, one style block, the markup and one script.
- `index.html` is the file GitHub Pages serves. `scripts/build.py` builds it from `page.html`. Do not edit it by hand.
- `.nojekyll` tells GitHub Pages to serve the files as they are.

## Change the page

```
$EDITOR page.html
./scripts/build.py
python3 -m http.server 8765 --bind 127.0.0.1
```

Open http://127.0.0.1:8765/ to check it, then commit `page.html` and `index.html` together. A push to `main` publishes.

## Limits

- Safari paints the whole window black above about 5,200 faces. The overview is at 5,221, of which about 2,400 are drawn. Count with `world.querySelectorAll('.f').length` after a change, and check in real Safari.
- The fonts load from Google Fonts. Without a network connection the page uses system fonts.
