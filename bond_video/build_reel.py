import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
FPS = 30
TEMPO = 1.24  # Crisp 1-minute Reels pacing

IMG_FRONT = r"C:\Users\pushpam\.gemini\antigravity\brain\68c291ba-8369-4a5a-b95e-d91f269c0841\bond_ref_1796458587494.jpg"
IMG_SIDE = r"C:\Users\pushpam\.gemini\antigravity\brain\68c291ba-8369-4a5a-b95e-d91f269c0841\scene6_london_agent_side_angle_1796486582342.jpg"

OUT_DIR = "bond_video"
OV_DIR = os.path.join(OUT_DIR, "overlays")
CLIP_DIR = os.path.join(OUT_DIR, "clips")
AUDIO_DIR = os.path.join(OUT_DIR, "audio")
os.makedirs(OV_DIR, exist_ok=True)
os.makedirs(CLIP_DIR, exist_ok=True)

def load_font(size, bold=False, mono=False):
    candidates = []
    if mono:
        candidates = [
            r"C:\Windows\Fonts\consolab.ttf" if bold else r"C:\Windows\Fonts\consola.ttf",
            r"C:\Windows\Fonts\lucon.ttf",
        ]
    else:
        candidates = [
            r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def draw_rounded_box(draw, xy, radius, fill, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_subtitle(overlay, lines):
    draw = ImageDraw.Draw(overlay)
    font = load_font(30, bold=True)
    # Dark gradient band at bottom
    for y in range(H - 280, H):
        alpha = int(195 * ((y - (H - 280)) / 280.0))
        draw.line([(0, y), (W, y)], fill=(8, 10, 16, alpha))

    y_start = H - 175
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        tw = bbox[2] - bbox[0]
        x = (W - tw) // 2
        y = y_start + i * 42
        # Soft drop shadow
        draw.text((x + 2, y + 2), line, font=font, fill=(0, 0, 0, 220))
        draw.text((x, y), line, font=font, fill=(248, 248, 252, 255))

def draw_top_badge(overlay, text, accent=(212, 175, 55, 255)):
    draw = ImageDraw.Draw(overlay)
    font = load_font(22, bold=True, mono=True)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 22, 12
    x0, y0 = 42, 64
    draw_rounded_box(
        draw,
        [x0, y0, x0 + tw + pad_x * 2, y0 + th + pad_y * 2],
        radius=12,
        fill=(12, 16, 26, 200),
        outline=accent,
        width=2,
    )
    draw.text((x0 + pad_x, y0 + pad_y - 2), text, font=font, fill=accent)

def draw_code_window(overlay, title, code_lines, y_top=140, border_color=(80, 180, 255, 220)):
    draw = ImageDraw.Draw(overlay)
    x0, x1 = 36, W - 36
    line_h = 36
    box_h = 62 + len(code_lines) * line_h + 26
    y1 = y_top + box_h

    # Outer glow shadow
    draw_rounded_box(draw, [x0 - 3, y_top - 3, x1 + 3, y1 + 3], radius=22, fill=(0, 0, 0, 120))
    # Main card
    draw_rounded_box(draw, [x0, y_top, x1, y1], radius=18, fill=(15, 20, 32, 232), outline=border_color, width=2)
    # macOS window dots
    for idx, col in enumerate([(255, 95, 86, 255), (255, 189, 46, 255), (39, 201, 63, 255)]):
        cx = x0 + 26 + idx * 24
        cy = y_top + 26
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=col)

    f_title = load_font(20, bold=True, mono=True)
    draw.text((x0 + 104, y_top + 15), title, font=f_title, fill=(165, 178, 205, 255))
    draw.line([(x0 + 14, y_top + 48), (x1 - 14, y_top + 48)], fill=(50, 62, 88, 200), width=1)

    f_code = load_font(23, bold=True, mono=True)
    y = y_top + 62
    for spans in code_lines:
        x = x0 + 24
        for txt, col in spans:
            draw.text((x, y), txt, font=f_code, fill=col)
            bbox = draw.textbbox((0, 0), txt, font=f_code)
            x += (bbox[2] - bbox[0])
        y += line_h

def make_overlays():
    # Colors
    KW = (198, 120, 221, 255)    # purple keyword
    FN = (97, 175, 239, 255)     # blue function
    ST = (152, 195, 121, 255)    # green string
    NM = (209, 154, 102, 255)    # amber number/arg
    WH = (235, 240, 248, 255)    # crisp white
    DM = (160, 170, 190, 255)    # muted gray
    GD = (232, 195, 92, 255)     # Bond gold
    RD = (255, 107, 107, 255)    # soft red

    # Scene 1: Hook
    ov1 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_top_badge(ov1, "007 // PYTHON BRIEFING")
    draw_subtitle(ov1, ["100 users ki list...", "Har user ka naam aur number print karna hai."])
    ov1.save(os.path.join(OV_DIR, "ov_01.png"))

    # Scene 2: Old Way
    ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_top_badge(ov2, "THE OLD WAY", accent=RD)
    draw_code_window(
        ov2,
        "old_way.py  (Manual Counter)",
        [
            [("count", WH), (" = ", DM), ("1", NM)],
            [("for ", KW), ("user ", WH), ("in ", KW), ("users:", WH)],
            [("    print", FN), ("(count, user)", WH)],
            [("    count ", WH), ("+= ", DM), ("1", NM), ("   # extra work!", RD)],
        ],
        y_top=140,
        border_color=(255, 107, 107, 200),
    )
    draw_subtitle(ov2, ["Manual variable + counter + loop..."])
    ov2.save(os.path.join(OV_DIR, "ov_02.png"))

    # Scene 3: Reveal enumerate()
    ov3 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov3)
    draw_top_badge(ov3, "THE SMARTER WAY", accent=GD)
    # Glowing hero card
    draw_rounded_box(draw, [70, 165, W - 70, 315], radius=24, fill=(12, 18, 30, 232), outline=GD, width=3)
    f_hero = load_font(56, bold=True, mono=True)
    txt = "enumerate()"
    bb = draw.textbbox((0, 0), txt, font=f_hero)
    draw.text(((W - (bb[2] - bb[0])) // 2, 205), txt, font=f_hero, fill=GD)
    draw_subtitle(ov3, ["Python mein ek method hai — enumerate()"])
    ov3.save(os.path.join(OV_DIR, "ov_03.png"))

    # Scene 4: Clean Python Code
    ov4 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_top_badge(ov4, "CLEAN PYTHON CODE", accent=(80, 200, 255, 255))
    draw_code_window(
        ov4,
        "bond_enumerate.py",
        [
            [("users ", WH), ("= [", DM), ('"Rahul"', ST), (", ", DM), ('"Amit"', ST), (", ", DM), ('"James"', ST), ("]", DM)],
            [("", WH)],
            [("for ", KW), ("index, user ", WH), ("in ", KW), ("enumerate", FN), ("(users, ", WH), ("start", NM), ("=1):", WH)],
            [("    print", FN), ("(index, user)", WH)],
        ],
        y_top=140,
        border_color=(80, 200, 255, 225),
    )
    draw_subtitle(ov4, ["Bas. Itna hi."])
    ov4.save(os.path.join(OV_DIR, "ov_04.png"))

    # Scene 5: Terminal Output
    ov5 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_top_badge(ov5, "TERMINAL OUTPUT", accent=(60, 220, 130, 255))
    draw_code_window(
        ov5,
        "terminal  —  python bond_enumerate.py",
        [
            [("$ ", (60, 220, 130, 255)), ("python bond_enumerate.py", DM)],
            [("1 ", GD), ("Rahul", WH)],
            [("2 ", GD), ("Amit", WH)],
            [("3 ", GD), ("James", WH)],
        ],
        y_top=140,
        border_color=(60, 220, 130, 220),
    )
    draw_subtitle(ov5, ["Ab manually counter maintain karne ki zaroorat nahi."])
    ov5.save(os.path.join(OV_DIR, "ov_05.png"))

    # Scene 6: Key Insight
    ov6 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov6)
    draw_top_badge(ov6, "PRO TIP // START=1", accent=GD)
    draw_rounded_box(draw, [50, 145, W - 50, 290], radius=20, fill=(14, 18, 28, 228), outline=GD, width=2)
    f1 = load_font(28, bold=True, mono=True)
    f2 = load_font(24, bold=False)
    t1 = "enumerate(users, start=1)"
    b1 = draw.textbbox((0, 0), t1, font=f1)
    draw.text(((W - (b1[2] - b1[0])) // 2, 175), t1, font=f1, fill=(97, 200, 255, 255))
    t2 = "Index + Value dono automatically milte hain"
    b2 = draw.textbbox((0, 0), t2, font=f2)
    draw.text(((W - (b2[2] - b2[0])) // 2, 232), t2, font=f2, fill=WH)
    draw_subtitle(ov6, ["start=1 se numbering 1 se shuru hoti hai."])
    ov6.save(os.path.join(OV_DIR, "ov_06.png"))

    # Scene 7: Iconic Bond Outro
    ov7 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov7)
    draw_rounded_box(draw, [44, 130, W - 44, 340], radius=22, fill=(10, 13, 22, 225), outline=GD, width=2)
    f_q = load_font(27, bold=True)
    f_sig = load_font(34, bold=True)
    q1 = '"Good developers don\'t write more code.'
    q2 = 'They write code that solves the problem."'
    for idx, q in enumerate([q1, q2]):
        bq = draw.textbbox((0, 0), q, font=f_q)
        draw.text(((W - (bq[2] - bq[0])) // 2, 160 + idx * 42), q, font=f_q, fill=WH)
    sig = "JAMES BOND.  PYTHON BOND."
    bs = draw.textbbox((0, 0), sig, font=f_sig)
    draw.text(((W - (bs[2] - bs[0])) // 2, 268), sig, font=f_sig, fill=GD)
    draw_subtitle(ov7, ["James Bond. Python Bond."])
    ov7.save(os.path.join(OV_DIR, "ov_07.png"))

def get_duration(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ], text=True).strip()
    return float(out)

def build_scene(idx, base_img, ov_img, audio_mp3, motion):
    # 1. Speed-adjust voiceover cleanly & add tiny 0.25s tail pad
    adj_audio = os.path.join(CLIP_DIR, f"aud_{idx:02d}.wav")
    subprocess.run([
        "ffmpeg", "-y", "-i", audio_mp3,
        "-af", f"atempo={TEMPO},apad=pad_dur=0.25",
        "-ar", "44100", "-ac", "2", adj_audio
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    dur = get_duration(adj_audio)
    frames = max(int(dur * FPS), 30)

    # 2. Motion filter (smooth Ken Burns zoom/pan at 720x1280)
    if motion == "push_in":
        zp = f"scale=1080:1920,zoompan=z='min(zoom+0.0005,1.14)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    elif motion == "pull_out":
        zp = f"scale=1080:1920,zoompan=z='max(1.14-0.0005*on,1.0)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    elif motion == "closeup":
        zp = f"scale=1080:1920,zoompan=z='min(1.16+0.00045*on,1.28)':x='iw/2-(iw/zoom/2)':y='ih*0.36-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    elif motion == "pan_left":
        zp = f"scale=1080:1920,zoompan=z='1.10':x='max(0,(iw-iw/zoom)*(1-on/{frames}))':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    else:  # pan_right
        zp = f"scale=1080:1920,zoompan=z='1.10':x='min(iw-iw/zoom,(iw-iw/zoom)*(on/{frames}))':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"

    clip_out = os.path.join(CLIP_DIR, f"scene_{idx:02d}.mp4")
    fc = (
        f"[0:v]{zp},format=rgba[bg];"
        f"[1:v]scale={W}:{H},format=rgba[ov];"
        f"[bg][ov]overlay=0:0:shortest=1,format=yuv420p[v]"
    )
    subprocess.run([
        "ffmpeg", "-y",
        "-loop", "1", "-i", base_img,
        "-loop", "1", "-i", ov_img,
        "-i", adj_audio,
        "-filter_complex", fc,
        "-map", "[v]", "-map", "2:a",
        "-t", f"{dur:.3f}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        clip_out
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Built scene_{idx:02d}.mp4 ({dur:.2f}s)", flush=True)
    return clip_out, dur

def main():
    print("Rendering crisp HD overlays...", flush=True)
    make_overlays()

    plan = [
        (1, IMG_FRONT, "push_in"),
        (2, IMG_SIDE,  "pan_left"),
        (3, IMG_FRONT, "closeup"),
        (4, IMG_SIDE,  "pull_out"),
        (5, IMG_FRONT, "pan_right"),
        (6, IMG_SIDE,  "push_in"),
        (7, IMG_FRONT, "closeup"),
    ]

    clips = []
    total_dur = 0.0
    for idx, img, motion in plan:
        clip_path, dur = build_scene(
            idx,
            img,
            os.path.join(OV_DIR, f"ov_{idx:02d}.png"),
            os.path.join(AUDIO_DIR, f"scene_{idx:02d}.mp3"),
            motion,
        )
        clips.append(clip_path)
        total_dur += dur

    # Concat all 7 clips
    concat_txt = os.path.join(CLIP_DIR, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for c in clips:
            f.write(f"file '{os.path.abspath(c).replace(chr(92), '/')}'\n")

    stitched = os.path.join(CLIP_DIR, "stitched_no_bgm.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt,
        "-c", "copy", stitched
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Mix subtle spy BGM underneath voiceover
    final_mp4 = os.path.join(OUT_DIR, "bond_enumerate_reel.mp4")
    bgm_wav = os.path.join(AUDIO_DIR, "spy_bgm.wav")
    subprocess.run([
        "ffmpeg", "-y",
        "-i", stitched,
        "-i", bgm_wav,
        "-filter_complex",
        "[0:a]volume=1.05[vo];[1:a]volume=0.14[bg];[vo][bg]amix=inputs=2:duration=first:dropout_transition=2[aout]",
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        final_mp4
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    final_dur = get_duration(final_mp4)
    size_mb = os.path.getsize(final_mp4) / (1024 * 1024)
    print(f"\nDONE! Final Reel: {os.path.abspath(final_mp4)} | Duration: {final_dur:.2f}s | Size: {size_mb:.2f} MB")

if __name__ == "__main__":
    main()
