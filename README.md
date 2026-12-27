# Candle

![Five candles on a brass stand, drawn with letters](preview.gif)

Five candles on a brass stand are lit one by one, burn together, and are blown out.

[Watch the reel on Instagram](https://www.instagram.com/reel/DhcMCJdCJ6h/)

## Run it

1. Install [Python](https://www.python.org/downloads/).
2. On this page press **Code**, then **Download ZIP**, and unzip it.
3. Open a terminal in the unzipped folder and run:

```
pip install -r requirements.txt
python codecratu.py
```

The picture is 180 letters wide and 98 high, so make the terminal full screen and zoom out (Ctrl and minus) until it fits. Press Ctrl+C to stop.

Use a terminal that shows full colour, such as Windows Terminal, iTerm2 or the one in VS Code.

## How it is made

1. The screen is a grid of 180 x 98 cells. Every cell has one letter and one colour.
2. The stand, the wax, the holly and the glass drops are painted once. Every cell also remembers which way its surface is facing.
3. `lit_by()` works out how much light each flame alone would throw on every cell. This also happens only once.
4. `draw(t)` adds up the light of the flames that are burning at second `t`, so the picture gets brighter with every candle.
5. `flame()` decides how tall a flame is and how far it leans. Blowing it out bends it over and shrinks it, and then smoke rises from the wick.
6. Bright cells get heavy letters like `@` and dark cells get light ones like `.`, which is what `RAMP` is for.

## Try changing

- The last two numbers of each line in `CANDLES`: the second it is lit and the second it is blown out
- The colours in `GOLD`, `WAX`, `RED`, `LEAF` and `GLASS`
- The letters in `RAMP`

More reels: [@codecratu on Instagram](https://www.instagram.com/codecratu/)

© 2026 codecratu. Free to run and learn from. Please do not repost.
