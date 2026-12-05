import asyncio
import math
import os
import subprocess
import wave
import numpy as np
import edge_tts

OUT_DIR = "bond_video/audio"
os.makedirs(OUT_DIR, exist_ok=True)

VOICE = "hi-IN-MadhurNeural"
RATE = "-6%"
PITCH = "-4Hz"

SCENES = [
    (
        1,
        "Technology mein ek chhoti si problem hai... "
        "Maan lo tumhare paas 100 users ki list hai, "
        "aur tumhe har user ka naam aur uska number print karna hai."
    ),
    (
        2,
        "Usually tum kya karoge? "
        "Ek variable banaoge, counter maintain karoge... "
        "aur phir loop chalaoge."
    ),
    (
        3,
        "But there's a smarter way... "
        "Python mein ek method hai... enumerate."
    ),
    (
        4,
        "Dekho... users list lo. "
        "For index, user in enumerate users, start equals one... "
        "print index, user. Bas. Itna hi."
    ),
    (
        5,
        "Output? 1 Rahul, 2 Amit, 3 James. "
        "Ab manually counter maintain karne ki zaroorat nahi."
    ),
    (
        6,
        "enumerate automatically index aur value dono de deta hai. "
        "Aur haan, start equals 1 likhkar numbering 1 se bhi shuru kar sakte ho."
    ),
    (
        7,
        "Remember... good developers don't write more code. "
        "They write code that solves the problem... "
        "James Bond... Python Bond."
    ),
]

async def gen_tts():
    for idx, text in SCENES:
        out_mp3 = os.path.join(OUT_DIR, f"scene_{idx:02d}.mp3")
        comm = edge_tts.Communicate(text, voice=VOICE, rate=RATE, pitch=PITCH)
        await comm.save(out_mp3)
        # Measure duration via ffprobe
        dur = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", out_mp3
        ], text=True).strip()
        print(f"Scene {idx:02d}: {float(dur):.2f}s -> {out_mp3}")

def gen_spy_bgm(duration_sec=65.0, sr=44100):
    """Synthesizes a smooth, classy James-Bond-inspired minor-9th spy ambient bed."""
    t = np.linspace(0, duration_sec, int(sr * duration_sec), endpoint=False)
    # Classic spy chromatic bassline in E minor (E2 -> F2 -> F#2 -> F2, slow pulse)
    beat_len = 2.0
    bass_notes = [82.41, 87.31, 92.50, 87.31]  # E2, F2, F#2, F2
    bass = np.zeros_like(t)
    for i, freq in enumerate(bass_notes * int(duration_sec / (beat_len * 4) + 2)):
        start = i * beat_len
        if start >= duration_sec:
            break
        end = min(start + beat_len, duration_sec)
        mask = (t >= start) & (t < end)
        lt = t[mask] - start
        env = np.minimum(lt / 0.08, 1.0) * np.exp(-lt * 1.1)
        bass[mask] += (0.55 * np.sin(2 * np.pi * freq * lt) +
                       0.25 * np.sin(2 * np.pi * freq * 2 * lt)) * env

    # Warm dark Em(maj9) spy pad (E3, G3, B3, D#4, F#4) with slow breathing LFO
    lfo = 0.55 + 0.45 * np.sin(2 * np.pi * 0.12 * t)
    pad = (
        0.22 * np.sin(2 * np.pi * 164.81 * t) +
        0.16 * np.sin(2 * np.pi * 196.00 * t) +
        0.14 * np.sin(2 * np.pi * 246.94 * t) +
        0.09 * np.sin(2 * np.pi * 311.13 * t) +
        0.08 * np.sin(2 * np.pi * 369.99 * t)
    ) * lfo

    mix = 0.45 * bass + 0.35 * pad
    # Gentle fade in (1.5s) and fade out (2.5s)
    fade_in = np.minimum(t / 1.5, 1.0)
    fade_out = np.minimum((duration_sec - t) / 2.5, 1.0)
    mix = mix * fade_in * fade_out
    mix = mix / (np.max(np.abs(mix)) + 1e-6) * 0.55

    pcm = (mix * 32767).astype(np.int16)
    bgm_path = os.path.join(OUT_DIR, "spy_bgm.wav")
    with wave.open(bgm_path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"Generated classy spy BGM -> {bgm_path}")

if __name__ == "__main__":
    asyncio.run(gen_tts())
    gen_spy_bgm()
