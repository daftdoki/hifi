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

## Looks

The page has eleven colour looks. The menu at the foot of the page chooses one, and the browser remembers the choice.

A link can also choose the look:

- `?look=backdraft` on a normal web address.
- `#backdraft` where a query string does not reach the page, such as inside an embedding viewer.

The names are `business` (the default), `business-light`, `backdraft`, `afterburn`, `livery`, `ember`, `neon`, `overdrive`, `synthwave`, `chroma` and `acid`. An unknown name falls back to `business`.

`?frame=line` draws the section frames as a plain 2 px line with corner brackets. The default is the cut-corner frame.

`?chair=light`, `?chair=shell`, `?chair=ottoman`, `?chair=leaf` or `?chair=leafott` chooses one of the five other listening chairs. The default is `lightott`, the light-line lounge with its ottoman. The menu at the foot of the page does the same.

`?detail=low` or `?detail=full` fixes the detail level. Without it the page watches its own speed: when panning runs under 30 frames a second, or scene redraws stall, it steps down a level (no animations and glows, then a coarser drawing, then flat colour on small faces) and shows a "Low detail" button by Reset that restores full detail.

A look is a `data-look` value on the root element. Its colours are a token block in the stylesheet, and the `LOOKS` table in the script holds what the scene needs: the chair's light colour and any connection colours that move.

## Limits

- Safari paints the whole window black above about 5,200 faces. The overview is at 5,221, of which about 2,400 are drawn. Count with `world.querySelectorAll('.f').length` after a change, and check in real Safari.
- The fonts load from Google Fonts. Without a network connection the page uses system fonts.
