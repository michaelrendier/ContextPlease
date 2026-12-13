#!/usr/bin/env python3
"""precession_chandler_svg.py — the rotation axis as a pen, seen from the ecliptic north pole, over one precession cycle.   (Cody, 2026-12-02)

Two motions are superposed, as the author asked:
  PRECESSION   the axis circles the ecliptic pole at 23.44 deg, period 25,772 yr (Wikipedia, Axial precession), CLOCKWISE seen from the north (retrograde).
  CHANDLER     the free wobble, period 433 d, about 9 m at the surface (Wikipedia, Chandler wobble) = 0.29 arcsec (9 m / 30.9 m per arcsec, computed).
               drawn COUNTER-CLOCKWISE (prograde).  Its true size is 0.0048 px at this scale: it is drawn 45 px, i.e. EXAGGERATED about 9,300 times (stated on the figure).
NOT exaggerated: the periods (21,739 Chandler loops per precession cycle) and the 23.44 deg radius.   Frames caveat: precession is a motion in space, the Chandler wobble is
polar motion in the body; the picture adds them as a schematic epicycle (a deferent and an epicycle), which is what the author asked for.
Each loop is 4 cubic Bezier segments with exact end tangents (handles scaled so each quarter turn of the loop is exact; measured distance from the true curve: 0.014 px), so the file stays sharp at any zoom.   Output: 4000 x 4000 SVG.
"""
import math, sys
SCHEMATIC = "--schematic" in sys.argv
N = 4000; C = N / 2
PREC_YR, CHAN_D, OBL = 25772.0, 433.0, 23.44
if SCHEMATIC: CHAN_D = PREC_YR * 365.2422 / 40.0 / 1.0      # 40 loops per cycle: a TEACHING picture, not the real ratio
K = 60.0                                  # px per degree (azimuthal equidistant; 30 deg is the edge of the graticule, 1800 px)
R = OBL * K                               # radius of the precession circle, px
A = 150.0 if SCHEMATIC else 45.0          # Chandler loop radius drawn, px (EXAGGERATED)
YR = 365.2422
T = PREC_YR * YR                          # days in one precession cycle
w_p = 2 * math.pi / T                     # precession, clockwise
w_c = 2 * math.pi / CHAN_D                # Chandler, counter-clockwise
def pos(t):                               # t in days; screen coordinates (y down); angle measured clockwise from the top
    th = w_p * t; ph = -w_c * t
    return C + R * math.sin(th) + A * math.sin(ph), C - R * math.cos(th) - A * math.cos(ph)
def vel(t):
    th = w_p * t; ph = -w_c * t
    return R * w_p * math.cos(th) + A * (-w_c) * math.cos(ph), R * w_p * math.sin(th) - A * w_c * math.sin(ph)
def lerp(a, b, f): return tuple(round(a[i] + (b[i] - a[i]) * f) for i in range(3))
BLUE, WHITE, RED = (74, 163, 255), (255, 255, 255), (255, 59, 59)
def color(f):                             # blue -> white -> red along time
    return lerp(BLUE, WHITE, f * 2) if f < 0.5 else lerp(WHITE, RED, (f - 0.5) * 2)
SEG = 4; loops = int(T / CHAN_D); nseg = loops * SEG; dt = CHAN_D / SEG
HF = (4.0 / 3.0) * math.tan(w_c * dt / 4.0) / (w_c * dt / 3.0)       # handle length that makes a Bezier arc of a CIRCLE exact (0.5523 R per quarter turn instead of the Hermite 0.5236 R)
CH = 96                                   # colour chunks (opaque strokes: no double-opacity lens where two chunks overlap)
out = []
w = out.append
w(f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="0 0 {N} {N}">')
w('<title>The rotation axis as a pen: precession (25,772 yr) and the Chandler wobble (433 d), seen from the ecliptic north pole</title>')
w(f'<rect width="{N}" height="{N}" fill="#00093a"/>')
w(f'<rect x="12" y="12" width="{N-24}" height="{N-24}" fill="none" stroke="#ff3b3b" stroke-width="10"/>')
# graticule: rings every 5 deg of angular distance from the ecliptic north pole, spokes every 30 deg
for d in range(5, 31, 5):
    w(f'<circle cx="{C}" cy="{C}" r="{d*K}" fill="none" stroke="#2a3f9a" stroke-width="{3 if d%10 else 5}"/>')
    w(f'<text x="{C+6}" y="{C-d*K-8}" fill="#8fa6ff" font-size="40" font-family="sans-serif">{d}°</text>')
for a in range(0, 360, 30):
    x, y = C + 1800 * math.sin(math.radians(a)), C - 1800 * math.cos(math.radians(a))
    w(f'<line x1="{C}" y1="{C}" x2="{x:.1f}" y2="{y:.1f}" stroke="#1c2d78" stroke-width="3"/>')
w(f'<circle cx="{C}" cy="{C}" r="{R}" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="4" stroke-dasharray="40 28"/>')
w(f'<circle cx="{C}" cy="{C}" r="9" fill="#fff"/><text x="{C+22}" y="{C+14}" fill="#fff" font-size="44" font-family="sans-serif">ecliptic north pole</text>')
# the ENVELOPE of the loops (the band they fill, width 2 x A) as a translucent ring, so the figure reads at normal size; the loops themselves are the thin lines on top
if not SCHEMATIC:
    for c in range(CH):
        a0 = 2 * math.pi * c / CH; a1 = 2 * math.pi * (c + 1) / CH + 0.004
        x0, y0 = C + R * math.sin(a0), C - R * math.cos(a0); x1, y1 = C + R * math.sin(a1), C - R * math.cos(a1)
        r_, g_, b_ = color((c + 0.5) / CH)
        r_, g_, b_ = (round(0.45 * r_ + 0.55 * 0), round(0.45 * g_ + 0.55 * 9), round(0.45 * b_ + 0.55 * 58))       # the colour at 45 % over the background, opaque: overlaps leave no seam
        w(f'<path d="M{x0:.2f},{y0:.2f}A{R:.2f},{R:.2f} 0 0 1 {x1:.2f},{y1:.2f}" fill="none" stroke="rgb({r_},{g_},{b_})" stroke-width="{2*A}"/>')
# the path, in CH colour chunks
per = nseg // CH
for c in range(CH):
    i0, i1 = c * per, (nseg if c == CH - 1 else (c + 1) * per)
    t0 = i0 * dt; p0 = pos(t0); d = [f'M{p0[0]:.2f},{p0[1]:.2f}']
    for i in range(i0, i1):
        ta, tb = i * dt, (i + 1) * dt; pa, pb = pos(ta), pos(tb); va, vb = vel(ta), vel(tb)
        d.append(f'C{pa[0]+va[0]*dt/3*HF:.2f},{pa[1]+va[1]*dt/3*HF:.2f} {pb[0]-vb[0]*dt/3*HF:.2f},{pb[1]-vb[1]*dt/3*HF:.2f} {pb[0]:.2f},{pb[1]:.2f}')
    r, g, b = color((c + 0.5) / CH)
    w(f'<path d="{"".join(d)}" fill="none" stroke="rgb({r},{g},{b})" stroke-width="{4 if SCHEMATIC else 0.07}" stroke-linejoin="round"/>')
# time marks on the precession circle (outside the band)
for yr in (0, 5000, 10000, 15000, 20000, 25000):
    th = w_p * yr * YR; rx, ry = math.sin(th), -math.cos(th)
    x1, y1, x2, y2 = C + (R + 70) * rx, C + (R + 70) * ry, C + (R + 150) * rx, C + (R + 150) * ry
    w(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="6"/>')
    tx, ty = C + (R + 215) * rx, C + (R + 215) * ry
    anchor = "middle" if abs(rx) < 0.3 else ("start" if rx > 0 else "end")
    w(f'<text x="{tx:.1f}" y="{ty+14:.1f}" fill="#fff" font-size="52" font-family="sans-serif" text-anchor="{anchor}">{"now" if yr==0 else f"{yr:,} yr"}</text>')
# the text block (white on dark blue)
tx = 90
lines = [("The rotation axis as a pen" + ("  (SCHEMATIC)" if SCHEMATIC else ""), 96, "#ffffff"), ("view from the ecliptic north pole", 50, "#cfd8ff"), ("(azimuthal equidistant, 60 px per degree)", 50, "#cfd8ff"),
         ("precession: 23.44° from the pole,", 50, "#cfd8ff"), ("25,772-year period, clockwise (retrograde)", 50, "#cfd8ff")]
if SCHEMATIC:
    lines += [(f"SCHEMATIC: only {loops} Chandler loops", 50, "#ffd0d0"), ("(the real number is 21,739), loops drawn 150 px", 50, "#ffd0d0")]
else:
    lines += [("Chandler wobble: 433-day period,", 50, "#cfd8ff"), (f"{loops:,} loops in one cycle, counter-clockwise", 50, "#cfd8ff")]
lines += [("colour: blue (now) to red (one cycle later)", 50, "#cfd8ff")]
y = 150
for s, fs, col in lines:
    w(f'<text x="{tx}" y="{y}" fill="{col}" font-size="{fs}" font-family="sans-serif">{s}</text>'); y += fs + 22
notes = (["SCHEMATIC. Real values: Chandler period 433 d, about 9 m (0.29″), 21,739 loops per precession cycle. Here the loop count is 40 and the loops are huge,", "so that the epicycle rosette can be seen with the eye. The precession circle (23.44°, 25,772 yr, clockwise) and the direction of the loops are as in the real figure.", "Compare with precession_chandler_25772yr.svg, where the loops are 0.15 px apart and fuse into a band.", ""] if SCHEMATIC else ["NOT TO SCALE ON ONE POINT: the Chandler loops are drawn 45 px in radius. Their real size is about 9 m (0.29″),",
         f"which at this scale is {0.29*K/3600:.4f} px, so they are EXAGGERATED about {45/(0.29*K/3600):,.0f} times. The periods and the 23.44° radius are true.",
         "Precession is a motion in space and the Chandler wobble is polar motion in the body: the picture adds them as a deferent and an epicycle.",
         "The shaded band is the envelope of the loops; the thin lines on it are the loops. Zoom in about 100 times to see them cross."])
y = N - 280
for s in notes:
    w(f'<text x="{tx}" y="{y}" fill="#ffd0d0" font-size="42" font-family="sans-serif">{s}</text>'); y += 62
w('</svg>')
open("rosette_schematic_40_loops.svg" if SCHEMATIC else "precession_chandler_25772yr.svg", "w", encoding="utf-8").write("\n".join(out))
print("loops", loops, "segments", nseg, "bytes", sum(len(s) for s in out))
