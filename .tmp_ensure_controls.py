from pathlib import Path

p=Path('publications.html')
s=p.read_text(encoding='utf-8')
# Put controls in the HTML so they are present even before JavaScript runs.
start=s.index('<h2>Journal articles</h2>')
end=s.index('</ul>',start)
part=s[start:end]
specs=[('customer-service-qa','customer-service-qa'),('federated-learning-review','federated-learning-review')]
cursor=0
for ident,folder in specs:
    li_end=part.find('</li>',cursor)
    if li_end<0: raise RuntimeError('Could not find journal article')
    block=(f'<div class="paper-control"><button class="pv" type="button" aria-expanded="false" aria-controls="preview-{ident}" onclick="togglePaper(this,\'papers/{folder}/paper.pdf\')">Preview paper</button>'
      f'<div class="panel paper-panel" id="preview-{ident}" hidden></div></div>')
    part=part[:li_end]+block+part[li_end:]
    cursor=li_end+len(block)+5
s=s[:start]+part+s[end:]
# Replace the dynamic button creator with a small handler for the static controls.
mark="var root=document.getElementById('p-publications')||document;"
if mark in s:
    a=s.index(mark)
    b=s.index('</script>',a)
    handler='''function togglePaper(button,url){
  var panel=document.getElementById(button.getAttribute('aria-controls'));
  var open=panel.hidden;
  panel.hidden=!open;
  button.setAttribute('aria-expanded',String(open));
  button.textContent=open?'Close preview':'Preview paper';
  if(open&&!panel.querySelector('.pdf'))show(url,panel);
}'''
    s=s[:a]+handler+s[b:]
s=s.replace('.pdf{height:75vh;overflow-y:auto;background:var(--line);padding:.75rem;border-radius:.5rem}', '.pdf{height:75vh;overflow-y:auto;background:var(--line);padding:.75rem;border-radius:.5rem}.paper-control{margin:.75rem 0}.paper-panel{margin-top:.6rem}.paper-panel[hidden]{display:none}')
p.write_text(s,encoding='utf-8',newline='')
