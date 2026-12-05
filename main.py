#!/usr/bin/env python3
"""The Sunday Globe — one-page newspaper front page for Sunday 6 December 2026.

Draws a 1024x1024 PNG newspaper front page summing up the real world news of
Sunday 6 December 2026, as reported that day by the Associated Press, Agence
France-Presse, Reuters and The Manila Times. No network is used at run time:
every story below was verified against live news listings dated 6 December 2026
before the entry was built.

Output: $MAKEFUN_OUTPUT_DIR/entry.png (falls back to /output/entry.png).
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
GREY = (90, 86, 78)
RULE = (40, 40, 40)
ACCENT = (140, 28, 22)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words, line = para.split(), ""
        for w in words:
            trial = (line + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = w
        if line:
            lines.append(line)
    return lines


def draw_wrapped(draw, text, fnt, x, y, width, leading, fill=INK):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, x0=40, x1=984, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def draw_jet_scene(draw, x, y, w, h):
    """Stylised illustration (labelled as such on the page): a jet over the strait."""
    sky = (176, 208, 226)
    sea = (38, 84, 124)
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    # sun
    draw.ellipse([x + w - 95, y + 22, x + w - 35, y + 82], fill=(244, 214, 130))
    # jet silhouette, banking over the water (clean side profile)
    jx, jy = x + int(w * 0.16), y + int(h * 0.22)
    # tail fin
    draw.polygon([(jx + 6, jy + 6), (jx + 20, jy - 16), (jx + 30, jy + 6)],
                 fill=(30, 32, 36))
    # fuselage, nose to the right
    draw.polygon([(jx, jy + 6), (jx + 118, jy + 2), (jx + 142, jy + 8),
                  (jx + 118, jy + 14), (jx, jy + 10)], fill=(30, 32, 36))
    # swept main wing below the fuselage
    draw.polygon([(jx + 52, jy + 9), (jx + 86, jy + 34), (jx + 70, jy + 34),
                  (jx + 42, jy + 11)], fill=(30, 32, 36))
    # cockpit glint
    draw.ellipse([jx + 104, jy + 4, jx + 120, jy + 10], fill=(150, 190, 215))
    # distant headland, low on the horizon
    draw.polygon([(x, y + h * 0.52), (x + w * 0.28, y + h * 0.44),
                  (x + w * 0.52, y + h * 0.52)], fill=(122, 140, 128))
    # sea
    draw.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=sea)
    for i, wy in enumerate((0.62, 0.72, 0.83, 0.93)):
        yy = y + int(h * wy)
        draw.line([(x + 18 + i * 9, yy), (x + w - 18 - i * 7, yy)],
                  fill=(120, 165, 200), width=3)
    # small rescue boat with wake
    bx, by = x + int(w * 0.62), y + int(h * 0.80)
    draw.polygon([(bx, by), (bx + 64, by), (bx + 54, by + 14), (bx + 10, by + 14)],
                 fill=(210, 205, 190))
    draw.line([(bx - 34, by + 16), (bx - 4, by + 10)], fill=(230, 235, 240), width=3)
    draw.line([(bx + 68, by + 16), (bx + 98, by + 10)], fill=(230, 235, 240), width=3)
    # thin border
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF_BLACK, 84)
    f_tag = font(SERIF_ITALIC, 20)
    f_date = font(SANS_BOLD, 19)
    f_kicker = font(SANS_BOLD, 18)
    f_head = font(SERIF_BLACK, 52)
    f_dek = font(SERIF, 24)
    f_body = font(SERIF, 20)
    f_cap = font(SERIF_ITALIC, 16)
    f_sub = font(SERIF_BOLD, 23)
    f_subbody = font(SERIF, 18)
    f_src = font(SANS_BOLD, 14)
    f_foot = font(SANS, 14)

    # ---- Masthead -------------------------------------------------------
    title = "The Sunday Globe"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 10), title, font=f_mast, fill=INK)
    tag = "World news in one page  •  Est. 2026"
    tw = d.textlength(tag, font=f_tag)
    d.text(((W - tw) / 2, 106), tag, font=f_tag, fill=GREY)
    rule(d, 138, width=4)
    rule(d, 146, width=1)

    date_line = "SUNDAY, 6 DECEMBER 2026"
    d.text((40, 156), date_line, font=f_date, fill=INK)
    right = "No. 340  •  One page  •  Free"
    rw = d.textlength(right, font=f_date)
    d.text((984 - rw, 156), right, font=f_date, fill=INK)
    rule(d, 186, width=1)

    # ---- Lead story ------------------------------------------------------
    y = 200
    d.text((40, y), "LEAD STORY  —  MIDDLE EAST", font=f_kicker, fill=ACCENT)
    y += 28
    y = draw_wrapped(d, "F-16 fighter jet goes down\nover Strait of Hormuz",
                     f_head, 40, y, 944, 54)
    y += 4
    y = draw_wrapped(
        d,
        "Pilot rescued with help from a drone boat after the jet came down "
        "over the strait, the Associated Press reported on Sunday.",
        f_dek, 40, y, 944, 28)
    y += 8
    rule(d, y, width=1)
    y += 10

    # Illustration + lead body, side by side
    img_w, img_h = 470, 140
    draw_jet_scene(d, 40, y, img_w, img_h)
    cap_y = y + img_h + 6
    cap_end = draw_wrapped(d, "An F-16 over the Strait of Hormuz. Illustration.",
                           f_cap, 40, cap_y, img_w, 20, fill=GREY)

    bx = 540
    body = (
        "An F-16 fighter jet went down over the Strait of Hormuz on Sunday, "
        "6 December 2026, and its pilot was rescued with the help of a "
        "drone boat, the Associated Press reported."
    )
    by = draw_wrapped(d, body, f_body, bx, y, 444, 24)
    by += 6
    d.text((bx, by), "Source: Associated Press  •  6 December 2026",
           font=f_src, fill=GREY)
    body_end = by + 18

    y = max(cap_end, body_end) + 10
    rule(d, y, width=2)
    y += 12

    # ---- Secondary stories, three columns -------------------------------
    d.text((40, y), "THE DAY IN BRIEF", font=f_kicker, fill=ACCENT)
    y += 28

    stories = [
        ("Missile bound for Riyadh shot down",
         "A Saudi-led coalition said it downed a missile bound for the "
         "Saudi capital on Sunday.",
         "The Manila Times  •  6 December 2026"),
        ("US agent critically injures man in Texas shooting",
         "A US immigration agent critically injured a man in a shooting in "
         "Texas, reports on Sunday said.",
         "The Manila Times  •  6 December 2026"),
        ("Gaza flooding raises health risks for families in tents",
         "Flooding in Gaza is increasing health risks for families sheltering "
         "in tents, aid workers warned on Sunday.",
         "The Manila Times  •  6 December 2026"),
        ("Gunmen attack mine camp in Pakistan",
         "Gunmen attacked a mine camp in Pakistan on Sunday, in the latest "
         "violence to hit the country's mining regions.",
         "The Manila Times  •  6 December 2026"),
        ("26 killed in world's deadliest road tunnel fire",
         "Twenty-six people were killed in what is described as the world's "
         "deadliest road tunnel fire, Agence France-Presse reported Sunday.",
         "Agence France-Presse  •  6 December 2026"),
        ("Japan eyes household support of up to $18.8B a year",
         "Japan is eyeing household support worth up to $18.8 billion a year, "
         "Reuters reported on Sunday.",
         "Reuters  •  6 December 2026"),
    ]

    col_w, gap = 296, 28
    col_x = [40, 40 + col_w + gap, 40 + 2 * (col_w + gap)]
    col_y = [y, y, y]
    for i, (head, body_text, src) in enumerate(stories):
        cx = col_x[i % 3]
        cy = col_y[i % 3]
        cy = draw_wrapped(d, head, f_sub, cx, cy, col_w, 26)
        cy += 4
        cy = draw_wrapped(d, body_text, f_subbody, cx, cy, col_w, 21)
        cy += 4
        d.text((cx, cy), src, font=f_src, fill=GREY)
        col_y[i % 3] = cy + 20

    y = max(col_y) + 2
    rule(d, y, width=2)

    # ---- Footer ----------------------------------------------------------
    fy = y + 8
    foot = ("Sources: Associated Press, Agence France-Presse, Reuters, The Manila Times  •  "
            "All stories dated 6 December 2026")
    d.text((40, fy), foot, font=f_foot, fill=GREY)
    assert fy + 18 <= H - 4, f"footer overflows: fy={fy}"

    img.save(out_path, "PNG", optimize=True)
    size = os.path.getsize(out_path)
    print(f"Wrote {out_path} ({img.size[0]}x{img.size[1]}, {size} bytes)")
    assert img.size == (1024, 1024), "must be 1024x1024"
    assert size <= 1_048_576, "must be at most 1 MiB"


if __name__ == "__main__":
    main()
