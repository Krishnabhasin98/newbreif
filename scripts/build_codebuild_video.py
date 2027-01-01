"""
Generate a strong, energetic, studio-narrated 2-minute (~118-120s) 1920x1080 @ 30fps MP4 demo video
for CODEBUILD 2.0 by Team FireFox (Krishna & Oshnik Rawat), featuring YugabyteDB, Adaption AI,
Neural AI, and partner ribbon branding.

Showcases:
  - Compelling storytelling pitch voiced by Microsoft Edge Neural Voice (en-US-AndrewNeural)
  - Live interactive Circled (i) Guided Tour demonstration (Start -> Analyse -> Review -> Client Pack)
  - Verbatim quotes, Conflict Trap alerts, HTML Receipt, WhatsApp/Email Composer,
    Quadra 4-Engine architecture, 10k CSV ML Mining, Cost Calculator & Freelance Security Guide.

Run from project root:
  python scripts/build_codebuild_video.py
"""

from __future__ import annotations

import asyncio
import shutil
import subprocess
import wave
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS = ROOT / "artifacts"
SHOTS = ARTIFACTS / "screenshots_codebuild"
SLIDES = ARTIFACTS / "ppt_slides_codebuild"
BRAND = ROOT / "public" / "brand"
VID_WORK = ARTIFACTS / "video_work_v3"
VID_WORK.mkdir(parents=True, exist_ok=True)

OUT_ROOT = ROOT.parent / "BriefReady_CODEBUILD2_TeamFireFox_Demo.mp4"
OUT_INT = ARTIFACTS / "BriefReady_CODEBUILD2_TeamFireFox_Demo.mp4"

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
VOICE = "en-US-AndrewNeural"
FPS = 30
W, H = 1920, 1080

SCENES = [
    {
        "tag": "01 / 08 · CODEBUILD 2.0",
        "title": "BriefReady Quadra V3 — Team FireFox",
        "subtitle": "Zero-Assumption AI Scope Guard · Krishna & Oshnik Rawat · YugabyteDB × Adaption AI × Neural AI",
        "narration": (
            "Hi judges! We are Team FireFox, Krishna and Oshnik Rawat, presenting BriefReady at CODEBUILD two point zero, "
            "backed by YugabyteDB, Adaption AI, and Neural AI. Every freelancer loses margin to vague, impossible client briefs."
        ),
        "visuals": [SLIDES / "Slide1.PNG"],
    },
    {
        "tag": "02 / 08 · GUIDED TOUR (i)",
        "title": "Click Circled (i) for an Aesthetic Step-by-Step Tour",
        "subtitle": "Interactive Spotlight Marks START HERE → Load Trap Brief → Run Live Quadra Analysis",
        "narration": (
            "Watch how effortlessly anyone uses BriefReady. Click our Circled i Guide button anywhere, "
            "and an interactive spotlight marks Start Here, walks you to load a brutal five-hundred-dollar Friday trap, "
            "and runs all four AI engines in one click."
        ),
        "visuals": [SHOTS / "tour_step1.png", SHOTS / "tour_step2.png"],
    },
    {
        "tag": "03 / 08 · VERBATIM GUARD",
        "title": "Word-for-Word Quote Proof + Reality Conflict Trap",
        "subtitle": "Zero Hallucinations · Clarity 59/100 · Feasibility 30/100 Conflict Trap (4.25x Overload)",
        "narration": (
            "Regular chatbots guess missing features and agree to disasters. BriefReady locks every confirmed phrase word-for-word on the left, "
            "while Engine D flashes a Feasibility Conflict Trap: thirty out of one hundred, four point two five x capacity overload, plus thirty-seven hidden hours."
        ),
        "visuals": [SHOTS / "tour_step3.png", SHOTS / "review.png"],
    },
    {
        "tag": "04 / 08 · CLIENT PACK",
        "title": "Live Scope Readiness %, HTML Receipt & WhatsApp Composer",
        "subtitle": "Surfaced Upfront: Track Readiness · Download Sign-Off Receipt · Warm/Formal Replies",
        "narration": (
            "Zero tab hunting: right on the first screen, developers track fifty-eight percent live scope readiness, "
            "download a standalone printable HTML Client Receipt, and send Warm or Formal WhatsApp and Email clarifications in one tap."
        ),
        "visuals": [SHOTS / "tour_step4.png", SHOTS / "questions.png", SHOTS / "brief.png"],
    },
    {
        "tag": "05 / 08 · QUADRA ENGINE",
        "title": "Four AI Engines & PyTorch BriefVerifierNet (99.93% Val)",
        "subtitle": "Engine A+ Graph · Engine B Adaption AI · Engine C PyTorch DL · Engine D Iron-Triangle",
        "narration": (
            "Under the hood, four coordinated engines protect your quote: Engine A checks one hundred ten briefs and dependency chains; "
            "Engine B isolates Adaption AI market benchmarks strictly to suggestions; Engine C runs PyTorch BriefVerifierNet at ninety-nine point nine percent accuracy; "
            "and Engine D guards your deadline and budget."
        ),
        "visuals": [SHOTS / "verdict_top.png", SLIDES / "Slide5.PNG"],
    },
    {
        "tag": "06 / 08 · 10K CSV ML",
        "title": "Second MVP: 10,000 CSV Reviews Mined & Live Feedback Loop",
        "subtitle": "Quality Lift 3.40★ → 4.93★ (+1.53★) · 100% Holdout (1,500/1,500) · Live 1–5★ CSV",
        "narration": (
            "Our Second MVP mines ten thousand structured reviews to catch Hinglish hedging and missing-clause traps, "
            "lifting predicted quality from three point four stars to four point nine three stars, hitting one hundred percent accuracy on fifteen hundred holdout checks, "
            "with live one-to-five star CSV feedback built right in."
        ),
        "visuals": [SHOTS / "verdict_mining.png", SLIDES / "Slide6.PNG"],
    },
    {
        "tag": "07 / 08 · QUOTE & SECURITY",
        "title": "Path Recommender, Cost Calculator & Freelance Security Guide",
        "subtitle": "Lean MVP Strategy · Team FireFox INR/USD Studio Rates · 4-Step IP Isolation & PDF",
        "narration": (
            "Finally, our Direct Path Recommender switches risky briefs into a realistic Lean MVP, "
            "seeds our interactive INR and USD cost calculator with Team FireFox rates, and enforces a four-step client IP security guide right inside our exported Agile PDF."
        ),
        "visuals": [SHOTS / "planner_paths_clean.png", SHOTS / "planner_calculator.png", SHOTS / "planner_security.png"],
    },
    {
        "tag": "08 / 08 · TEAM FIREFOX",
        "title": "76 Passing Automated Tests · Clarify First, Deliver Securely",
        "subtitle": "39 Pytest + 37 Vitest + 0 TS Errors · Built by Krishna & Oshnik Rawat · CODEBUILD 2.0",
        "narration": (
            "With seventy-six passing automated tests, zero TypeScript errors, Adaption AI, Neural AI, and YugabyteDB distributed SQL scale, "
            "BriefReady empowers developers to clarify first and ship with proof. Thank you!"
        ),
        "visuals": [SLIDES / "Slide9.PNG", SLIDES / "Slide10.PNG"],
    },
]


async def synth_scene_clip(idx: int, text: str) -> tuple[Path, float]:
    mp3_path = VID_WORK / f"andrew_{idx:02d}.mp3"
    wav_path = VID_WORK / f"andrew_{idx:02d}.wav"

    last_err: Exception | None = None
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate="+12%")
            await comm.save(str(mp3_path))
            if mp3_path.exists() and mp3_path.stat().st_size > 4096:
                break
        except Exception as exc:
            last_err = exc
            await asyncio.sleep(0.8 * (attempt + 1))
    else:
        raise RuntimeError(f"Edge-TTS failed for scene {idx}: {last_err}")

    subprocess.run(
        [
            FFMPEG, "-y", "-i", str(mp3_path),
            "-af", "silenceremove=start_periods=1:start_threshold=-42dB:detection=peak",
            "-ar", "44100", "-ac", "1", "-acodec", "pcm_s16le", str(wav_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    with wave.open(str(wav_path), "rb") as wf:
        dur = wf.getnframes() / float(wf.getframerate())
    return wav_path, dur


def _modern_bed(total_samples: int, sr: int = 44100) -> np.ndarray:
    """Warm modern harmonic ambient pad + subtle soft rhythmic pulse so voice shines."""
    t = np.arange(total_samples, dtype=np.float32) / float(sr)
    # Warm Emaj9 / C#m11 voicing subtly shifting
    freqs = [164.81, 246.94, 311.13, 369.99]
    pad = sum(np.sin(2.0 * np.pi * f * t) for f in freqs) / len(freqs)
    # Gentle 95 BPM subtle warm pulse envelope
    pulse = 0.78 + 0.22 * np.sin(2.0 * np.pi * (95.0 / 60.0) * t)
    bed = pad * pulse * 0.024
    fade = min(int(1.2 * sr), total_samples // 6)
    bed[:fade] *= np.linspace(0.0, 1.0, fade, dtype=np.float32)
    bed[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return bed


def make_audio_track() -> tuple[Path, list[float]]:
    async def _run():
        res = []
        for i, sc in enumerate(SCENES, 1):
            clip = await synth_scene_clip(i, sc["narration"])
            res.append(clip)
            await asyncio.sleep(0.35)
        return res

    items = asyncio.run(_run())
    sr = 44100
    speech_sum = sum(d for _, d in items)
    # Pace pauses cleanly right around 118-120s (exact 2:00 hackathon limit!)
    target_total = max(117.0, min(121.0, speech_sum + 0.9 * len(items)))
    if speech_sum < 110.0:
        target_total = 119.0
    gap_each = max(0.55, (target_total - 0.30 - speech_sum) / len(items))

    chunks: list[np.ndarray] = [np.zeros(int(0.30 * sr), dtype=np.float32)]
    scene_durs: list[float] = []
    gap_samples = int(round(gap_each * sr))

    for i, (wav_p, raw_dur) in enumerate(items):
        with wave.open(str(wav_p), "rb") as wf:
            pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        pk = float(np.max(np.abs(pcm))) if len(pcm) else 1.0
        if pk > 1e-4:
            pcm = pcm * (0.90 / pk)
        chunks.append(pcm)
        chunks.append(np.zeros(gap_samples, dtype=np.float32))
        scene_durs.append(raw_dur + gap_each + (0.30 if i == 0 else 0.0))

    speech = np.concatenate(chunks)
    bed = _modern_bed(len(speech), sr=sr)
    mixed = np.clip(speech + bed, -0.98, 0.98)
    full_i16 = (mixed * 32767.0).astype(np.int16)

    master_wav = VID_WORK / "master_andrew.wav"
    with wave.open(str(master_wav), "wb") as out_wf:
        out_wf.setnchannels(1)
        out_wf.setsampwidth(2)
        out_wf.setframerate(sr)
        out_wf.writeframes(full_i16.tobytes())

    total_sec = len(full_i16) / sr
    print(f"Synthesized {VOICE}: speech={speech_sum:.2f}s + gap={gap_each:.2f}s/scene => total {total_sec:.2f}s")
    return master_wav, scene_durs


def load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    for c in [f"C:/Windows/Fonts/{name}", "C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def render_card_png(
    card_idx: int,
    scene_idx: int,
    total_scenes: int,
    tag: str,
    title: str,
    subtitle: str,
    visual_path: Path,
) -> Path:
    canvas = Image.new("RGB", (W, H), (14, 34, 26))
    draw = ImageDraw.Draw(canvas)

    # Top Studio Header
    draw.rectangle([0, 0, W, 86], fill=(11, 26, 20))
    draw.rectangle([0, 84, W, 87], fill=(59, 110, 86))

    ff_logo = Image.open(BRAND / "firefox-logo.png").convert("RGBA").resize((54, 54), Image.Resampling.LANCZOS)
    draw.rounded_rectangle([32, 14, 92, 74], radius=12, fill=(255, 255, 255))
    canvas.paste(ff_logo, (35, 17), ff_logo)

    draw.text((108, 16), "TEAM FIREFOX  ·  KRISHNA & OSHNIK RAWAT  ·  CODEBUILD 2.0", font=load_font("seguisb.ttf", 18), fill=(247, 198, 108))
    draw.text((108, 41), "BriefReady Quadra V3 — Official Product Walkthrough", font=load_font("segoeuib.ttf", 24), fill=(255, 255, 255))

    logos = [
        ("yugabytedb-logo.png", (144, 34), (255, 255, 255)),
        ("adaption-logo.png", (114, 34), (255, 255, 255)),
        ("neural-ai-logo.png", (42, 42), (8, 12, 16)),
        ("partner-ribbon-logo.png", (40, 40), (255, 255, 255)),
        ("codebuild-logo.png", (42, 42), (255, 255, 255)),
    ]
    rx = W - 36
    for fname, (lw, lh), pill_bg in reversed(logos):
        pw = lw + 20
        x0 = rx - pw
        draw.rounded_rectangle([x0, 16, rx, 70], radius=10, fill=pill_bg, outline=(59, 110, 86) if pill_bg != (255, 255, 255) else None, width=1)
        im_r = Image.open(BRAND / fname).convert("RGBA").resize((lw, lh), Image.Resampling.LANCZOS)
        canvas.paste(im_r, (x0 + 10, 16 + (54 - lh) // 2), im_r)
        rx = x0 - 10

    # Cream showcase bezel
    draw.rounded_rectangle([66, 100, 1854, 936], radius=18, fill=(247, 244, 236), outline=(59, 110, 86), width=3)

    sw, sh = 1764, 816
    im = Image.open(visual_path).convert("RGB")
    sc = min(sw / im.width, sh / im.height)
    nw, nh = int(im.width * sc), int(im.height * sc)
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas.paste(resized, (78 + (sw - nw) // 2, 110 + (sh - nh) // 2))

    # Bottom caption strip
    draw.rectangle([0, 948, W, H], fill=(10, 24, 18))
    draw.rectangle([0, 948, W, 951], fill=(193, 18, 31))
    draw.rounded_rectangle([34, 970, 344, 1012], radius=8, fill=(193, 18, 31))
    draw.text((48, 979), tag, font=load_font("consolab.ttf", 19), fill=(255, 255, 255))

    draw.text((364, 965), title, font=load_font("georgiab.ttf", 28), fill=(255, 255, 255))
    draw.text((364, 1004), subtitle, font=load_font("segoeui.ttf", 21), fill=(201, 228, 212))

    prog_w = int((W - 68) * ((scene_idx + 1) / total_scenes))
    draw.rounded_rectangle([34, 1052, W - 34, 1062], radius=5, fill=(32, 62, 48))
    draw.rounded_rectangle([34, 1052, 34 + prog_w, 1062], radius=5, fill=(255, 112, 67))

    out_png = VID_WORK / f"card_{card_idx:02d}.png"
    canvas.save(out_png, "PNG")
    return out_png


def build_video() -> None:
    master_wav, scene_durs = make_audio_track()

    cards: list[tuple[Path, float]] = []
    c_idx = 0
    for s_idx, (sc, s_dur) in enumerate(zip(SCENES, scene_durs)):
        vis = sc["visuals"]
        per_dur = s_dur / len(vis)
        for v_path in vis:
            c_idx += 1
            png_p = render_card_png(c_idx, s_idx, len(SCENES), sc["tag"], sc["title"], sc["subtitle"], v_path)
            cards.append((png_p, per_dur))

    fade_d = 0.40
    inputs: list[str] = []
    filters: list[str] = []
    for idx, (png_p, dur) in enumerate(cards):
        seg_dur = dur + (fade_d if idx < len(cards) - 1 else 0.0)
        frames_n = max(2, int(round(seg_dur * FPS)))
        inputs.extend(["-i", str(png_p)])
        filters.append(
            f"[{idx}:v]scale=1956:1100,zoompan=z='1+0.016*(on/{frames_n})':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames_n}:s={W}x{H}:fps={FPS},"
            f"format=yuv420p,settb=1/{FPS}[v{idx}]"
        )

    offset = 0.0
    prev_lbl = "[v0]"
    for idx in range(len(cards) - 1):
        dur = cards[idx][1]
        offset += dur
        next_lbl = f"[v{idx + 1}]"
        out_lbl = "[vout]" if idx == len(cards) - 2 else f"[x{idx + 1}]"
        filters.append(f"{prev_lbl}{next_lbl}xfade=transition=fade:duration={fade_d:.2f}:offset={offset:.3f}{out_lbl}")
        prev_lbl = out_lbl

    audio_idx = len(cards)
    inputs.extend(["-i", str(master_wav)])

    cmd = [
        FFMPEG, "-y",
        *inputs,
        "-filter_complex", ";".join(filters),
        "-map", "[vout]",
        "-map", f"{audio_idx}:a",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-movflags", "+faststart",
        "-shortest",
        str(OUT_INT),
    ]
    print(f"Encoding {len(cards)} crossfaded 1080p scenes via FFmpeg...")
    subprocess.run(cmd, check=True)
    shutil.copy2(OUT_INT, OUT_ROOT)
    print(f"DONE -> {OUT_ROOT} ({OUT_ROOT.stat().st_size / (1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_video()
