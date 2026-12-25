const fs = require('fs');
const { execFileSync } = require('child_process');
const filename = 'publications.html';
let current = fs.readFileSync(filename, 'utf8');
const committed = execFileSync('git', ['show', 'HEAD:publications.html'], { encoding: 'utf8' });
const marker = '<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script><script>';
const sourceStart = committed.indexOf(marker);
const currentStart = current.indexOf(marker);
if (sourceStart < 0 || currentStart < 0) throw new Error('Could not find the PDF preview scripts.');
const previewScripts = committed.slice(sourceStart);
// Remove the temporary static preview markup; the restored script adds one toggle to every paper entry.
current = current.replace(/<div class="paper-control">[\s\S]*?<\/div><\/div>/g, '');
current = current.slice(0, currentStart) + previewScripts;
fs.writeFileSync(filename, current, 'utf8');
