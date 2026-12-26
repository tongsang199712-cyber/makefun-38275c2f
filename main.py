"""Wordless rescue: a tiny hamster hauls a giant croissant across a counter.
PIL only, offline, no text in the picture."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
def p(x, y): return (x * S, y * S)
def box(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]

def croissant(d, cx, cy, scale=1.0, angle=-8):
    """Layered crescent: overlapping golden segments along an arc."""
    segs = [(-2.6, 40), (-1.95, 64), (-1.3, 88), (-0.65, 108), (0.0, 120),
            (0.65, 108), (1.3, 88), (1.95, 64), (2.6, 40)]
    rad = math.radians(angle)
    for off, r in segs:
        lx = off * 79 * scale
        # crescent: tapered tips curl upward, fat middle sags lowest
        ly = (abs(off) ** 1.8) * -10 * scale + 8 * scale
        x = cx + lx * math.cos(rad) - ly * math.sin(rad)
        y = cy + lx * math.sin(rad) + ly * math.cos(rad)
        rr = r * scale
        d.ellipse(box(x-rr*0.86, y-rr*0.94, x+rr*0.86, y+rr*0.94),
                  fill=(222, 150, 72), outline=(166, 98, 40), width=int(6*scale)*S)
        d.ellipse(box(x-rr*0.54, y-rr*0.7, x+rr*0.34, y+rr*0.08), fill=(244, 186, 104))
        d.arc(box(x-rr*0.8, y-rr*0.66, x+rr*0.8, y+rr*0.66), start=200, end=330,
              fill=(255, 220, 160), width=int(7*scale)*S)
    # flaky score lines on the fat middle
    for off in (-0.65, 0.0, 0.65):
        lx, ly = off*92*scale, -52*scale
        x = cx + lx*math.cos(rad) - ly*math.sin(rad)
        y = cy + lx*math.sin(rad) + ly*math.cos(rad)
        d.arc(box(x-52*scale, y-30*scale, x+52*scale, y+44*scale), start=195, end=345,
              fill=(176, 106, 44), width=int(6*scale)*S)

def main():
    random.seed(3827)
    img = Image.new("RGB", (W, W), (246, 226, 196))
    d = ImageDraw.Draw(img, "RGBA")
    # bakery wall: cream tiles
    for y in range(0, 640, 8):
        t = y / 640
        d.rectangle(box(0, y, 1024, y+8), fill=(int(248-18*t), int(230-22*t), int(202-26*t)))
    for x in range(0, 1024, 128):
        d.line([p(x, 0), p(x, 640)], fill=(226, 200, 168), width=4*S)
    for y in range(0, 640, 106):
        d.line([p(0, y), p(1024, y)], fill=(226, 200, 168), width=4*S)
    # arched window with morning sun, top-left
    d.pieslice(box(70, 40, 380, 350), start=180, end=360, fill=(255, 240, 196), outline=(176, 132, 88), width=12*S)
    d.rectangle(box(70, 195, 380, 470), fill=(255, 240, 196), outline=(176, 132, 88), width=12*S)
    d.ellipse(box(112, 96, 196, 180), fill=(255, 204, 92))
    d.line([p(225, 48), p(225, 470)], fill=(176, 132, 88), width=9*S)
    d.line([p(70, 330), p(380, 330)], fill=(176, 132, 88), width=9*S)
    d.polygon([p(90,470), p(170,380), p(270,470)], fill=(196, 168, 128))
    d.polygon([p(230,470), p(320,398), p(372,470)], fill=(176, 148, 112))
    # hanging pendant lamps
    for cx in (600, 850):
        d.line([p(cx, 0), p(cx, 96)], fill=(90, 64, 44), width=6*S)
        glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse(box(cx-170, 40, cx+170, 380), fill=(255, 204, 120, 80))
        img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(40*S))).convert("RGB"), (0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        d.polygon([p(cx-78, 176), p(cx+78, 176), p(cx+34, 96), p(cx-34, 96)], fill=(84, 118, 110), outline=(54, 82, 76))
        d.ellipse(box(cx-26, 168, cx+26, 208), fill=(255, 224, 150))
    # shelf with jars (plain, no labels/text) top-right
    d.rectangle(box(560, 330, 992, 350), fill=(150, 104, 66))
    for x, c, h in [(586,(232,150,90),96),(664,(196,96,84),78),(736,(240,210,150),104),(822,(150,180,150),84),(898,(220,170,120),96)]:
        d.rounded_rectangle(box(x, 330-h, x+62, 330), radius=10*S, fill=c, outline=(120, 86, 56), width=4*S)
        d.rectangle(box(x+8, 330-h-16, x+54, 330-h+2), fill=(110, 76, 48))
    # kitchen counter: wooden top + cabinet front
    d.rectangle(box(0, 648, 1024, 1024), fill=(168, 116, 72))
    d.rectangle(box(0, 618, 1024, 668), fill=(196, 142, 92))
    d.rectangle(box(0, 618, 1024, 634), fill=(226, 178, 124))
    for x in range(-60, 1120, 150):
        d.line([p(x, 668), p(x-90, 1024)], fill=(140, 94, 56, 160), width=5*S)
    for x in (150, 500, 850):  # cabinet doors + knobs
        d.rounded_rectangle(box(x-130, 724, x+130, 972), radius=14*S, outline=(128, 84, 50), width=7*S)
        d.ellipse(box(x-13, 748, x+13, 774), fill=(96, 62, 38))
    # sun patch on counter
    d.polygon([p(120,634), p(430,634), p(620,860), p(240,860)], fill=(255, 232, 170, 64))

    # scale props: jam jar + teacup behind the action
    jx, jy = 952, 618
    d.rounded_rectangle(box(jx-56, jy-150, jx+56, jy), radius=16*S, fill=(196, 52, 66), outline=(140, 34, 48), width=5*S)
    d.ellipse(box(jx-40, jy-132, jx-8, jy-40), fill=(226, 96, 110))
    d.rectangle(box(jx-60, jy-176, jx+60, jy-146), fill=(232, 196, 110), outline=(176, 140, 70), width=4*S)
    for i in range(4):  # gingham lid checks
        d.line([p(jx-60+i*30, jy-176), p(jx-60+i*30, jy-146)], fill=(196, 90, 80), width=6*S)
    cx2, cy2 = 92, 618
    d.pieslice(box(cx2-56, cy2-142, cx2+56, cy2+14), start=0, end=180, fill=(250, 248, 242), outline=(170, 160, 148), width=5*S)
    d.ellipse(box(cx2-56, cy2-104, cx2+56, cy2-72), fill=(146, 88, 52), outline=(170, 160, 148), width=5*S)
    d.arc(box(cx2+40, cy2-88, cx2+92, cy2-30), start=270, end=90, fill=(170, 160, 148), width=11*S)
    d.ellipse(box(cx2-92, cy2-6, cx2+92, cy2+18), fill=(238, 232, 220), outline=(170, 160, 148), width=4*S)
    for k in range(2):  # tea steam
        pts = [(cx2-24+k*44+12*math.sin(t*0.8+k), cy2-124-t*16) for t in range(7)]
        d.line([p(*q) for q in pts], fill=(255, 255, 255, 170), width=8*S, joint="curve")

    # ---- giant croissant on a little sled of parchment, right side ----
    gx, gy = 636, 496
    d.ellipse(box(gx-300, gy+104, gx+310, gy+158), fill=(110, 66, 36, 110))  # shadow
    d.polygon([p(gx-296, gy+112), p(gx+306, gy+96), p(gx+272, gy+140), p(gx-262, gy+152)],
              fill=(250, 240, 218), outline=(214, 192, 156))                # parchment
    croissant(d, gx, gy, scale=1.0, angle=-6)
    # rope harness: two snug bands over the fat middle (front arc only)
    for off in (-40, 34):
        d.arc(box(gx+off-78, gy-126, gx+off+78, gy+128), start=148, end=392,
              fill=(150, 104, 62), width=12*S)
        d.arc(box(gx+off-78, gy-126, gx+off+78, gy+128), start=148, end=392,
              fill=(196, 150, 96), width=5*S)

    # ---- tiny hamster, left, leaning into the haul ----
    hx, hy = 296, 566   # body centre; feet near counter line 640ish
    d.ellipse(box(hx-96, hy+62, hx+120, hy+102), fill=(110, 66, 36, 110))
    # rope from harness to hamster's paws (taut, two strands)
    paw = (hx+86, hy+6)
    for dy in (-14, 16):
        d.line([p(gx-128, gy-16+dy), p(paw[0]+8, paw[1]+dy*0.5)], fill=(150, 104, 62), width=10*S)
        d.line([p(gx-128, gy-16+dy), p(paw[0]+8, paw[1]+dy*0.5)], fill=(196, 150, 96), width=5*S)
    # back leg braced, front leg stepping
    d.line([p(hx-34, hy+44), p(hx-84, hy+86)], fill=(196, 132, 84), width=30*S)
    d.ellipse(box(hx-116, hy+76, hx-56, hy+100), fill=(240, 196, 160), outline=(196, 140, 100), width=4*S)
    d.line([p(hx+30, hy+48), p(hx+74, hy+80)], fill=(196, 132, 84), width=30*S)
    d.ellipse(box(hx+56, hy+72, hx+118, hy+96), fill=(240, 196, 160), outline=(196, 140, 100), width=4*S)
    # round body leaning forward (toward left = direction of travel)
    d.ellipse(box(hx-96, hy-84, hx+92, hy+74), fill=(232, 164, 104), outline=(186, 120, 70), width=6*S)
    d.ellipse(box(hx-78, hy-30, hx+52, hy+70), fill=(250, 232, 204))       # cream belly
    d.pieslice(box(hx-96, hy-84, hx+92, hy+74), start=150, end=320, fill=(206, 132, 78))  # saddle patch
    # head at front-left, cheek pouch bulging with effort
    ex, ey = hx-78, hy-62
    d.ellipse(box(ex-66, ey-58, ex+66, ey+62), fill=(238, 178, 118), outline=(186, 120, 70), width=6*S)
    d.ellipse(box(ex-58, ey+2, ex+30, ey+60), fill=(250, 232, 204))        # muzzle/cheek
    # ears
    for dx, dy in [(-38, -52), (30, -58)]:
        d.ellipse(box(ex+dx-24, ey+dy-24, ex+dx+24, ey+dy+24), fill=(232, 164, 104), outline=(186, 120, 70), width=5*S)
        d.ellipse(box(ex+dx-12, ey+dy-12, ex+dx+12, ey+dy+12), fill=(248, 184, 176))
    # squeezed-shut eye, straining brow, gritted mouth, nose, whiskers
    d.arc(box(ex-44, ey-30, ex-8, ey+2), start=200, end=345, fill=(70, 44, 30), width=8*S)
    d.line([p(ex-48, ey-44), p(ex-10, ey-32)], fill=(120, 76, 44), width=9*S)
    d.ellipse(box(ex-70, ey+18, ex-44, ey+40), fill=(232, 120, 128), outline=(190, 84, 94), width=4*S)
    d.rounded_rectangle(box(ex-40, ey+34, ex+2, ey+54), radius=6*S, fill=(255, 252, 246), outline=(160, 120, 90), width=4*S)
    d.line([p(ex-19, ey+34), p(ex-19, ey+54)], fill=(160, 120, 90), width=4*S)
    for i, dy in enumerate((-6, 6, 18)):
        d.line([p(ex-58, ey+28+dy*0.4), p(ex-118, ey+16+dy)], fill=(250, 246, 238, 220), width=4*S)
    # sweat drops flying off
    for dx, dy, r in [(-96, -84, 15), (-128, -40, 12), (-70, -122, 11)]:
        d.polygon([p(ex+dx, ey+dy-r*1.7), p(ex+dx-r*0.8, ey+dy+r*0.4), p(ex+dx+r*0.8, ey+dy+r*0.4)], fill=(120, 200, 245))
        d.ellipse(box(ex+dx-r, ey+dy-r*0.4, ex+dx+r, ey+dy+r*1.1), fill=(120, 200, 245))
    # arms stretched back gripping the rope over its shoulder
    d.line([p(hx+18, hy-6), p(paw[0], paw[1]-12)], fill=(206, 140, 88), width=26*S)
    d.line([p(hx+26, hy+24), p(paw[0]+4, paw[1]+18)], fill=(196, 132, 84), width=26*S)
    for dx, dy in [(0, -14), (8, 16)]:
        d.ellipse(box(paw[0]+dx-17, paw[1]+dy-15, paw[0]+dx+17, paw[1]+dy+15),
                  fill=(248, 206, 172), outline=(196, 140, 100), width=4*S)
    # little red rescue scarf trailing behind (the 'rescue' cue)
    d.polygon([p(hx-30, hy-78), p(hx+44, hy-58), p(hx+40, hy-30), p(hx-34, hy-48)], fill=(206, 70, 60), outline=(160, 48, 42))
    d.polygon([p(hx+38, hy-48), p(hx+86, hy-72), p(hx+124, hy-66), p(hx+88, hy-44), p(hx+52, hy-30)], fill=(220, 86, 72), outline=(160, 48, 42))

    # crumb trail behind croissant + scattered flakes
    for i in range(26):
        x = 430 + i*22 + random.uniform(-8, 8)
        y = 648 + random.uniform(-4, 26) + (i % 3) * 8
        r = random.uniform(4, 11)
        d.ellipse(box(x-r, y-r*0.7, x+r, y+r*0.7), fill=(222, 160, 88), outline=(176, 112, 52), width=2*S)
    for i in range(14):
        x, y = random.uniform(180, 940), random.uniform(656, 716)
        d.ellipse(box(x-5, y-3, x+5, y+3), fill=(236, 182, 110))
    # motion / effort lines near feet
    for yy in (612, 640):
        d.line([p(96, yy), p(168, yy)], fill=(150, 100, 60, 160), width=6*S)
    # warm vignette
    vig = Image.new("L", (W, W), 0)
    ImageDraw.Draw(vig).ellipse(box(-240, -240, 1264, 1264), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(80*S))
    img = Image.composite(img, Image.new("RGB", (W, W), (120, 76, 44)), vig)
    img = img.resize((1024, 1024), Image.LANCZOS)
    out = "/output/entry.png" if os.path.isdir("/output") else "output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, optimize=True)
    print(out)

if __name__ == "__main__":
    main()
