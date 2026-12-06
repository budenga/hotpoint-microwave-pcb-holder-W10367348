# Microwave PCB holder (replacement for W10367348)

Parametric FreeCAD model of a 3D-printable replacement for the plastic holder **W10367348** (`>PPO GF20<`), which carries the control/power PCB (W10577756) in a Hotpoint (Whirlpool group) microwave.

## Why this exists

After about 5 years of use, my microwave started giving off a strange, toxic-smelling odour. Looking for the source, I opened it and found this holder falling apart inside: cracked, crumbling, and rubbery to the touch where it was breaking down, instead of rigid.

I don't know the cause. It may be a manufacturing defect, but I can't confirm that, and heat or something else could also be to blame.

The holder is not sold separately. I only found it pictured as part of the complete PCB module (481010577756), so I designed a replacement to print.

If your microwave smells like this, stop using it and unplug it until you find the cause.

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
- **Final part:** see [Material](#material).

Check before the final print: screw diameter and length (the pilot hole is 2.8 mm, about 6.5 mm deep), bracket alignment with the outer cover, and the end hook in the square hole of the inner sheet.

## Material

Use **flame-retardant polycarbonate (PC-FR) rated UL 94 V-0**. The part holds a mains-powered board, so it must insulate, resist heat and not feed a fire.

- The V-0 rating should apply at the thickness of this part: walls are mostly 2 mm, snap arms 1.6 mm and the small end ribs 1 mm.
- Choose the highest heat deflection temperature (HDT) you can print. I have not measured the temperature inside the oven at this spot.
- Dry the filament and use an enclosed printer, following the manufacturer's settings.

Examples, with values from the manufacturers' data sheets (I have not tested either):

| Filament | UL 94 | HDT at 0.45 MPa | HDT at 1.8 MPa |
|---|---|---|---|
| [Jabil PC 1500 FR](https://cdn.shopify.com/s/files/1/0789/2979/files/Jabil_PC_1500_FR_TDS_DIGITAL_03.pdf) | V-0 down to 1 mm | 131 °C | 118 °C |
| [Polymaker PolyMax PC-FR](https://polymaker.com/wp-content/uploads/TDS_Polymaker_PolyMax-PC-FR_V5.5_2026-01-06_EN.pdf) | V-0 (check thickness) | 110 °C | 107 °C |

**Do not use** for the final part: PLA, PETG, or ordinary ABS, ASA or PC without a V-0 rating, nor any carbon-fibre filament, which can be conductive. A V-0 filament does not make the printed part certified.

Before fitting the new part, check that the fan works and the vents are clear, in case heat damaged the original.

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
