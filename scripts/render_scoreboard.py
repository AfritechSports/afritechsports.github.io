"""Render the Beyond the Scoreboard motion for LinkedIn: frames -> MP4 (1080x1350, captions band) and GIF.
Usage: python3 scripts/render_scoreboard.py OUT_DIR [--still]
Frames are seeked exactly (CSS animations paused and set to each time), so every frame is deterministic.
"""
import base64, json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "redesign"))
import scoreboard_motion as sm
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
still = "--still" in sys.argv
FONTS = os.path.join(os.path.dirname(__file__), "..", "redesign", "assets", "fonts")
def ff(name, file, weight):
    b = base64.b64encode(open(os.path.join(FONTS, file), "rb").read()).decode()
    return f"@font-face{{font-family:{name};font-weight:{weight};src:url(data:font/woff2;base64,{b})}}"
fonts = ff("Anton", "anton.woff2", 400) + ff("Montserrat", "mont-600.woff2" if os.path.exists(os.path.join(FONTS, "mont-600.woff2")) else "mont-700.woff2", 600) + ff("Montserrat", "mont-700.woff2", 700)

FPS, HOLD = 30, 3.0
DUR = sm.TOTAL + HOLD
# caption lines (en), timed to the build; same words as the voice script
CAPS = [
    (0.0, 3.4, "A strong performance tells you something."),
    (3.4, 6.2, "It does not tell you everything."),
    (6.2, 10.6, "Before we recommend a player, we run eleven checks,"),
    (10.6, DUR, "lined up like a team. Afritech Sports."),
]
html = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
html,body{{margin:0;background:#0E1B3F}}
#f{{width:1080px;height:1350px;position:relative;background:#0E1B3F;overflow:hidden}}
#g{{position:absolute;left:60px;top:0;width:960px}}
#c{{position:absolute;left:0;right:0;bottom:0;height:150px;display:flex;align-items:center;justify-content:center;text-align:center;
font:700 40px/1.25 Montserrat,sans-serif;color:#EEF1F7;padding:0 60px;box-sizing:border-box}}
{sm.CSS}</style><div id="f"><div id="g" class="sb armed play">{sm.svg(only='en', uid='v')}</div><div id="c"></div></div>
<script>var CAPS={json.dumps(CAPS)};function seek(t){{document.getAnimations().forEach(function(a){{a.pause();a.currentTime=t*1000}});
var c='';CAPS.forEach(function(x){{if(t>=x[0]&&t<x[1])c=x[2]}});document.getElementById('c').textContent=c}}</script>"""
open(os.path.join(OUT, "frame.html"), "w").write(html)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    pg.goto("file://" + os.path.abspath(os.path.join(OUT, "frame.html")))
    pg.evaluate("document.fonts.ready")
    if still:
        for t in (0.8, 5.0, DUR - 0.1):
            pg.evaluate(f"seek({t})"); pg.screenshot(path=os.path.join(OUT, f"still_{t:.1f}.png"))
    else:
        fd = os.path.join(OUT, "frames"); os.makedirs(fd, exist_ok=True)
        n = int(DUR * FPS)
        for i in range(n):
            pg.evaluate(f"seek({i / FPS})"); pg.screenshot(path=os.path.join(fd, f"{i:04d}.png"))
    b.close()
if not still:
    fd = os.path.join(OUT, "frames")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{fd}/%04d.png", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart",
                    os.path.join(OUT, "beyond-the-scoreboard_linkedin_1080x1350.mp4")], check=True)
    # GIF: graphic only (no caption band), 600 px wide, 15 fps, loops for LinkedIn
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{fd}/%04d.png", "-vf",
                    "crop=960:1200:60:0,fps=15,scale=600:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4",
                    "-loop", "0", os.path.join(OUT, "beyond-the-scoreboard_600.gif")], check=True)
    with open(os.path.join(OUT, "beyond-the-scoreboard_captions.srt"), "w") as s:
        def ts(x): h, r = divmod(x, 3600); m, r = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(r):02d},{int(round((r % 1) * 1000)):03d}"
        for k, (a, z, txt) in enumerate(CAPS, 1): s.write(f"{k}\n{ts(a)} --> {ts(z)}\n{txt}\n\n")
print("done", DUR)
