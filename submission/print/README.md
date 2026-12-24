# Tabletop model of a shared digester

A display model for the pitch: three neighbour bins, a cut-open digester with the waste layers, and the flame from the app. It is about 170 x 120 mm and 145 mm tall.

![Computer picture of the model](preview.png)

**Display only.** It is not gas-tight. Never put food waste, gas or a real flame in it. It is not to scale and is not an engineering design.

## Print

Files are in `stl/`, in millimetres, already lying the right way up. Each fits on a 180 x 180 mm printer.

| Files | Colour | Copies |
|---|---|---|
| 01 base | Dark green, then change to mint at 5.0 mm height for the name and paths | 1 |
| 02 tank, 03 roof, 07 flame | Dark green | 1 each |
| 04 layer, 11 fill half, 11 fill full | Light green | 1 each |
| 05 layer, 09 flame | Mint | 1 each |
| 06 layer, 08 flame | Teal | 1 each |
| 10 bin | Dark green | 3 |
| 11 fill over | Orange | 1 |

Suggested start: PLA, 0.2 mm layers, 15% infill. Turn supports on for the roof only. With one colour of filament, print everything and paint it.

Print one bin and one fill first. If the fill is too tight, raise `FIT` in `make_model.py` and make the files again.

## Put together

1. Glue the tank and three bins into the shallow seats on the base, with the tank opening facing the name.
2. Drop the layers into the tank from above: green, mint, teal.
3. Put a fill in each bin. The orange one stands above the rim: that bin is overfilled.
4. Place the roof on the tank, with the openings lined up. Leave it unglued so it lifts off.
5. Glue the teal and mint flames to the front of the dark flame, then push its tab into the roof.

## Change it

Edit the sizes in `make_model.py`, then run the command at the top of that file. It checks that every part is a closed solid, that parts do not collide, and that the layers fit in through the top.
