#!/usr/bin/env python3
"""Generates assets/swarm-flow.svg: a self-contained animated diagram (SMIL only,
so it plays inside a GitHub README <img> and can be rendered frame by frame)."""
import sys, pathlib

T = 22.0  # loop length in seconds
W, H = 1200, 720
BW, BH, GAP = 140, 70, 56
XS = [40 + i * (BW + GAP) for i in range(6)]
Y1, Y2 = 195, 435          # top of row 1 / row 2
C1, C2 = Y1 + BH // 2, Y2 + BH // 2

BG, BOX, EDGE, TXT, SUB = "#0b1020", "#131a2e", "#2a3558", "#e6ebff", "#8b97c4"
ACC, HUM, PKT = "#2dd4bf", "#fbbf24", "#60a5fa"

def win(s, e, fade=0.35):
    a, b, c, d = s, s + fade, e - fade, e
    kt = [0, a / T, b / T, c / T, d / T, 1]
    return ";".join(f"{k:.4f}" for k in kt)

def anim_opacity(s, e, peak=1.0):
    return (f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" '
            f'keyTimes="{win(s, e)}" values="0;0;{peak};{peak};0;0"/>')

def box(i, row, title, sub, s, e, human=False, dim=False, w=BW):
    x = XS[i]; y = Y1 if row == 1 else Y2
    col = HUM if human else ACC
    op = ' opacity="0.45"' if dim else ""
    g = [f'<g{op}>']
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{BH}" rx="12" fill="{BOX}" stroke="{HUM if human else EDGE}" stroke-width="{2 if human else 1.5}"/>')
    if not dim:
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{BH}" rx="12" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="3" opacity="0">{anim_opacity(s, e)}</rect>')
    g.append(f'<text x="{x + w/2}" y="{y + 30}" text-anchor="middle" fill="{TXT}" font-size="{13 if len(title)>16 else 15}" font-weight="700">{title}</text>')
    g.append(f'<text x="{x + w/2}" y="{y + 50}" text-anchor="middle" fill="{SUB}" font-size="11.5">{sub}</text>')
    g.append('</g>')
    return "\n".join(g)

def edge(x1, y1, x2, y2, s, e, label=None, lx=None, ly=None):
    d = f"M{x1} {y1} L{x2} {y2}"
    out = [f'<path d="{d}" stroke="{EDGE}" stroke-width="2" fill="none" marker-end="url(#ar)"/>',
           f'<path d="{d}" stroke="{ACC}" stroke-width="3" fill="none" marker-end="url(#arl)" opacity="0">{anim_opacity(s, e, 1)}</path>']
    out.append(f'<circle r="6" fill="{PKT}" opacity="0"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{win(s, e, 0.1)}" values="0;0;1;1;0;0"/>'
               f'<animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;{s/T:.4f};{e/T:.4f};1" path="{d}"/></circle>')
    if label:
        out.append(f'<text x="{lx}" y="{ly}" fill="{SUB}" font-size="11" text-anchor="middle">{label}</text>')
    return "\n".join(out)

parts = []
parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, -apple-system, \'Segoe UI\', Helvetica, Arial, sans-serif" role="img" aria-labelledby="t d">')
parts.append('<title id="t">Job Search Agent Swarm: how it operates</title>')
parts.append('<desc id="d">Animated diagram. Job-alert emails and boards feed discovery agents, a screener scores vacancies, a tracker records them, the orchestrator verifies the files, and the human triages. For chosen vacancies a CV tailor builds a CV and cover letter from a verified SOAR evidence bank; the human reviews, applies, and interview prep follows.</desc>')
parts.append(f'<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="{EDGE}"/></marker>'
             f'<marker id="arl" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="{ACC}"/></marker></defs>')
parts.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
parts.append(f'<text x="40" y="46" fill="{TXT}" font-size="26" font-weight="800">Job Search Agent Swarm</text>')
parts.append(f'<text x="40" y="68" fill="{SUB}" font-size="14">1 orchestrator + 9 subagents + 7 skills · files as the message bus · human in the loop for every external action</text>')

# orchestrator bar
parts.append(f'<rect x="40" y="92" width="1120" height="40" rx="10" fill="#101734" stroke="{PKT}" stroke-opacity="0.6" stroke-width="1.5"/>')
parts.append(f'<text x="600" y="117" text-anchor="middle" fill="{PKT}" font-size="14" font-weight="700">ORCHESTRATOR (main session)  ·  launches every subagent, one level deep  ·  never acts externally without a yes</text>')
for x in XS:
    parts.append(f'<path d="M{x+BW/2} 132 L{x+BW/2} {Y1}" stroke="{PKT}" stroke-opacity="0.35" stroke-dasharray="4 4" stroke-width="1.5"/>')

# row 1
r1 = [("Alerts &amp; boards", "LinkedIn alerts · Indeed", 0.3, 2.4, False),
      ("Discovery", "inbox-scout · job-scout", 2.6, 5.0, False),
      ("screener", "hard filters + Score A/B", 5.2, 8.0, False),
      ("application-tracker", "sole writer of the CSV", 8.2, 10.4, False),
      ("Verify &amp; commit", "CSV integrity checks", 10.6, 12.2, False),
      ("YOU: triage", "choose what to pursue", 12.4, 14.4, True)]
for i, (t, s, a, b, h) in enumerate(r1):
    parts.append(box(i, 1, t, s, a, b, human=h))
for i in range(5):
    a = r1[i][3] - 0.9
    parts.append(edge(XS[i] + BW, C1, XS[i + 1], C1, a, r1[i + 1][2] + 0.5))

# down arrow triage -> cv-tailor
cx = XS[5] + BW / 2
parts.append(edge(cx, Y1 + BH, cx, Y2, 14.3, 15.4, "only the vacancy you pick", cx - 70, 335))
# row 2 (right to left)
r2 = [("cv-tailor", "CV + cover letter", 15.4, 17.6, False),
      ("YOU: review", "approve, edit or reject", 17.8, 19.4, True),
      ("YOU: apply", "outside the system", 19.6, 20.6, True),
      ("application-tracker", "status: applied", 20.7, 21.6, False),
      ("interview-prep", "when status = interview", 0, 0, False),
      ("headhunter-scout", "recruiter outreach", 0, 0, False)]
for k, (t, s, a, b, h) in enumerate(r2):
    i = 5 - k
    dim = (a == 0 and b == 0)
    parts.append(box(i, 2, t, s, a, b, human=h, dim=dim))
for k in range(3):
    i = 5 - k
    a = r2[k][3] - 0.9
    parts.append(edge(XS[i], C2, XS[i - 1] + BW, C2, a, r2[k + 1][2] + 0.5))
# dimmed edges
for i in (2, 1):
    parts.append(f'<path d="M{XS[i]} {C2} L{XS[i-1]+BW} {C2}" stroke="{EDGE}" stroke-opacity="0.5" stroke-width="2" stroke-dasharray="5 5" marker-end="url(#ar)"/>')

# evidence bank feeding cv-tailor
bx, by = XS[5], 575
parts.append(f'<rect x="{bx}" y="{by}" width="{BW}" height="56" rx="12" fill="{BOX}" stroke="{ACC}" stroke-width="1.5" stroke-dasharray="6 4"/>')
parts.append(f'<text x="{bx+BW/2}" y="{by+24}" text-anchor="middle" fill="{TXT}" font-size="13" font-weight="700">SOAR evidence bank</text>')
parts.append(f'<text x="{bx+BW/2}" y="{by+43}" text-anchor="middle" fill="{SUB}" font-size="11">verified stories only</text>')
parts.append(edge(cx, by, cx, Y2 + BH, 14.9, 15.9, "never invents", cx + 62, 540))

# captions
caps = [(0.3, 2.6, "1 · Job-alert emails are the entry point: no LinkedIn scraping, no account risk"),
        (2.6, 5.2, "2 · Discovery agents extract every vacancy from each alert and search boards"),
        (5.2, 8.2, "3 · The screener applies hard filters, scores desirability and fit, classifies"),
        (8.2, 10.6, "4 · One agent records every vacancy: a permanent, deduplicated history"),
        (10.6, 12.4, "5 · The orchestrator validates the files before showing you anything"),
        (12.4, 15.4, "6 · Human gate: you pick what to pursue. Nothing is generated or sent without it"),
        (15.4, 17.8, "7 · The CV tailor adapts a master CV using only verified SOAR evidence"),
        (17.8, 19.6, "8 · Human gate: you review the CV and letter, diff and gaps included"),
        (19.6, 21.6, "9 · You apply yourself; the tracker records it. Interview prep follows"),
        (21.6, 22.0, "")]
for s, e, txt in caps:
    if not txt: continue
    parts.append(f'<text x="600" y="690" text-anchor="middle" fill="{TXT}" font-size="17" font-weight="600" opacity="0">{txt}'
                 f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{win(s, e, 0.25)}" values="0;0;1;1;0;0"/></text>')
parts.append('</svg>')
out = pathlib.Path(__file__).resolve().parent.parent / "swarm-flow.svg"
out.write_text("\n".join(parts), encoding="utf-8")
print("wrote", out, out.stat().st_size, "bytes")
