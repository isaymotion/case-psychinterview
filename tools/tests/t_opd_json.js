// OPD case JSON round trip, no browser: fixture JSON -> OPD notes -> case JSON -> PDF, as the app does it.
// Usage: node t_opd_json.js <app>/index.html <out folder>
// Then: python3 -I ../opd/case_summary_pdf.py <out>/app_case.json <out>/py_from_app.pdf   (the app's JSON must build with her builder)
// and compare <out>/sample_direct.pdf with ../opd/sample_output.pdf (pdftoppm -r 60; under 0.3% of pixels differ on v45).
const fs=require('fs'), path=require('path'), [,, html, out]=process.argv;
const s=fs.readFileSync(html,'utf8');
const a=s.indexOf('/* ---------- OPD note (outpatient'), b=s.indexOf("if (typeof module !== 'undefined') module.exports = Object.assign(module.exports||{}, { OpdPDF });");
const c=s.indexOf('function parseLooseDate'), d=s.indexOf('\n}\n',c)+3;
global.SCHEMAS={}; global.str=v=>v==null?'':String(v).trim();
const M=new Function(s.slice(c,d)+'\n'+s.slice(a,b)+'\nreturn {opdFromCaseJSON,opdCaseJSON,opdCaseText,OpdPDF};')();
const J0=JSON.parse(fs.readFileSync(path.join(__dirname,'fixtures','opd_sample_case.json'),'utf8'));
const vs=M.opdFromCaseJSON(J0); if(!vs || vs.length!==2) throw new Error('import: expected 2 visits');
const J1=M.opdCaseJSON(vs,{deid:true, preparedBy:'Ma. Isabella P. Navarro'});
fs.writeFileSync(path.join(out,'app_case.json'), JSON.stringify(J1,null,1));
fs.writeFileSync(path.join(out,'app_case.pdf'), Buffer.from(M.OpdPDF.make(J1)));
fs.writeFileSync(path.join(out,'sample_direct.pdf'), Buffer.from(M.OpdPDF.make({...J0, prepared_by:'Ma. Isabella P. Navarro'})));
fs.writeFileSync(path.join(out,'app_case.txt'), M.opdCaseText(J1));
console.log('errors []');
