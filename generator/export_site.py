"""Turn the design-canvas pages into a plain static website (no build step)."""
import os, re, json, shutil
SRC = "/mnt/user-data/outputs/artifacts/f45b3d5d-39ba-4fcf-ab42-b179b9acd878/project"
DST = "/home/claude/repo/mss-pmo-as-a-service/website"
NAV = {"Main.dc.html": "index.html", "Assessment.dc.html": "assessment.html", "SowIntake.dc.html": "submit-sow.html",
       "Results.dc.html": "results-xyz.html", "Results_VA.dc.html": "results-va.html"}
IMG = {"fca1b884ae73e0d5d89b8c9e9b59e3e3": ("XYZ EBS-OCI Migration Engagement", "XYZ_01_Engagement_Roadmap.png", "xyz-roadmap.png"),
       "fec8ca3bb562cd40ad377bb6686c3423": ("XYZ EBS-OCI Migration Engagement", "XYZ_02_Hybrid_SDLC.png", "xyz-sdlc.png"),
       "c14df867491f8327f04495998e8d78a1": ("XYZ EBS-OCI Migration Engagement", "XYZ_03_Lifecycle_Management_Diagram.png", "xyz-lifecycle.png"),
       "35e8fc41e44758c1c37157dc81e0e1d6": ("VA EHRM IDIQ Oversight Engagement", "VA_01_Engagement_Roadmap.png", "va-roadmap.png"),
       "06d0a0ac205064a7c1be493681f756de": ("VA EHRM IDIQ Oversight Engagement", "VA_02_Site_Deployment_Lifecycle_SDLC.png", "va-sdlc.png"),
       "2765dffa4700cd9e5aeb287735c26bcb": ("VA EHRM IDIQ Oversight Engagement", "VA_03_Lifecycle_Management_Diagram.png", "va-lifecycle.png")}

for k, (fol, f, out) in IMG.items():
    shutil.copy(f"/home/claude/out/{fol}/00 Engagement Overview/{f}", os.path.join(DST, "assets", out))


def get(path, pat, s):
    m = re.search(pat, s, re.S)
    return m.group(1) if m else ""


def convert(name):
    s = open(os.path.join(SRC, name)).read()
    title = re.search(r"<title>(.*?)</title>", s).group(1)
    helmet = re.search(r"<helmet>(.*?)</helmet>", s, re.S).group(1)
    body = re.search(r"</helmet>(.*?)</x-dc>", s, re.S).group(1)
    script = re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>', s, re.S).group(1)
    body = body.replace("{{navy}}", "#1F4E79")
    for a, b in NAV.items():
        body = body.replace(f'href="{a}"', f'href="{b}"')
    for k, (_, _, out) in IMG.items():
        body = body.replace(f"/_blob/{k}", f"assets/{out}")
    return title, helmet, body, script


def page(title, helmet, body, js=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{helmet.strip()}
<style>[hidden]{{display:none !important}}</style>
</head>
<body>
{body.strip()}
{('<script>' + js + '</script>') if js else ''}
</body>
</html>
"""

# --- simple pages: no logic
for name in ("Main.dc.html", "Assessment.dc.html"):
    t, h, b, _ = convert(name)
    open(os.path.join(DST, NAV[name]), "w").write(page(t, h, b))

# --- submit page: upload / paste toggle
t, h, b, _ = convert("SowIntake.dc.html")
# tab buttons: keep the "upload active" pair as the two buttons, driven by JS
tabs = re.search(r'<sc-if value="\{\{ isUpload \}\}" hint-placeholder-val="\{\{ true \}\}">\s*(<button.*?Upload a file</button>\s*<button.*?Paste the text</button>)\s*</sc-if>\s*<sc-if value="\{\{ isPaste \}\}"[^>]*>.*?</sc-if>', b, re.S)
btns = tabs.group(1).replace('onClick="{{ showUpload }}"', 'id="tab-upload"').replace('onClick="{{ showPaste }}"', 'id="tab-paste"')
b = b[:tabs.start()] + btns + b[tabs.end():]
b = re.sub(r'<sc-if value="\{\{ isUpload \}\}" hint-placeholder-val="\{\{ true \}\}">(.*?)</sc-if>', r'<div id="pane-upload">\1</div>', b, count=1, flags=re.S)
b = re.sub(r'<sc-if value="\{\{ isPaste \}\}" hint-placeholder-val="\{\{ false \}\}">(.*?)</sc-if>', r'<div id="pane-paste" hidden>\1</div>', b, count=1, flags=re.S)
js = """
const on='font: inherit; font-size: 15px; font-weight: 600; padding: 10px 18px; min-height: 44px; border-radius: 8px; cursor: pointer; border: 1.5px solid #1F4E79; background: #1F4E79; color: #FFFFFF';
const off='font: inherit; font-size: 15px; font-weight: 600; padding: 10px 18px; min-height: 44px; border-radius: 8px; cursor: pointer; border: 1.5px solid #A9B6C4; background: #FFFFFF; color: #1B2430';
function mode(m){const u=m==='upload';document.getElementById('pane-upload').hidden=!u;document.getElementById('pane-paste').hidden=u;
const a=document.getElementById('tab-upload'),p=document.getElementById('tab-paste');a.style.cssText=u?on:off;p.style.cssText=u?off:on;a.setAttribute('aria-pressed',u);p.setAttribute('aria-pressed',!u);}
document.getElementById('tab-upload').onclick=()=>mode('upload');document.getElementById('tab-paste').onclick=()=>mode('paste');
"""
assert "sc-if" not in b, "submit page still has sc-if"
open(os.path.join(DST, "submit-sow.html"), "w").write(page(t, h, b, js))

# --- results pages: data-driven tabs rendered in plain JS
def results(name):
    t, h, b, script = convert(name)
    data = re.search(r"this\.data = (\{.*?\});\n", script, re.S).group(1)
    # tabs bar -> plain buttons
    keys = ["roadmap", "sdlc", "lifecycle", "phases", "sla", "docs"]
    labels = re.findall(r'aria-pressed="true"[^>]*>([^<]+)</button></sc-if>', b)
    bar = re.search(r'(<div role="tablist"[^>]*>)(.*?)(</div>\s*\n)', b, re.S)
    btn = "".join(f'<button type="button" class="tab" data-tab="{k}" style="font: inherit; font-size: 15px; font-weight: 600; padding: 10px 16px; min-height: 44px; border-radius: 8px; cursor: pointer">{l}</button>' for k, l in zip(keys, labels))
    b = b[:bar.start()] + bar.group(1) + btn + bar.group(3) + b[bar.end():]
    # image tabs
    for k in ("roadmap", "sdlc", "lifecycle"):
        b = re.sub(r'<sc-if value="\{\{ on_' + k + r' \}\}"[^>]*>(.*?)</sc-if>', lambda m, k=k: f'<div class="pane" data-pane="{k}">{m.group(1)}</div>', b, count=1, flags=re.S)
    # data tabs: replace with containers filled by JS
    for k in ("phases", "sla", "docs"):
        b = re.sub(r'<sc-if value="\{\{ on_' + k + r' \}\}" hint-placeholder-val="\{\{ false \}\}">.*?\n</sc-if>\n', f'<div class="pane" data-pane="{k}" id="pane-{k}"></div>\n', b, count=1, flags=re.S)
    b = re.sub(r'<sc-for list="\{\{ flags \}\}".*?</sc-for>', '<div id="flags"></div>', b, count=1, flags=re.S)
    assert "sc-if" not in b and "sc-for" not in b, name
    js = "const D=" + data + ";\n" + open("/home/claude/gen/results.js").read()
    return t, h, b, js

open("/home/claude/gen/results.js", "w").write(r"""
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const th='padding: 8px 10px';
function table(head,rows,minw){return `<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px;min-width:${minw}px"><thead><tr style="background:#1F3864;color:#FFFFFF;text-align:left">${head.map(h=>`<th style="${th}">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr style="border-bottom:1px solid #E3E9F0;vertical-align:top">${r.map((c,i)=>`<td style="${th}${i===0?';font-weight:600':''}">${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`}
const card='background:#FFFFFF;border:1px solid #DDE4EC;border-radius:12px;padding:24px;display:flex;flex-direction:column;gap:12px';
document.getElementById('pane-phases').innerHTML='<div style="display:flex;flex-direction:column;gap:16px">'+D.phases.map(p=>`<section style="${card}">
<div style="display:flex;flex-wrap:wrap;gap:8px 16px;align-items:baseline;justify-content:space-between"><h2 style="margin:0;font-size:22px;font-weight:700;color:#1F3864">${esc(p.title)}</h2><span style="font-size:14px;font-weight:600;color:#4A5868">${esc(p.window)}</span></div>
<p style="margin:0;font-size:15px;color:#3A4756">${esc(p.purpose)}</p>
${table(['Step','When','Directions','Output'],p.steps.map(s=>[s.id+' '+s.name,s.when,s.how,s.out]),720)}
<div style="display:flex;flex-direction:column;gap:6px"><div style="font-size:13px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#4A5868">Who does, owns and decides (R / A / D)</div>${p.raci.map(r=>`<div style="font-size:14px"><strong>${esc(r.act)}:</strong> ${esc(r.who)}</div>`).join('')}</div>
<div style="background:#FFF7E6;border:1px solid #E8C97A;border-radius:8px;padding:10px 14px;font-size:14px;font-weight:600;color:#5A4300">Exit gate: ${esc(p.gate)}</div></section>`).join('')+'</div>';
document.getElementById('pane-sla').innerHTML=`<section style="${card}"><h2 style="margin:0;font-size:22px;font-weight:700;color:#1F3864">SLA matrix</h2>${table(['ID','Area','Service level','Target','MSS owner','Approver'],D.slas.map(s=>[s.id,s.area,s.level,s.target,s.owner,s.approver]),820)}</section>`;
document.getElementById('pane-docs').innerHTML='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px">'+D.docs.map(f=>`<section style="background:#FFFFFF;border:1px solid #DDE4EC;border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:6px"><h2 style="margin:0;font-size:17px;font-weight:700;color:#1F3864">${esc(f.folder)}</h2>${f.files.map(x=>`<div style="font-size:13.5px;color:#1F4E79">${esc(x.name)}</div>`).join('')}</section>`).join('')+'</div>';
document.getElementById('flags').innerHTML=D.flags.map(g=>`<div style="display:flex;gap:10px;font-size:14.5px"><span style="flex-shrink:0;background:#F9E3E1;color:#8A2A20;font-weight:700;font-size:12px;border-radius:6px;padding:2px 8px;height:fit-content">${esc(g.sev)}</span><span>${esc(g.text)} <span style="color:#4A5868">(${esc(g.ref)})</span></span></div>`).join('');
function show(k){document.querySelectorAll('.pane').forEach(p=>p.hidden=p.dataset.pane!==k);document.querySelectorAll('.tab').forEach(t=>{const a=t.dataset.tab===k;t.setAttribute('aria-pressed',a);t.style.background=a?'#1F4E79':'#FFFFFF';t.style.color=a?'#FFFFFF':'#1B2430';t.style.border='1.5px solid '+(a?'#1F4E79':'#A9B6C4');});}
document.querySelectorAll('.tab').forEach(t=>t.onclick=()=>show(t.dataset.tab));show('roadmap');
""")
for name in ("Results.dc.html", "Results_VA.dc.html"):
    t, h, b, js = results(name)
    open(os.path.join(DST, NAV[name]), "w").write(page(t, h, b, js))
print(sorted(os.listdir(DST)), sorted(os.listdir(os.path.join(DST, "assets"))))
