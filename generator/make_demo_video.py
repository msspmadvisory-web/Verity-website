"""MSS PMO Assistant demo video. Each scene is drawn with PIL and piped to ffmpeg."""
import os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
NAVY = (31, 56, 100); BLUE = (31, 78, 121); GOLD = (184, 134, 11); INK = (27, 36, 48); GREY = (74, 88, 104)
BG = (241, 245, 249); WHITE = (255, 255, 255); LIGHT = (227, 236, 245)
F = "/usr/share/fonts/truetype/crosextra/Carlito-"
def font(sz, bold=False):
    return ImageFont.truetype(F + ("Bold.ttf" if bold else "Regular.ttf"), sz)
OUTD = "/home/claude/video/scenes"
os.makedirs(OUTD, exist_ok=True)
XYZ = "/home/claude/out/XYZ EBS-OCI Migration Engagement/00 Engagement Overview/"
VA = "/home/claude/out/VA EHRM IDIQ Oversight Engagement/00 Engagement Overview/"


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def fade_alpha(t, dur, fin=0.5, fout=0.5):
    a = 1.0
    if t < fin: a = t / fin
    if t > dur - fout: a = max(0.0, (dur - t) / fout)
    return ease(a)


def render(name, dur, draw_fn):
    final = os.path.join(OUTD, name + ".mp4")
    if os.path.exists(final) and "--force" not in sys.argv:
        return final
    tmp = os.path.join(OUTD, name + ".part.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    for i in range(n):
        t = i / FPS
        im = draw_fn(t, dur)
        a = fade_alpha(t, dur)
        if a < 1.0:
            im = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), im, a)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit("ffmpeg failed: " + name)
    os.replace(tmp, final)
    return final


def text_c(d, xy, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((xy[0] - w / 2, xy[1]), s, font=f, fill=fill)


def header(d, kicker, title):
    d.rectangle([0, 0, W, 132], fill=WHITE)
    d.line([0, 132, W, 132], fill=(221, 228, 236), width=2)
    d.rounded_rectangle([60, 36, 124, 100], 10, fill=BLUE)
    text_c(d, (92, 52), "MSS", font(24, True), WHITE)
    d.text((148, 30), kicker, font=font(24, True), fill=GOLD)
    d.text((148, 60), title, font=font(42, True), fill=NAVY)


def caption(d, s):
    f = font(30)
    w = d.textlength(s, font=f)
    x0 = (W - w) / 2 - 28
    d.rounded_rectangle([x0, H - 92, x0 + w + 56, H - 36], 14, fill=NAVY)
    d.text((x0 + 28, H - 86), s, font=f, fill=WHITE)


# ---------------------------------------------------------------- scenes
def s_title(t, dur):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    k = ease(t / 1.2)
    d.rounded_rectangle([W / 2 - 60, 250, W / 2 + 60, 370], 18, fill=WHITE)
    text_c(d, (W / 2, 282), "MSS", font(46, True), NAVY)
    text_c(d, (W / 2, 420 + 20 * (1 - k)), "MSS PMO Assistant", font(84, True), WHITE)
    text_c(d, (W / 2, 530), "Upload a SOW or PWS. Get the roadmap, lifecycle, phases, SLAs and every template.", font(36), (201, 216, 232))
    if t > 1.5:
        text_c(d, (W / 2, 640), "Product demo  ·  two sample runs: XYZ EBS-to-OCI SOW and VA EHRM IDIQ PWS", font(30), (227, 236, 245))
    text_c(d, (W / 2, 960), "Millenium Software Solutions Inc.  ·  SBA-certified WOSB  ·  mss2000.ai", font(26), (201, 216, 232))
    return im


def s_upload(t, dur):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    header(d, "STEP 0  ·  INTAKE", "Upload the SOW or PWS")
    # upload card
    d.rounded_rectangle([120, 200, 900, 860], 20, fill=WHITE, outline=(221, 228, 236), width=2)
    d.text((170, 240), "Do you have a SOW or PWS?", font=font(40, True), fill=INK)
    d.rounded_rectangle([170, 320, 850, 420], 14, fill=WHITE, outline=BLUE, width=4)
    d.ellipse([200, 352, 236, 388], outline=BLUE, width=4); d.ellipse([210, 362, 226, 378], fill=BLUE)
    d.text((260, 345), "Yes, I have a SOW or PWS", font=font(32, True), fill=INK)
    d.rounded_rectangle([170, 440, 850, 520], 14, fill=WHITE, outline=(169, 182, 196), width=2)
    d.ellipse([200, 462, 236, 498], outline=(169, 182, 196), width=3)
    d.text((260, 460), "No SOW yet — free maturity assessment", font=font(30), fill=GREY)
    # drop zone
    d.rounded_rectangle([170, 550, 850, 800], 14, fill=(248, 250, 252), outline=(169, 182, 196), width=3)
    k = ease((t - 0.6) / 1.4)
    if k < 1:
        text_c(d, (510, 650), "Drag your SOW here", font(30), GREY)
    fy = 400 + 260 * k
    fx = 420
    if t > 0.6:
        d.rounded_rectangle([fx, fy - 10, fx + 180, fy + 150], 10, fill=WHITE, outline=BLUE, width=3)
        d.polygon([(fx + 130, fy - 10), (fx + 180, fy + 40), (fx + 130, fy + 40)], fill=LIGHT)
        text_c(d, (fx + 90, fy + 70), "xyz SOW.docx", font(22, True), INK)
    # analysis checklist
    d.rounded_rectangle([980, 200, 1800, 860], 20, fill=WHITE, outline=(221, 228, 236), width=2)
    d.text((1030, 240), "What the PMO Assistant does", font=font(40, True), fill=INK)
    steps = [("Reads every section and attachment", "local model, inside the client boundary"),
             ("Extracts 19 obligations with source quotes", "deliverables, dates, acceptance, reports"),
             ("Flags 14 issues for clarification", "past dates, contradictions, scope gaps"),
             ("Switches on the phases the SOW buys", "rules engine, not AI — same SOW, same plan"),
             ("Generates the engagement package", "roadmap, SDLC, lifecycle, RACI, SLAs, templates"),
             ("Analyst reviews and signs every item", "people verify; the client decides")]
    for i, (a, b) in enumerate(steps):
        on = t > 2.2 + i * 0.9
        y = 320 + i * 88
        c = BLUE if on else (200, 208, 218)
        d.ellipse([1030, y, 1070, y + 40], fill=c)
        if on:
            d.line([1040, y + 21, 1048, y + 29, 1061, y + 12], fill=WHITE, width=5)
        d.text((1092, y - 2), a, font=font(30, True), fill=INK if on else (170, 178, 188))
        d.text((1092, y + 34), b, font=font(22), fill=GREY if on else (190, 196, 204))
    caption(d, "On the website: choose 'I have a SOW or PWS', upload it, and press Generate my engagement plan")
    return im


def image_scene(path, kicker, title, cap, zoom=(1.0, 1.012), focus=(0.5, 0.5)):
    src = Image.open(path).convert("RGB")
    area_w, area_h = W - 120, H - 132 - 130
    s = min(area_w / src.width, area_h / src.height)
    base = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)

    def fn(t, dur):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        z = zoom[0] + (zoom[1] - zoom[0]) * ease(t / dur)
        bw, bh = base.size
        cw, ch = int(bw / z), int(bh / z)
        cx = int((bw - cw) * focus[0]); cy = int((bh - ch) * focus[1])
        crop = base.crop((cx, cy, cx + cw, cy + ch)).resize((bw, bh), Image.BILINEAR)
        x0 = (W - bw) // 2; y0 = 132 + 20 + (area_h - bh) // 2
        d.rounded_rectangle([x0 - 16, y0 - 16, x0 + bw + 16, y0 + bh + 16], 16, fill=WHITE, outline=(221, 228, 236), width=2)
        im.paste(crop, (x0, y0))
        header(d, kicker, title)
        caption(d, cap)
        return im
    return fn


def s_folder(run, items, cap, kicker, title):
    def fn(t, dur):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        header(d, kicker, title)
        d.rounded_rectangle([120, 190, 1800, 920], 20, fill=WHITE, outline=(221, 228, 236), width=2)
        d.text((170, 220), "Documents / MSSInc / PMO Support / " + run, font=font(30, True), fill=BLUE)
        for i, (folder, n, ex) in enumerate(items):
            if t < 0.5 + i * 0.6:
                continue
            y = 290 + i * 96
            d.rounded_rectangle([170, y, 230, y + 46], 6, fill=GOLD)
            d.rectangle([170, y - 8, 200, y + 4], fill=GOLD)
            d.text((256, y), folder, font=font(32, True), fill=INK)
            d.text((256, y + 40), ex, font=font(22), fill=GREY)
            nb = f"{n} files"
            w = d.textlength(nb, font=font(26, True))
            d.rounded_rectangle([1740 - w - 30, y + 4, 1740, y + 48], 22, fill=LIGHT)
            d.text((1740 - w - 15, y + 10), nb, font=font(26, True), fill=BLUE)
        caption(d, cap)
        return im
    return fn


def s_divider(kicker, big, lines):
    def fn(t, dur):
        im = Image.new("RGB", (W, H), NAVY)
        d = ImageDraw.Draw(im)
        text_c(d, (W / 2, 300), kicker, font(34, True), (230, 190, 90))
        text_c(d, (W / 2, 370), big, font(80, True), WHITE)
        for i, ln in enumerate(lines):
            if t > 0.8 + i * 0.7:
                text_c(d, (W / 2, 530 + i * 64), ln, font(36), (227, 236, 245))
        return im
    return fn


def s_cards(kicker, title, cards, cap):
    def fn(t, dur):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        header(d, kicker, title)
        cw = (W - 240 - 40 * (len(cards) - 1)) / len(cards)
        for i, (big, small, lines, warn) in enumerate(cards):
            if t < 0.4 + i * 0.5:
                continue
            x = 120 + i * (cw + 40)
            fill = (255, 247, 230) if warn else WHITE
            d.rounded_rectangle([x, 220, x + cw, 720], 20, fill=fill, outline=(232, 201, 122) if warn else (221, 228, 236), width=2)
            d.text((x + 36, 250), big, font=font(80, True), fill=(122, 83, 0) if warn else BLUE)
            d.text((x + 36, 360), small, font=font(32, True), fill=INK)
            for j, ln in enumerate(lines):
                d.text((x + 36, 430 + j * 60), "•  " + ln, font=font(27), fill=INK)
        caption(d, cap)
        return im
    return fn


def s_close(t, dur):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    text_c(d, (W / 2, 190), "AI for speed and accuracy. People for judgment.", font(64, True), WHITE)
    pts = [("Runs locally", "inside the client's environment; no data leaves"), ("Public knowledge only from outside", "FAR, OMB, NIST, FedRAMP, GSA M3, vendor docs"),
           ("Humans in the loop", "a named analyst signs every AI-drafted item"), ("The client decides", "every gate, acceptance and credit stays with the government")]
    for i, (a, b) in enumerate(pts):
        if t < 0.6 + i * 0.6:
            continue
        y = 330 + i * 110
        d.ellipse([360, y + 6, 400, y + 46], fill=GOLD)
        d.text((430, y), a, font=font(40, True), fill=WHITE)
        d.text((430, y + 50), b, font=font(28), fill=(201, 216, 232))
    if t > 3.4:
        text_c(d, (W / 2, 850), "Start with your SOW — or a free PMO maturity assessment", font(40, True), (230, 190, 90))
        text_c(d, (W / 2, 915), "mss2000.ai  ·  info@mss2000.ai  ·  UEI PBHZJYJ1M8P2  ·  CAGE 36LY5", font(30), (227, 236, 245))
    return im


SCENES = [
    ("01_title", 5.5, s_title),
    ("02_upload", 9.0, s_upload),
    ("03_xyz_roadmap", 9.0, image_scene(XYZ + "XYZ_01_Engagement_Roadmap.png", "RUN 1  ·  XYZ EBS AND APEX TO OCI  ·  STEP 1", "Roadmap generated from the SOW",
                                         "Phases, work streams and gates — red diamonds are dates the SOW fixes; shaded bands are blackout windows", (1.0, 1.012), (0.5, 0.5))),
    ("04_xyz_sdlc", 8.0, image_scene(XYZ + "XYZ_02_Hybrid_SDLC.png", "RUN 1  ·  STEP 2", "Hybrid SDLC tailored to the migration",
                                      "Plan-driven gates for design and cutover; build and test iterate per environment wave")),
    ("05_xyz_lifecycle", 8.5, image_scene(XYZ + "XYZ_03_Lifecycle_Management_Diagram.png", "RUN 1  ·  STEP 3", "Lifecycle management with client-owned gates",
                                           "Intake, five gated phases, governance throughout, and human review on every AI output", (1.0, 1.012), (0.5, 0.4))),
    ("06_xyz_outputs", 7.5, s_folder("XYZ EBS-OCI Migration Engagement", [("00 Engagement Overview", 9, "roadmap, SDLC, lifecycle, phase details + RACI, SLA matrix, obligations register"),
        ("Phase 1 - Assess", 14, "kickoff, data call, EBS assessment (D01), APEX assessment (D02), G1 record"), ("Phase 2 - Plan and Design", 14, "project plan, IMS, RACI, architecture (D06), security (D04), DR (D05)"),
        ("Phase 3 - Stand Up", 9, "Cloud Manager record (D08), training plan, local AI deployment, G3"), ("Phase 4 - Control and Cutover", 12, "risk register (8 risks), cutover runbook, test strategy, SLA tracker"),
        ("Phase 5 - Transition and Close", 7, "knowledge transfer, handover, G5 acceptance, closeout")],
        "Steps 4–6: phase details with RACI, an 18-row SLA matrix, and every template pre-filled from the SOW", "RUN 1  ·  STEPS 4–6", "The engagement folder, ready to use")),
    ("07_va_divider", 5.0, s_divider("RUN 2", "VA EHRM IDIQ PWS  ·  98 pages", ["The Assistant recognizes a vendor IDIQ, not a PMO contract", "and builds an agency-side oversight PMO for VA"])),
    ("08_va_roadmap", 8.5, image_scene(VA + "VA_01_Engagement_Roadmap.png", "RUN 2  ·  VA EHRM  ·  STEP 1", "Oversight roadmap from the PWS",
                                        "Red = option periods fixed by the contract; the monthly oversight cycle repeats to May 16, 2031", (1.0, 1.012), (0.5, 0.5))),
    ("09_va_sdlc", 8.0, image_scene(VA + "VA_02_Site_Deployment_Lifecycle_SDLC.png", "RUN 2  ·  STEP 2", "Site deployment lifecycle taken from PWS 5.6",
                                     "Each VA site moves through these events; MSS checks evidence at each gate and VA decides go-live")),
    ("10_va_lifecycle", 8.0, image_scene(VA + "VA_03_Lifecycle_Management_Diagram.png", "RUN 2  ·  STEP 3", "Lifecycle management for contract oversight",
                                          "Reports reviewed by the 15th, SLAs verified by the 20th, 14-day deliverable clocks — VA officials decide", (1.0, 1.012), (0.5, 0.4))),
    ("11_va_findings", 8.0, s_cards("RUN 2  ·  STEPS 4–6", "What the Assistant found in the PWS", [
        ("28", "contractor obligations", ["Monthly reports by the 15th", "SLA / SLO report by the 20th", "Go-Live Readiness per site", "90-day transition plan"], False),
        ("9 + 9", "SLAs to verify + MSS levels", ["Availability, outages, tickets", "API response, HIE gateway", "MSS: review in 3 business days", "Go / no-go pack 5 days ahead"], False),
        ("11", "flags (5 high)", ["Work defined in task orders", "SLA credits in Section H.8", "Conflict of interest (FAR 9.5)", "Base period typo: 2008"], True)],
        "58 files in the VA folder, including 5 new oversight tools the master library did not have")),
    ("12_close", 6.5, s_close),
]

if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    files = []
    for name, dur, fn in SCENES:
        if only and name not in only:
            continue
        files.append(render(name, dur, fn))
        print("done", name, flush=True)
    if not only:
        lst = os.path.join(OUTD, "list.txt")
        open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
        out = "/mnt/user-data/outputs/MSS_PMO_Assistant_Demo.mp4"
        tmp = out.replace(".mp4", ".part.mp4")
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", tmp])
        os.replace(tmp, out)
        print("video:", out)
