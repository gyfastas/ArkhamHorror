const fs = require('fs');
const path = require('path');

const HTML_ATTRS = new Set([
  'class','style','href','src','alt','title','div','span','p','ul','li',
  'b','i','em','strong','hr','br','h1','h2','h3','h4','h5','h6','sup','sub',
  'img','a','table','tr','td','th','thead','tbody','tfoot','colgroup','col',
  'ol','dl','dt','dd','blockquote','code','pre','kbd','samp','var','dfn',
  'cite','q','abbr','acronym','ins','del','ruby','rt','rp','mark','time',
  'wbr','details','summary','dialog','menu','slot','template','output',
  'progress','meter','data','object','param','embed','iframe','canvas',
  'svg','math','video','audio','source','track','area','map','form',
  'input','button','select','option','optgroup','textarea','label',
  'fieldset','legend','datalist','keygen','command','bb','menuitem'
]);

function analyzeJson(filepath) {
  const content = fs.readFileSync(filepath, 'utf8');
  
  try { JSON.parse(content); } 
  catch (e) { return { valid: false, error: e.message, total: 0, narrative: 0, preserved: 0 }; }
  
  const texts = content.match(/>[^<]{3,}</g) || [];
  
  let totalEnglish = 0, narrativeEnglish = 0, preservedEnglish = 0;
  
  for (const m of texts) {
    const text = m.slice(1, -1);
    const words = text.match(/[a-zA-Z]+/g) || [];
    for (const word of words) {
      totalEnglish += word.length;
      if (new RegExp('\\{' + word + '\\}').test(text)) { preservedEnglish += word.length; continue; }
      if (text.includes('{' + word) || text.includes(word + '}')) { preservedEnglish += word.length; continue; }
      if (/^[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+$/.test(word)) { preservedEnglish += word.length; continue; }
      if (word.length <= 3) { preservedEnglish += word.length; continue; }
      if (HTML_ATTRS.has(word.toLowerCase())) { preservedEnglish += word.length; continue; }
      narrativeEnglish += word.length;
    }
  }
  return { valid: true, total: totalEnglish, narrative: narrativeEnglish, preserved: preservedEnglish };
}

function main() {
  const results = [];
  let invalidCount = 0;
  
  function walk(dir) {
    for (const entry of fs.readdirSync(dir)) {
      const full = path.join(dir, entry);
      const stat = fs.statSync(full);
      if (stat.isDirectory()) walk(full);
      else if (full.endsWith('.json')) {
        const r = analyzeJson(full);
        if (!r.valid) {
          invalidCount++;
          console.error('INVALID JSON: ' + full + ' - ' + r.error);
        } else if (r.total > 0) {
          results.push({ ...r, file: full });
        }
      }
    }
  }
  
  walk('frontend/src/locales/zh');
  results.sort((a, b) => b.narrative - a.narrative);
  
  const grandTotal = results.reduce((s, r) => s + r.total, 0);
  const grandNarrative = results.reduce((s, r) => s + r.narrative, 0);
  const grandPreserved = results.reduce((s, r) => s + r.preserved, 0);
  
  console.log('=== Arkham Horror CN Localization Validation ===');
  console.log('Date: ' + new Date().toISOString());
  console.log('');
  console.log('JSON Validity: ' + (invalidCount === 0 ? 'PASS (0 invalid)' : 'FAIL (' + invalidCount + ' invalid)'));
  console.log('');
  console.log('English Character Stats:');
  console.log('  Total English chars:      ' + grandTotal.toLocaleString());
  console.log('  Narrative (to translate): ' + grandNarrative.toLocaleString() + ' (' + (grandNarrative/grandTotal*100).toFixed(1) + '%)');
  console.log('  Preserved (names, vars):  ' + grandPreserved.toLocaleString() + ' (' + (grandPreserved/grandTotal*100).toFixed(1) + '%)');
  console.log('');
  
  const narrativeFiles = results.filter(r => r.narrative > 1000);
  if (narrativeFiles.length > 0) {
    console.log('Files with >1000 narrative English chars (' + narrativeFiles.length + ' files):');
    for (const r of narrativeFiles) {
      console.log('  ' + r.narrative.toString().padStart(8) + '  ' + r.file);
    }
  } else {
    console.log('All files have <=1000 narrative English chars. Translation appears complete!');
  }
  
  return invalidCount === 0 && grandNarrative === 0;
}

if (require.main === module) {
  const ok = main();
  process.exit(ok ? 0 : 1);
}

module.exports = { analyzeJson };
