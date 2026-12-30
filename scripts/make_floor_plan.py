# Usage: uv run --with ezdxf python scripts/make_floor_plan.py floor-plan.dxf
# Draws a made-up one-floor studio plan, 12 x 8 m in millimetres, set up to print on A3 at 1:50, as an R2000 DXF.
# files/floor-plan.dwg is that DXF, turned into an AutoCAD 2000 drawing: dxf2dwg -y --as r2000 -o floor-plan.dwg floor-plan.dxf
# (LibreDWG 0.15).
import sys

import ezdxf
from ezdxf import units
from ezdxf.enums import TextEntityAlignment as A


def floor_plan(path):
    doc = ezdxf.new("R2000", units=units.MM)
    doc.styles.add("PLAN", font="arial.ttf")
    msp = doc.modelspace()
    for name, color in (("WALLS", 7), ("DOORS", 30), ("WINDOWS", 5), ("FURNITURE", 8), ("TEXT", 7), ("DIMENSIONS", 3), ("FRAME", 7)):
        doc.layers.add(name, color=color)

    def box(x, y, w, h, layer):
        corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        for start, end in zip(corners, corners[1:] + corners[:1]):
            msp.add_line(start, end, dxfattribs={"layer": layer})

    def text(value, x, y, size, align=A.MIDDLE_CENTER):
        msp.add_text(value, height=size, dxfattribs={"layer": "TEXT", "style": "PLAN"}).set_placement((x, y), align=align)

    def wall(x, y, w, h):
        msp.add_solid([(x, y), (x + w, y), (x, y + h), (x + w, y + h)], dxfattribs={"layer": "WALLS", "color": 8})
        box(x, y, w, h, "WALLS")

    def window_h(x, y, w, t):
        box(x, y, w, t, "WINDOWS")
        msp.add_line((x, y + t / 2), (x + w, y + t / 2), dxfattribs={"layer": "WINDOWS"})

    def window_v(x, y, h, t):
        box(x, y, t, h, "WINDOWS")
        msp.add_line((x + t / 2, y), (x + t / 2, y + h), dxfattribs={"layer": "WINDOWS"})

    # outer walls, 250 thick, with openings: windows at top and left, front door at the bottom
    for x, w in ((0, 1500), (3900, 3600), (9900, 2100)):
        wall(x, 7750, w, 250)
    window_h(1500, 7750, 2400, 250); window_h(7500, 7750, 2400, 250)
    for y, h in ((250, 950), (3000, 4750)):
        wall(0, y, 250, h)
    window_v(0, 1200, 1800, 250)
    wall(11750, 250, 250, 7500)
    wall(0, 0, 5400, 250); wall(6400, 0, 5600, 250)
    # inner walls, 120 thick
    wall(250, 3600, 2950, 120); wall(4100, 3600, 1100, 120)
    wall(5200, 3600, 120, 4150)
    wall(5320, 3600, 1300, 120); wall(7520, 3600, 4230, 120)
    wall(8400, 250, 120, 1400); wall(8400, 2550, 120, 1050)

    def door(hinge, radius, start, end, leaf):
        d = {"layer": "DOORS"}
        msp.add_line(hinge, leaf, dxfattribs=d)
        msp.add_arc(hinge, radius, start, end, dxfattribs=d)
    door((5400, 250), 1000, 0, 90, (5400, 1250))
    door((3200, 3720), 900, 0, 90, (3200, 4620))
    door((6620, 3720), 900, 0, 90, (6620, 4620))
    door((8520, 1650), 900, 0, 90, (9420, 1650))

    f = "FURNITURE"
    box(700, 6500, 1800, 800, f); box(3000, 6500, 1800, 800, f)
    for cx in (1600, 3900):
        msp.add_circle((cx, 6150), 240, dxfattribs={"layer": f})
    box(7300, 5300, 2800, 1200, f)
    for cx in (7900, 8700, 9500):
        msp.add_circle((cx, 6800), 220, dxfattribs={"layer": f}); msp.add_circle((cx, 5000), 220, dxfattribs={"layer": f})
    box(450, 500, 800, 2000, f); box(2600, 400, 1800, 700, f)
    box(9900, 400, 1700, 600, f)
    msp.add_circle((10900, 2900), 380, dxfattribs={"layer": f})
    for cx in (10300, 11500):
        msp.add_circle((cx, 2900), 160, dxfattribs={"layer": f})

    for name, area, x, y in (("STUDIO", "19.9 m2", 2700, 5250), ("MEETING ROOM", "25.9 m2", 9250, 4350), ("RECEPTION", "27.3 m2", 4500, 2350), ("KITCHEN", "10.8 m2", 10450, 1950)):
        text(name, x, y, 230); text(area, x, y - 330, 160)

    # dimensions drawn as lines, slashes and text, which every reader shows the same way
    def dim(p1, p2, label):
        d = {"layer": "DIMENSIONS"}
        (x1, y1), (x2, y2) = p1, p2
        flat = y1 == y2
        msp.add_line(p1, p2, dxfattribs=d)
        for x, y in (p1, p2):
            msp.add_line((x - 90, y - 90), (x + 90, y + 90), dxfattribs=d)
            msp.add_line((x, 8100), (x, y + 120), dxfattribs=d) if flat else msp.add_line((-100, y), (x - 120, y), dxfattribs=d)
        at = ((x1 + x2) / 2, y1 + 150) if flat else (x1 - 150, (y1 + y2) / 2)
        msp.add_text(label, height=180, rotation=0 if flat else 90, dxfattribs={"layer": "DIMENSIONS", "style": "PLAN"}).set_placement(at, align=A.MIDDLE_CENTER)
    dim((0, 8500), (5200, 8500), "5200"); dim((5200, 8500), (12000, 8500), "6800"); dim((0, 9000), (12000, 9000), "12000")
    dim((-500, 0), (-500, 3600), "3600"); dim((-500, 3600), (-500, 8000), "4400"); dim((-1000, 0), (-1000, 8000), "8000")

    box(-1800, -2300, 14600, 12000, "FRAME")
    box(6800, -2300, 6000, 1500, "FRAME")
    msp.add_line((6800, -1500), (12800, -1500), dxfattribs={"layer": "FRAME"})
    text("Maple Street Studio: ground floor", 7000, -1150, 230, A.MIDDLE_LEFT)
    text("Drawing A-101    Scale 1:50 at A3    14 March 2026", 7000, -1900, 160, A.MIDDLE_LEFT)
    doc.set_modelspace_vport(height=13000, center=(5500, 3700))
    # The page setup of the model tab: everything, in the middle of an A3 sheet across, at 1:50.
    for name, value in {
        "paper_size": "ISO_A3_(420.00_x_297.00_MM)", "paper_width": 420, "paper_height": 297, "plot_paper_units": 1,
        "left_margin": 5, "right_margin": 5, "top_margin": 5, "bottom_margin": 5,
        "plot_type": 1, "plot_layout_flags": 1024 + 16 + 4, "standard_scale_type": 25, "unit_factor": 1 / 50,
        "scale_numerator": 1, "scale_denominator": 50,
    }.items():
        msp.dxf_layout.dxf.set(name, value)
    errors = doc.audit().errors
    assert not errors, errors
    doc.saveas(path)


if __name__ == "__main__":
    floor_plan(sys.argv[1])
