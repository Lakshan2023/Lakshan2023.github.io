from pathlib import Path
s=Path('publications.html').read_text(encoding='utf-8')
print('static buttons:',s.count('class="pv"'))
print('handler:', 'function togglePaper' in s)
print('PDF.js:', 'pdf.min.js' in s)
print('scroll viewer CSS:', 'height:75vh;overflow-y:auto' in s)
print('script tags:',s.count('<script'),s.count('</script>'))
