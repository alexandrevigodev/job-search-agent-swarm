// Renders assets/social-preview.png (1280x640, GitHub social preview / Open Graph size).
const { chromium } = require('playwright'); const path = require('path');
const html = `<html><body style="margin:0;width:1280px;height:640px;background:linear-gradient(135deg,#0b1020,#16224a);font-family:Inter,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;color:#e6ebff;position:relative;overflow:hidden">
<div style="position:absolute;left:72px;top:84px;right:72px">
<div style="color:#2dd4bf;font-size:22px;font-weight:700;letter-spacing:2px">OPEN-SOURCE REFERENCE ARCHITECTURE</div>
<div style="font-size:78px;font-weight:800;line-height:1.05;margin-top:18px">Job Search<br>Agent Swarm</div>
<div style="font-size:30px;color:#a9b4de;margin-top:26px;max-width:1000px;line-height:1.35">Multi-agent job search with Claude Code: alerts → screening → SOAR-based tailored CVs &amp; cover letters, with a human in the loop.</div></div>
<div style="position:absolute;left:72px;bottom:56px;display:flex;gap:14px;font-size:22px;font-weight:600">
<span style="background:#131a2e;border:2px solid #2dd4bf;border-radius:12px;padding:10px 18px">1 orchestrator</span>
<span style="background:#131a2e;border:2px solid #60a5fa;border-radius:12px;padding:10px 18px">9 subagents</span>
<span style="background:#131a2e;border:2px solid #60a5fa;border-radius:12px;padding:10px 18px">7 skills</span>
<span style="background:#131a2e;border:2px solid #fbbf24;border-radius:12px;padding:10px 18px">human in the loop</span></div>
</body></html>`;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 640 } });
  await pg.setContent(html); await pg.screenshot({ path: path.join(__dirname, '..', 'social-preview.png') }); await b.close(); })();
