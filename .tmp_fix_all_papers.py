from pathlib import Path
import html, json, re, subprocess

path=Path('publications.html')
s=path.read_text(encoding='utf-8')
committed=subprocess.run(['git','show','HEAD:publications.html'],check=True,capture_output=True,text=True,encoding='utf-8').stdout
match=re.search(r'var A=(\{.*?\}),F=',committed,re.S)
if not match: raise RuntimeError('Could not recover publication abstracts')
abstracts=json.loads(match.group(1))

# Ensure every published article with an available PDF has an abstract above its preview control.
start=s.index('<h2>Journal articles</h2>')
end=s.index('</ul>',start)
part=s[start:end]
rows=[('can small language models hand','customer-service-qa'),('deep federated learning: a systematic review','federated-learning-review')]
for key,folder in rows:
    # Find the specific li by the paper slug's recognizable title text.
    title=('Can Small Language Models' if folder=='customer-service-qa' else 'Deep Federated Learning')
    title_pos=part.find(title)
    li_start=part.rfind('<li>',0,title_pos)
    li_end=part.find('</li>',li_start)
    if li_start<0 or li_end<0: raise RuntimeError('Could not find paper entry: '+title)
    li=part[li_start:li_end]
    # Remove a previous preview block and abstract before rebuilding the entry.
    li=re.sub(r'<div class="paper-control">.*?</div></div>', '', li, flags=re.S)
    li=re.sub(r'<p class="paper-abstract">.*?</p>', '', li, flags=re.S)
    akey=next(k for k in abstracts if title.casefold()[:20] in k)
    abstract='<p class="paper-abstract">'+html.escape(abstracts[akey])+'</p>'
    block=(abstract+f'<div class="paper-control"><button class="pv" type="button" aria-expanded="false" aria-controls="preview-{folder}" onclick="togglePaper(this,\'papers/{folder}/paper.pdf\')">Preview paper</button>'
      f'<div class="panel paper-panel" id="preview-{folder}" hidden></div></div>')
    li=li+block
    part=part[:li_start]+li+part[li_end:]
s=s[:start]+part+s[end:]

# Replace the damaged old abstract map/control script with a simple global handler.
old=s.find('<script>(function(){var A=')
if old>=0:
    close=s.find('</script>',old)+len('</script>')
    s=s[:old]+'''<script>
function togglePaper(button,url){
  var panel=document.getElementById(button.getAttribute('aria-controls'));
  var open=panel.hidden;
  panel.hidden=!open;
  button.setAttribute('aria-expanded',String(open));
  button.textContent=open?'Close preview':'Preview paper';
  if(open&&!panel.querySelector('.pdf'))show(url,panel);
}
</script>'''+s[close:]

if '.paper-panel[hidden]' not in s:
    s=s.replace('</style>', '.paper-abstract{max-width:80ch;margin:.7rem 0}.paper-control{margin:.6rem 0}.paper-panel{margin-top:.6rem}.paper-panel[hidden]{display:none}.pdf{height:75vh;min-height:28rem;overflow-y:auto;background:var(--line);padding:.75rem;border-radius:.5rem}.pdf canvas{display:block;width:100%;height:auto;margin:0 auto .75rem;background:#fff}\n</style>',1)
path.write_text(s,encoding='utf-8',newline='')
