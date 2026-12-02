# Builds ONE html page with every code block + a Copy button, for the Artifact tool.
# Usage: python3 -I build-code-page.py OUT.html "Page title" "1|Block name|Where it goes|file1.liquid" "2|..." ...
import html, sys
out, title, *items = sys.argv[1:]
sec = ''
for it in items:
    i, name, where, path = it.split('|')
    code = html.escape(open(path).read())
    sec += f'<section class="blk"><div class="hd"><div><h2>{i} · {name}</h2><p>{where}</p></div><button type="button" class="cp" data-t="{i}">Copy code</button></div><pre id="code-{i}">{code}</pre></section>\n'
page = f'''<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#14161d);--ink:light-dark(#1f2433,#e8eaf2);--mut:light-dark(#4b5060,#aab0c2);--line:light-dark(#dfe3ef,#2c3142);--code:light-dark(#f4f6fb,#1c1f29);--btn:light-dark(#56658e,#9fb0dc);--btnink:light-dark(#ffffff,#14161d)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.55 'DM Sans',system-ui,sans-serif;margin:0;padding-block:32px 48px;padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
main{{max-width:900px;margin:0 auto}}h1{{font-size:34px;line-height:1.1;margin:0 0 8px}}.lead{{color:var(--mut);margin:0 0 28px}}
.blk{{border:1px solid var(--line);border-radius:14px;margin-bottom:22px;overflow:hidden}}
.hd{{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center;padding:16px 18px}}
h2{{font-size:19px;margin:0}}.hd p{{margin:2px 0 0;color:var(--mut);font-size:14px}}
.cp{{font:700 15px 'DM Sans',sans-serif;background:var(--btn);color:var(--btnink);border:0;border-radius:999px;padding:12px 22px;cursor:pointer;min-height:44px}}
.cp.ok{{background:#2f7a4f;color:#fff}}
pre{{margin:0;background:var(--code);border-top:1px solid var(--line);padding:14px 18px;max-height:240px;overflow:auto;font:13px/1.5 ui-monospace,Menlo,Consolas,monospace;white-space:pre}}
</style>
<main><h1>{title}</h1><p class="lead">Click Copy code, then paste into the matching block in the theme editor.</p>
{sec}</main>
<script>{{
document.querySelectorAll('.cp').forEach(function(b){{b.addEventListener('click',function(){{
 var t=document.getElementById('code-'+b.dataset.t).textContent;
 function done(ok){{b.textContent=ok?'Copied':'Select the code below and copy';b.classList.toggle('ok',ok);setTimeout(function(){{b.textContent='Copy code';b.classList.remove('ok')}},2500)}}
 try{{navigator.clipboard.writeText(t).then(function(){{done(true)}},function(){{done(false)}})}}catch(e){{done(false)}}
}})}});}}</script>'''
open(out, 'w').write(page)
