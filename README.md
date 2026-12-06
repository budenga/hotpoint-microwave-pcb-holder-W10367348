# Microwave PCB holder (replacement for W10367348)

Parametric FreeCAD model of a 3D-printable replacement for the plastic holder **W10367348** (`>PPO GF20<`), which carries the control/power PCB (W10577756) in a Hotpoint (Whirlpool group) microwave. I could not find the part for sale on its own.

![Preview, top and underside](preview.png)

The original holder (top) and the PCB it carries (bottom):

![Original holder and PCB](original_holder_and_pcb.jpg)

> [!WARNING]
> **Status: not yet printed or test-fitted.** Some dimensions were measured on the original part, others were estimated from photos (about ±0.5–1 mm).
>
> This part holds a mains-powered PCB inside a microwave oven. The high-voltage capacitor can hold a **lethal charge even when unplugged**. Do not work inside unless you know how to discharge it safely. This is an unofficial, uncertified part: use at your own risk.

## Files

| File | What it is |
|---|---|
| `pcb_holder_W10367348.stl` | Mesh for printing |
| `pcb_holder_W10367348.step` | Solid for other CAD tools |
| `pcb_holder_W10367348.FCStd` | FreeCAD model; edit the values in spreadsheet `p` |
| `build_holder.py` | Script that generates the three files above |

Each parameter in the spreadsheet has a source: `MEASURED`, `PHOTO` (estimated from photos), `DESIGN` or `DERIVED`. Some small feature positions are fixed numbers in the script, also taken from photos.

## Differences from the original

- The four tall PCB clips are replaced by snap arms that bend in the layer plane, which suits FDM printing.
- The floor is closed: the moulding windows are gone.
- PCB supports are 4.5 mm high (3.5 mm on the original), to clear the 4 mm solder pins.
- The screw boss is solid down to the underside, with a blind hole.

## Printing

- Size: about 80 × 217 × 35 mm.
- Orientation: floor down, hooks up. Supports are needed under the floor, in the bracket window and under the L-hooks.
- **Fit test:** PLA is fine, but never power the oven with it.
- **Final part:** flame-retardant PC rated **UL 94 V-0**, without carbon fibre (it can be conductive). Check the filament's heat deflection temperature: the original part was cracked and warped, possibly by heat.

Check before the final print: screw diameter and length (the pilot hole is 2.8 mm, about 6.5 mm deep), bracket alignment with the outer cover, and the end hook in the square hole of the inner sheet.

## Rebuilding

From the repository folder, on macOS:

```bash
/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd -c "exec(open('build_holder.py').read())"
```

The script also checks orientation, solid validity and interference with a reference PCB.

## License

Copyright (c) 2026 budenga. Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); full text in [LICENSE](LICENSE).

You may print, share and modify this for free, as long as you give credit, link to the license and say what you changed. **Commercial use is not allowed, including selling the files or printed parts.**

---

Not affiliated with or endorsed by Hotpoint or Whirlpool. Names and part numbers are used only to identify the part.
