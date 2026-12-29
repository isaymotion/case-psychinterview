/* ---------- Case presentation slides (.pptx) ----------
   Fills a PowerPoint template's own slide layouts with the case data, so the deck keeps the
   template's backgrounds, colors and fonts. No libraries; runs offline on the iPad.

   To add a template: run  python3 tools/make_template.py "Deck.pptx" templates/<name>.pptx
   (keeps the design, removes the slides), add a line to TEMPLATES below, and add the file to
   FILES in sw.js. Any ordinary PowerPoint deck works: the generator looks for the standard
   layouts (Title Slide, Title and Content, Section Header, Quote, Thank You).

   The slide order follows CASE_FORMAT: change it there to match a department's format.
   Sections added to the case template later are placed automatically, so the deck keeps up
   with changes to the case format. */
const CaseSlides = (() => {
'use strict';

const CREDIT = 'Adapted from a SlidesCarnival template (slidescarnival.com), CC BY 4.0';
const CANVA = { title:'Title Slide', content:'Content 1', section:'Section 1', quote:null, end:'Closing' };
const CANVA_SECTIONS = [1,2,3,4].map(n=>'Section '+n), CANVA_PARTS = [1,2,3,4].map(n=>'Content '+n);
const TEMPLATES = [
  { id:'colorful', name:'Colorful', note:'Cream background, bold color lines and dots',
    file:'templates/colorful.pptx',
    bodyFont:'Calibri', headFont:'Cambria',   // fonts for the text the generator writes; titles keep the template's font
    titleFont:'Arial Black',                   // the template's title font, used to size titles so they fit
    area:{ x:0.8, y:1.95, w:11.73, h:4.72 },  // free space under the title bar, in inches
    badge:{ idx:13, color:'bg2', size:26 },    // the colored circle beside the title shows the slide's first letter
    footer:false,                              // this design has no footer strip
    // each part of the presentation uses its own layout, so the circle changes color: red, blue, orange, green
    partLayouts:['Title and Content','Title and Content - Chart','Title and Content - Table','2_Title and Content'],
    partColors:['accent1','accent2','accent4','accent3'],
    pdf:{ backgrounds:'templates/colorful-bg/' },   // pictures of the layouts for PDF slides: node tools/make_backgrounds.js colorful
    titleInfo:{ x:2.98, y:4.68, w:7.6, h:0.62 },   // patient line under the title on the first slide
    confidential:{ x:0.8, y:6.98, w:8, h:0.3 } },  // confidentiality line at the bottom of the first slide

  { id:'purple', name:'Purple', note:'Navy background with purple and blue waves',
    file:'templates/purple.pptx', palette:'dark', bodyFont:'+mn-lt', headFont:'+mj-lt', charEm:0.55,
    titleFont:820,                               // Tw Cen MT capitals with wide letter spacing
    tones:['accent1','accent4','accent6','accent3','accent5'], riskTone:'accent6',
    riskTones:{ Low:'accent3', Moderate:'accent4', High:'accent6' },
    layouts:{ title:'Title Slide', content:'Title and Chart or Table', section:'Section Header', quote:'Quote', end:'Closing' },
    partColors:['accent1','accent4','accent6','accent3'], slideNumbers:true,
    area:{ x:1.05, y:2.3, w:11.35, h:4.3 },
    titleInfo:{ x:2.8, y:5.55, w:7.73, h:0.75, align:'ctr' }, confidential:{ x:2.8, y:6.95, w:7.73, h:0.3, align:'ctr' },
    pdf:{ backgrounds:'templates/purple-bg/', titleFont:'body' } },

  { id:'spheres', name:'Spheres', note:'Soft gray with floating blue and violet spheres',
    file:'templates/spheres.pptx', palette:'frost', bodyFont:'+mn-lt', headFont:'+mj-lt', charEm:0.55,
    titleFont:620,
    tones:['accent1','accent4'], riskTone:'accent1', riskTones:{ Low:'accent4', Moderate:'accent1', High:'accent1' },
    layouts:{ title:'Title', content:'Title and content 04', section:'Section break 01', quote:null, end:'Closing' },
    partColors:['accent1','accent4','accent1','accent4'], slideNumbers:true,
    area:{ x:1.2, y:2.35, w:10.95, h:4.45 },
    titleInfo:{ x:0.67, y:5.6, w:11.98, h:0.75, align:'ctr' }, confidential:{ x:0.67, y:6.85, w:11.98, h:0.3, align:'ctr' },
    pdf:{ backgrounds:'templates/spheres-bg/', titleFont:'body' } },

  { id:'unicorn', name:'Unicorn', note:'Pastel holographic gradient',
    file:'templates/unicorn.pptx', palette:'frost', bodyFont:'+mn-lt', headFont:'+mj-lt', charEm:0.55,
    titleFont:840,                               // Arial bold capitals with wide letter spacing
    tones:['accent4','accent2','accent3','accent1','accent6'], riskTone:'accent1',
    riskTones:{ Low:'accent6', Moderate:'accent4', High:'accent1' },
    colors:{ label:'dk2', head:'tx1', stat:'dk2', chipLine:'dk2' },
    layouts:{ title:'Title Slide', content:'Title Only', section:'Section Header', quote:'Quote', end:'Closing' },
    partColors:['dk2','tx1','dk2','tx1'], slideNumbers:true,
    area:{ x:1.0, y:2.6, w:11.33, h:3.9 },
    titleInfo:{ x:1.18, y:6.0, w:10.98, h:0.7 }, confidential:{ x:1.18, y:7.0, w:10.98, h:0.3 },
    pdf:{ backgrounds:'templates/unicorn-bg/', titleFont:'body' } },

  { id:'pedia', name:'Pedia', note:'Bright pastel colors with reading kids',
    file:'templates/pedia.pptx', palette:'frost', bodyFont:'+mn-lt', headFont:'+mj-lt',
    titleFont:680,                               // Calibri bold capitals
    tones:['accent1','accent3','accent4','accent6'], riskTone:'accent4',
    riskTones:{ Low:'accent3', Moderate:'accent2', High:'accent4' },
    layouts:{ title:'Content 2', content:'Two Content 1', section:'Title + Picture', quote:null, end:'Title Only' },
    // each part has its own color: section slide and content slides match
    sectionLayouts:['Title + Picture','Title + Subtitle + Picture','Title + Subtitle','Title Only'],
    partLayouts:['Two Content 1','Table + Content','Two Content 2','Two Content 3'],
    partColors:['accent1','accent3','accent4','accent6'], slideNumbers:true,
    area:{ x:1.36, y:2.05, w:10.3, h:4.6 },
    titleInfo:{ x:1.36, y:6.5, w:5.6, h:0.55 }, confidential:{ x:1.36, y:7.1, w:6, h:0.3 },
    pdf:{ backgrounds:'templates/pedia-bg/', titleFont:'body' } },

  /* Adapted from SlidesCarnival decks made in Canva: built by tools/canva_template.py (dev-tools), which gives all five the same ten layouts */
  { id:'machines', name:'Machines', note:'Bright gears, pulleys and pipes', credit:CREDIT,
    file:'templates/machines.pptx', palette:'light', bodyFont:'+mn-lt', headFont:'+mj-lt', titleFont:640,
    tones:['accent1','accent3','accent4','accent2'], riskTone:'accent6', riskTones:{ Low:'accent3', Moderate:'accent4', High:'accent6' },
    layouts:CANVA, sectionLayouts:CANVA_SECTIONS, partLayouts:CANVA_PARTS, partColors:['accent1','accent3','accent4','accent2'], slideNumbers:true, area:{ x:0.95, y:1.95, w:11.43, h:4.6 },
    titleInfo:{ x:2.6, y:0.42, w:8.2, h:0.6, align:'ctr' }, confidential:{ x:2.6, y:6.98, w:8.2, h:0.27, align:'ctr' },
    pdf:{ backgrounds:'templates/machines-bg/', titleFont:'body' } },

  { id:'floral', name:'Floral', note:'Teal, navy and lilac with bold flowers', credit:CREDIT,
    file:'templates/floral.pptx', palette:'light', bodyFont:'+mn-lt', headFont:'+mj-lt', titleFont:660,
    tones:['accent1','accent2','accent3','accent4'], riskTone:'accent6', riskTones:{ Low:'accent4', Moderate:'accent6', High:'accent3' },
    layouts:CANVA, sectionLayouts:CANVA_SECTIONS, partLayouts:CANVA_PARTS, partColors:['accent1','accent2','accent3','accent4'], slideNumbers:true, area:{ x:0.95, y:1.95, w:11.43, h:4.6 },
    titleInfo:{ x:2.6, y:2.02, w:8.13, h:0.6, align:'ctr' }, confidential:{ x:2.6, y:2.72, w:8.13, h:0.27, align:'ctr' },
    pdf:{ backgrounds:'templates/floral-bg/', titleFont:'body' } },

  { id:'magnets', name:'Magnets', note:'Light gray with red and blue magnets', credit:CREDIT,
    file:'templates/magnets.pptx', palette:'light', bodyFont:'+mn-lt', headFont:'+mj-lt', titleFont:'Arial Black',
    tones:['accent2','accent1','accent3','accent6'], riskTone:'accent1', riskTones:{ Low:'accent3', Moderate:'accent4', High:'accent1' },
    layouts:CANVA, sectionLayouts:CANVA_SECTIONS, partLayouts:CANVA_PARTS, partColors:['accent2','accent1','accent3','accent6'], slideNumbers:true, area:{ x:0.95, y:1.95, w:11.43, h:4.6 },
    titleInfo:{ x:1.8, y:6.62, w:9.2, h:0.6, align:'ctr' }, confidential:{ x:1.8, y:7.2, w:9.2, h:0.27, align:'ctr' },
    pdf:{ backgrounds:'templates/magnets-bg/', titleFont:'body' } },

  { id:'transformation', name:'Energy Transformation', note:'Blue sky with a sunny power plant', credit:CREDIT,
    file:'templates/transformation.pptx', palette:'light', bodyFont:'+mn-lt', headFont:'+mj-lt', titleFont:640,
    tones:['accent1','accent2','accent5','accent3'], riskTone:'accent6', riskTones:{ Low:'accent3', Moderate:'accent4', High:'accent6' },
    layouts:CANVA, sectionLayouts:CANVA_SECTIONS, partLayouts:CANVA_PARTS, partColors:['accent1','accent2','accent5','accent3'], slideNumbers:true, area:{ x:0.95, y:1.95, w:11.43, h:4.6 },
    titleInfo:{ x:2.9, y:3.18, w:7.53, h:0.6, align:'ctr' }, confidential:{ x:2.9, y:3.84, w:7.53, h:0.27, align:'ctr' },
    pdf:{ backgrounds:'templates/transformation-bg/', titleFont:'body' } },

  { id:'electricity', name:'Electricity', note:'Bulbs, wires and batteries in a gold frame', credit:CREDIT,
    file:'templates/electricity.pptx', palette:'light', bodyFont:'+mn-lt', headFont:'+mj-lt', titleFont:640,
    tones:['accent2','accent1','accent3','accent5'], riskTone:'accent1', riskTones:{ Low:'accent3', Moderate:'accent4', High:'accent1' },
    layouts:CANVA, sectionLayouts:CANVA_SECTIONS, partLayouts:CANVA_PARTS, partColors:['accent2','accent1','accent3','accent5'], slideNumbers:true, area:{ x:0.95, y:1.95, w:11.43, h:4.6 },
    titleInfo:{ x:2.4, y:1.12, w:8.53, h:0.6, align:'ctr' }, confidential:{ x:2.4, y:1.8, w:8.53, h:0.27, align:'ctr' },
    pdf:{ backgrounds:'templates/electricity-bg/', titleFont:'body' } }
];
// the small picture in the design picker: the title slide's artwork
TEMPLATES.forEach(t => { t.thumb = t.pdf.backgrounds + (t.id==='pedia' ? 'slideLayout13' : 'slideLayout1') + '.jpg'; });

/* Parts of the presentation, in order. Section ids are the ones in the case template. */
const CASE_FORMAT = [
  { part:'History', sections:['idd','cc','src','premorbid','hpi','ros','pph','safety','med','obgyn','sub','fam','famprof','soc'] },
  { part:'Examination', sections:['rosmed','pe','neuro','mse'] },
  { part:'Course in the wards', sections:['adm','course','labs'] },
  { part:'Assessment and management', sections:['salient','ddx','dx','form','risk','prog','plan'] },
  { part:'Discussion', sections:['disc'] }
];
// Sections that are not slides of their own: encounter details, and the presentation details used on the title slide
const NOT_SLIDES = ['enc','pres'];

const EMU = 914400, E = n => Math.round(n*EMU);
const enc = new TextEncoder(), dec = new TextDecoder();
const S = v => (typeof v==='string' ? v.trim() : '');
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F￾￿]/g,'');
const NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"';
const REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships';
const XMLH = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';

/* ===== ZIP: read (stored or deflated) and write (stored) ===== */
const CRC_T = (()=>{ const t=new Uint32Array(256); for(let n=0;n<256;n++){ let c=n; for(let k=0;k<8;k++) c = c&1 ? 0xEDB88320^(c>>>1) : c>>>1; t[n]=c>>>0; } return t; })();
const crc32 = b => { let c=0xFFFFFFFF; for(let i=0;i<b.length;i++) c = CRC_T[(c^b[i])&0xFF]^(c>>>8); return (c^0xFFFFFFFF)>>>0; };

async function unzip(buf){
  const u8 = buf instanceof Uint8Array ? buf : new Uint8Array(buf);
  const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);
  let e=-1; for(let i=u8.length-22; i>=Math.max(0,u8.length-66000); i--){ if(dv.getUint32(i,true)===0x06054b50){ e=i; break; } }
  if(e<0) throw new Error('not-pptx');
  const count=dv.getUint16(e+10,true); let p=dv.getUint32(e+16,true);
  const out = new Map();
  for(let k=0;k<count;k++){
    if(dv.getUint32(p,true)!==0x02014b50) break;
    const method=dv.getUint16(p+10,true), csize=dv.getUint32(p+20,true), nlen=dv.getUint16(p+28,true), xlen=dv.getUint16(p+30,true), clen=dv.getUint16(p+32,true), off=dv.getUint32(p+42,true);
    const name = dec.decode(u8.subarray(p+46, p+46+nlen));
    p += 46+nlen+xlen+clen;
    if(name.endsWith('/')) continue;
    const start = off+30+dv.getUint16(off+26,true)+dv.getUint16(off+28,true);
    const raw = u8.subarray(start, start+csize);
    if(method===0) out.set(name, raw.slice());
    else if(method===8){
      if(typeof DecompressionStream==='undefined') throw new Error('old-ios');
      const stream = new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
      out.set(name, new Uint8Array(await new Response(stream).arrayBuffer()));
    } else throw new Error('unsupported');
  }
  return out;
}

function zip(files){ // files: Map name -> Uint8Array | string
  const now=new Date();
  const dtime=(now.getHours()<<11)|(now.getMinutes()<<5)|(now.getSeconds()>>1);
  const ddate=((now.getFullYear()-1980)<<9)|((now.getMonth()+1)<<5)|now.getDate();
  const names = [...files.keys()].sort((a,b)=> a==='[Content_Types].xml' ? -1 : b==='[Content_Types].xml' ? 1 : 0);
  const chunks=[], central=[]; let off=0;
  for(const name of names){
    const v=files.get(name), nb=enc.encode(name), db = typeof v==='string' ? enc.encode(v) : v, crc=crc32(db);
    const h=new DataView(new ArrayBuffer(30));
    h.setUint32(0,0x04034b50,true); h.setUint16(4,20,true); h.setUint16(6,0x0800,true); h.setUint16(8,0,true);
    h.setUint16(10,dtime,true); h.setUint16(12,ddate,true); h.setUint32(14,crc,true); h.setUint32(18,db.length,true); h.setUint32(22,db.length,true);
    h.setUint16(26,nb.length,true); h.setUint16(28,0,true);
    chunks.push(new Uint8Array(h.buffer), nb, db);
    const c=new DataView(new ArrayBuffer(46));
    c.setUint32(0,0x02014b50,true); c.setUint16(4,20,true); c.setUint16(6,20,true); c.setUint16(8,0x0800,true); c.setUint16(10,0,true);
    c.setUint16(12,dtime,true); c.setUint16(14,ddate,true); c.setUint32(16,crc,true); c.setUint32(20,db.length,true); c.setUint32(24,db.length,true);
    c.setUint16(28,nb.length,true); c.setUint32(42,off,true);
    central.push(new Uint8Array(c.buffer), nb);
    off += 30+nb.length+db.length;
  }
  const csize=central.reduce((a,b)=>a+b.length,0);
  const e=new DataView(new ArrayBuffer(22));
  e.setUint32(0,0x06054b50,true); e.setUint16(8,names.length,true); e.setUint16(10,names.length,true); e.setUint32(12,csize,true); e.setUint32(16,off,true);
  const all=[...chunks,...central,new Uint8Array(e.buffer)], out=new Uint8Array(all.reduce((a,b)=>a+b.length,0));
  let q=0; for(const a of all){ out.set(a,q); q+=a.length; }
  return out;
}

/* ===== Package helpers ===== */
const relsPath = part => { const i=part.lastIndexOf('/'); return part.slice(0,i+1)+'_rels/'+part.slice(i+1)+'.rels'; };
function resolve(fromPart, target){
  if(target.startsWith('/')) return target.slice(1);
  const parts = fromPart.split('/'); parts.pop();
  for(const seg of target.split('/')){ if(seg==='..') parts.pop(); else if(seg!=='.' && seg!=='') parts.push(seg); }
  return parts.join('/');
}
function readRels(files, part){
  const b = files.get(relsPath(part)); if(!b) return [];
  const x = dec.decode(b), out=[];
  x.replace(/<Relationship\b([^>]*?)\/?>/g, (m,a)=>{
    const g = k => { const r=a.match(new RegExp('\\b'+k+'="([^"]*)"')); return r?r[1]:''; };
    out.push({ id:g('Id'), type:g('Type'), target:g('Target'), external:g('TargetMode')==='External' });
    return m;
  });
  return out;
}
const attr = (tag, k) => { const m=tag.match(new RegExp('\\b'+k+'="([^"]*)"')); return m?m[1]:null; };

/* Placeholders of a layout or master: type, idx and position (inches) when given */
function placeholders(xml){
  const out=[];
  const re = /<p:sp>([\s\S]*?)<\/p:sp>/g; let m;
  while((m=re.exec(xml))){
    const sp=m[1], ph=sp.match(/<p:ph\b[^>]*>/); if(!ph) continue;
    const off=sp.match(/<a:off x="(-?\d+)" y="(-?\d+)"\s*\/>\s*<a:ext cx="(\d+)" cy="(\d+)"/);
    // How the placeholder draws text (used for the PDF): anchor, alignment, line spacing, insets, fill and shape
    const bp=(sp.match(/<a:bodyPr\b[^>]*>/)||[''])[0], lv=(sp.match(/<a:lvl1pPr\b[^>]*>[\s\S]*?<\/a:lvl1pPr>|<a:lvl1pPr\b[^>]*\/>/)||[''])[0];
    const spPr=(sp.match(/<p:spPr\b[^>]*>[\s\S]*?<\/p:spPr>/)||[''])[0], fill=spPr.match(/<a:solidFill>\s*<a:(?:schemeClr|srgbClr) val="(\w+)"/);
    const ins = k => { const v=attr(bp,k); return v==null ? null : +v/EMU; };
    out.push({ type: attr(ph[0],'type') || 'obj', idx: attr(ph[0],'idx'), rawType: attr(ph[0],'type'),
      box: off ? { x:+off[1]/EMU, y:+off[2]/EMU, w:+off[3]/EMU, h:+off[4]/EMU } : null,
      anchor: attr(bp,'anchor'), align: attr(lv,'algn'), lnSpc: (lv.match(/<a:lnSpc>\s*<a:spcPct val="(\d+)"/)||[])[1] ? +(lv.match(/<a:lnSpc>\s*<a:spcPct val="(\d+)"/)[1])/100000 : null,
      inset: [ins('lIns'), ins('tIns'), ins('rIns'), ins('bIns')], fill: fill ? fill[1] : null,
      geom: (spPr.match(/<a:prstGeom prst="(\w+)"/)||[])[1] || null, rot: +(attr((spPr.match(/<a:xfrm\b[^>]*>/)||[''])[0],'rot')||0)/60000, ...runStyle(lv) });
  }
  return out;
}
// Text color, capitals and bold of a level-1 paragraph style
function runStyle(lv){
  const d=(lv.match(/<a:defRPr\b[^>]*\/>|<a:defRPr\b[^>]*>[\s\S]*?<\/a:defRPr>/)||[''])[0], tag=(d.match(/<a:defRPr\b[^>]*>/)||[''])[0];
  const c=d.match(/<a:solidFill>\s*<a:(?:schemeClr|srgbClr) val="(\w+)"\s*(\/>|>([\s\S]*?)<\/a:(?:schemeClr|srgbClr)>)/);
  // brightness changes as "color@lumMod,lumOff" (for the PDF)
  const mod = c && c[3] ? [(c[3].match(/lumMod val="(\d+)"/)||[])[1]||100000, (c[3].match(/lumOff val="(\d+)"/)||[])[1]||0] : null;
  return { color: c ? c[1] + (mod ? '@'+mod.join(',') : '') : null, cap: attr(tag,'cap'), b: attr(tag,'b') };
}

/* ===== Template ===== */
async function loadTemplate(buf, cfg){
  cfg = cfg || {};
  const files = await unzip(buf);
  const T = t => files.has(t) ? dec.decode(files.get(t)) : '';
  if(!files.has('ppt/presentation.xml')) throw new Error('not-pptx');
  // Remove the template's own slides; keep masters, layouts, theme and media
  for(const k of [...files.keys()]) if(/^ppt\/(slides|notesSlides|comments)\//.test(k) || /^ppt\/(commentAuthors|authors)\.xml$/.test(k)) files.delete(k);
  let pres = T('ppt/presentation.xml');
  pres = pres.replace(/<p:sldIdLst>[\s\S]*?<\/p:sldIdLst>|<p:sldIdLst\s*\/>/,'').replace(/<p:custShowLst>[\s\S]*?<\/p:custShowLst>/,'')
             .replace(/<p:ext uri="\{521415D9-36F7-43E2-AB2F-B90AF26B5E84\}">[\s\S]*?<\/p:ext>/,'');   // slide sections
  files.set('ppt/presentation.xml', enc.encode(pres));
  let prels = T('ppt/_rels/presentation.xml.rels').replace(/<Relationship\b[^>]*Type="[^"]*\/(slide|commentAuthors|authors)"[^>]*\/>/g,'');
  files.set('ppt/_rels/presentation.xml.rels', enc.encode(prels));

  const pr = readRels(files, 'ppt/presentation.xml');
  const masterRel = pr.find(r=>/\/slideMaster$/.test(r.type)); if(!masterRel) throw new Error('not-pptx');
  const master = resolve('ppt/presentation.xml', masterRel.target);
  const notesRel = pr.find(r=>/\/notesMaster$/.test(r.type));
  const masterPh = placeholders(T(master));
  const layouts = readRels(files, master).filter(r=>/\/slideLayout$/.test(r.type)).map(r=>{
    const path = resolve(master, r.target), x = T(path);
    const tag = (x.match(/<p:sldLayout\b[^>]*>/)||[''])[0];
    return { path, name: (x.match(/<p:cSld\b[^>]*name="([^"]*)"/)||[])[1] || '', type: attr(tag,'type') || '', ph: placeholders(x) };
  });
  if(!layouts.length) throw new Error('not-pptx');
  // Theme colors (for drawing the PDF)
  const themeRel = readRels(files, master).find(r=>/\/theme$/.test(r.type));
  const themeXml = themeRel ? T(resolve(master, themeRel.target)) : '';
  const theme = {};
  ['dk1','lt1','dk2','lt2','accent1','accent2','accent3','accent4','accent5','accent6','hlink','folHlink'].forEach(k=>{
    const m = themeXml.match(new RegExp('<a:'+k+'>\\s*<a:(?:srgbClr val="([0-9A-Fa-f]{6})"|sysClr[^>]*lastClr="([0-9A-Fa-f]{6})")')); if(m) theme[k]=(m[1]||m[2]).toUpperCase(); });
  const mx = T(master), mbg = mx.match(/<p:bg>[\s\S]*?<a:(?:schemeClr|srgbClr) val="(\w+)"/);
  const sz = pres.match(/<p:sldSz cx="(\d+)" cy="(\d+)"/);
  const W = sz ? +sz[1]/EMU : 13.333, H = sz ? +sz[2]/EMU : 7.5;

  const find = (...tests) => { for(const t of tests){ const l=layouts.find(t); if(l) return l; } return null; };
  const byName = re => l => re.test(l.name.trim());
  const L = {};
  const named = n => n ? layouts.find(l=>l.name.trim().toLowerCase()===String(n).trim().toLowerCase()) || null : null;
  const pick = cfg.layouts || {};
  L.title   = named(pick.title) || find(l=>l.type==='title', byName(/^title slide$/i)) || layouts[0];
  L.content = named(pick.content) || find(byName(/^title and content$/i), l=>l.type==='obj', byName(/^title only$/i), l=>l.type==='titleOnly') || L.title;
  L.section = named(pick.section) || find(l=>l.type==='secHead', byName(/section/i)) || L.title;
  L.quote   = pick.quote===null ? null : named(pick.quote) || find(byName(/quote/i));
  L.end     = named(pick.end) || find(byName(/thank|closing|end/i)) || L.section;
  L.parts   = (cfg.partLayouts||[]).map(named).filter(Boolean);
  L.sections = (cfg.sectionLayouts||[]).map(named).filter(Boolean);

  // Where content goes: the template's setting, else the master's body box, else safe margins
  const mb = (masterPh.find(p=>p.type==='body') || {}).box;
  const area = cfg.area || (mb ? { x:mb.x, y:mb.y, w:mb.w, h:Math.min(mb.h, H-mb.y-0.6) } : { x:0.6, y:1.6, w:W-1.2, h:H-2.3 });
  // A placeholder's box, inherited from the master when the layout leaves it out
  const boxOf = (layout, p) => p.box || ((masterPh.find(m=>m.type===p.type) || masterPh.find(m=>m.idx!=null && m.idx===p.idx) || {}).box) || null;
  // Placeholder drawing settings, from the layout or else the master
  const styleOf = tag => runStyle((mx.match(new RegExp('<p:'+tag+'>[\\s\\S]*?<\\/a:lvl1pPr>'))||[''])[0]);
  const mStyle = { title: styleOf('titleStyle'), body: styleOf('bodyStyle'), other: styleOf('otherStyle') };
  const phInfo = (layout, p) => { const kind = p.type==='ctrTitle'||p.type==='title' ? 'title' : p.type==='subTitle'||p.type==='obj'||p.type==='body' ? 'body' : p.type;
    const m = masterPh.find(x=>x.type===kind) || {}, ms = mStyle[kind] || mStyle.other;
    const pick = k => p[k]!=null ? p[k] : m[k]!=null ? m[k] : ms[k];
    return { box: boxOf(layout,p), anchor: pick('anchor') || 't', align: pick('align') || 'l', lnSpc: pick('lnSpc') || (/title/i.test(p.type)?0.9:1),
      color: pick('color') || 'tx1', cap: pick('cap'), b: pick('b')==='1', rot: p.box ? p.rot : (m.rot||0),
      inset: [0,1,2,3].map(i=> p.inset[i]!=null ? p.inset[i] : m.inset && m.inset[i]!=null ? m.inset[i] : (i%2?0.05:0.1)), fill: p.fill, geom: p.geom }; };
  return { files, layouts, L, area, W, H, boxOf, phInfo, theme, bg: mbg ? mbg[1] : 'bg1', notesMaster: notesRel ? resolve('ppt/presentation.xml', notesRel.target) : null,
    bodyFont: cfg.bodyFont || '+mn-lt', headFont: cfg.headFont || '+mj-lt', badge: cfg.badge, titleInfo: cfg.titleInfo || null, footerText: cfg.footerText || '',
    titleFont: cfg.titleFont || '', confidential: cfg.confidential || null, slideNumbers: !!cfg.slideNumbers, footer: cfg.footer!==false, partColors: cfg.partColors || ['accent1','accent2','accent4','accent3','accent6','tx2'] };
}

/* ===== Drawing ===== */
// Colors are theme colors, so another template recolors the deck: "accent2", "accent2:tint", "accent2:dark", "tx1", "bg1"
const ALPHA = { glass:12, glass2:6, glassline:30, frost:62, frost2:40, hair:22 };
function clr(c){
  const [v, mod] = String(c).split(':');
  if(ALPHA[mod]) return `<a:schemeClr val="${v}"><a:alpha val="${ALPHA[mod]*1000}"/></a:schemeClr>`;
  if(/^[0-9A-Fa-f]{6}$/.test(v)) return `<a:srgbClr val="${v.toUpperCase()}"/>`;
  const m = mod==='tint' ? '<a:lumMod val="20000"/><a:lumOff val="80000"/>' : mod==='soft' ? '<a:lumMod val="40000"/><a:lumOff val="60000"/>' :
            mod==='dark' ? '<a:lumMod val="75000"/>' : mod==='line' ? '<a:lumMod val="85000"/>' : mod==='muted' ? '<a:lumMod val="65000"/><a:lumOff val="35000"/>' : '';
  return `<a:schemeClr val="${v}">${m}</a:schemeClr>`;
}
// plain: text in a template placeholder keeps the template's own font and size unless a run sets them
function rpr(r, fonts, plain){
  const font = r.font==='head' ? fonts.head : r.font==='head-template' ? '+mj-lt' : r.font==='body' || (!r.font && !plain) ? fonts.body : r.font;
  const sz = r.sz || (plain ? 0 : 14);
  return `<a:rPr lang="en-US"${sz?` sz="${Math.round(sz*100)}"`:''}${r.b?' b="1"':''}${r.i?' i="1"':''} dirty="0">${r.color?`<a:solidFill>${clr(r.color)}</a:solidFill>`:''}${font?`<a:latin typeface="${esc(font)}"/><a:cs typeface="${esc(font)}"/>`:''}</a:rPr>`;
}
// paragraph: { runs:[{t,b,i,sz,color,font}], bullet, align, after, before }
function paraXML(p, fonts, plain){
  if(plain){
    const runs = (p.runs||[]).filter(r=>r.t!=='' && r.t!=null).map(r=> r.fld==='slidenum'
      ? `<a:fld id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum">${rpr(r,fonts,true)}<a:t>${esc(r.t)}</a:t></a:fld>`
      : `<a:r>${rpr(r,fonts,true)}<a:t>${esc(r.t)}</a:t></a:r>`).join('');
    return `<a:p>${p.align?`<a:pPr algn="${p.align}"/>`:''}${runs}</a:p>`;
  }
  const pp = `<a:pPr${p.bullet?' marL="228600" indent="-228600"':' marL="0" indent="0"'}${p.align?` algn="${p.align}"`:''}>`+
    (p.line?`<a:lnSpc><a:spcPct val="${p.line}"/></a:lnSpc>`:'')+
    `<a:spcBef><a:spcPts val="${Math.round((p.before||0)*100)}"/></a:spcBef><a:spcAft><a:spcPts val="${Math.round((p.after||0)*100)}"/></a:spcAft>`+
    (p.bullet?'<a:buFont typeface="Arial"/><a:buChar char="&#8226;"/>':'<a:buNone/>')+'</a:pPr>';
  const runs = (p.runs||[]).filter(r=>r.t!=='' && r.t!=null).map(r=>`<a:r>${rpr(r,fonts)}<a:t>${esc(r.t)}</a:t></a:r>`).join('');
  const last = (p.runs||[])[0] || {};
  return `<a:p>${pp}${runs}<a:endParaRPr lang="en-US" sz="${Math.round((last.sz||14)*100)}" dirty="0"/></a:p>`;
}

class SlideCtx {
  constructor(tpl, layout){ this.tpl=tpl; this.layout=layout; this.id=1; this.shapes=[]; this.items=[]; this.notes=''; this.fonts={ body:tpl.bodyFont, head:tpl.headFont }; }
  P(list, plain){ return list.map(p=>paraXML(p, this.fonts, plain)).join(''); }
  ph(type, paras, opts={}){
    const lay = this.layout.ph;
    const p = typeof type==='function' ? lay.find(type) : lay.find(x=>x.type===type);
    if(!p) return null;
    const id=++this.id;
    this.items.push({ kind:'ph', ph:p, info:this.tpl.phInfo(this.layout, p), paras });
    this.shapes.push(`<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="${esc(opts.name||('Placeholder '+id))}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph${p.rawType?` type="${p.rawType}"`:''}${p.idx!=null?` idx="${p.idx}"`:''}/></p:nvPr></p:nvSpPr><p:spPr/>`+
      `<p:txBody><a:bodyPr${opts.anchor?` anchor="${opts.anchor}"`:''}/><a:lstStyle/>${this.P(paras, true)}</p:txBody></p:sp>`);
    return p;
  }
  shape(o){ // {x,y,w,h, geom, adj, fill, line, lineW, paras, inset, anchor, name, shadow}
    const id=++this.id, ins=o.inset||[0.14,0.1,0.14,0.1];
    this.items.push({ kind:'shape', o:{ ...o, inset:ins } });
    if(o.pts){ // a free line through points (inches): its box is worked out here
      const xs=o.pts.map(p=>p[0]), ys=o.pts.map(p=>p[1]); o.x=Math.min(...xs); o.y=Math.min(...ys); o.w=Math.max(Math.max(...xs)-o.x, 0.002); o.h=Math.max(Math.max(...ys)-o.y, 0.002); }
    const geom = o.pts ? `<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="${E(o.w)}" h="${E(o.h)}"${o.fill?'':' fill="none"'}>`+
        o.pts.map((p,i)=>`<a:${i?'lnTo':'moveTo'}><a:pt x="${E(p[0]-o.x)}" y="${E(p[1]-o.y)}"/></a:${i?'lnTo':'moveTo'}>`).join('')+(o.close?'<a:close/>':'')+`</a:path></a:pathLst></a:custGeom>`
      : `<a:prstGeom prst="${o.geom||'rect'}"><a:avLst>${o.adj!=null?`<a:gd name="adj" fmla="val ${o.adj}"/>`:''}</a:avLst></a:prstGeom>`;
    const fill = o.fill ? `<a:solidFill>${clr(o.fill)}</a:solidFill>` : '<a:noFill/>';
    const ln = o.line ? `<a:ln w="${E(o.lineW||0.014)}"><a:solidFill>${clr(o.line)}</a:solidFill>${o.dash==='sparse'?'<a:custDash><a:ds d="100000" sp="450000"/></a:custDash>':o.dash?`<a:prstDash val="${{dot:'sysDot', dashdot:'dashDot', dashdotdot:'lgDashDotDot', short:'sysDash'}[o.dash]||'dash'}"/>`:''}${o.pts?'<a:round/>':''}</a:ln>` : '<a:ln><a:noFill/></a:ln>';
    const fx = o.shadow ? '<a:effectLst><a:outerShdw blurRad="76200" dist="19050" dir="5400000" algn="t" rotWithShape="0"><a:prstClr val="black"><a:alpha val="16000"/></a:prstClr></a:outerShdw></a:effectLst>' : '';
    const tx = o.paras ? `<p:txBody><a:bodyPr wrap="square" lIns="${E(ins[0])}" tIns="${E(ins[1])}" rIns="${E(ins[2])}" bIns="${E(ins[3])}" anchor="${o.anchor||'t'}" rtlCol="0"><a:noAutofit/></a:bodyPr><a:lstStyle/>${this.P(o.paras)}</p:txBody>` : '';
    const isText = o.paras && !o.fill && !o.line;
    this.shapes.push(`<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="${esc(o.name||('Shape '+id))}"/><p:cNvSpPr${isText?' txBox="1"':''}/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm${o.flipV?' flipV="1"':''}><a:off x="${E(o.x)}" y="${E(o.y)}"/><a:ext cx="${E(o.w)}" cy="${E(o.h)}"/></a:xfrm>${geom}${fill}${ln}${fx}</p:spPr>${tx}</p:sp>`);
  }
  table(o){ // {x,y,w, cols:[w...], rows:[{cells:[paras[]], fill:[...], h}], name}
    this.items.push({ kind:'table', o:{ ...o, line:PAL.line, fill0:PAL.row(0) } });
    const id=++this.id, cell=(paras, fill)=>`<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>${this.P(paras.length?paras:[{runs:[{t:''}]}])}</a:txBody><a:tcPr marL="${E(0.1)}" marR="${E(0.1)}" marT="${E(0.06)}" marB="${E(0.06)}">`+
      ['lnL','lnR','lnT','lnB'].map(k=>`<a:${k} w="9525"><a:solidFill>${clr(PAL.line)}</a:solidFill></a:${k}>`).join('')+`<a:solidFill>${clr(fill||PAL.row(0))}</a:solidFill></a:tcPr></a:tc>`;
    const H = o.rows.reduce((a,r)=>a+r.h,0);
    this.shapes.push(`<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="${id}" name="${esc(o.name||('Table '+id))}"/><p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>`+
      `<p:xfrm><a:off x="${E(o.x)}" y="${E(o.y)}"/><a:ext cx="${E(o.cols.reduce((a,b)=>a+b,0))}" cy="${E(H)}"/></p:xfrm><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl><a:tblPr firstRow="1" bandRow="1"/>`+
      `<a:tblGrid>${o.cols.map(w=>`<a:gridCol w="${E(w)}"/>`).join('')}</a:tblGrid>`+
      o.rows.map(r=>`<a:tr h="${E(r.h)}">${r.cells.map((c,i)=>cell(c, r.fill && r.fill[i])).join('')}</a:tr>`).join('')+
      `</a:tbl></a:graphicData></a:graphic></p:graphicFrame>`);
  }
  xml(){
    return `${XMLH}<p:sld ${NS}><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>${this.shapes.join('')}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>`;
  }
}

/* ===== Text measuring (estimates, kept on the generous side so text stays inside its box) ===== */
let CHAR_EM = 0.5;     // average character width of the body font, in ems, with some slack (set per template)
function lineCount(text, widthIn, pt){
  const per = Math.max(6, Math.floor(widthIn / (pt/72*CHAR_EM)));
  let n=0;
  String(text).split(/\n/).forEach(par=>{
    let len=0, lines=1;
    par.split(/\s+/).filter(Boolean).forEach(w=>{
      let wl=w.length;
      while(wl>per){ if(len){ lines++; len=0; } wl-=per; lines++; }
      if(len===0) len=wl; else if(len+1+wl<=per) len+=1+wl; else { lines++; len=wl; }
    });
    n+=lines;
  });
  return n;
}
const LH = pt => pt*1.22/72;
const parasHeight = (list, widthIn) => list.reduce((a,p)=>{ const pt=(p.runs[0]&&p.runs[0].sz)||14; const t=p.runs.map(r=>r.t).join(''); return a + lineCount(t, widthIn-(p.bullet?0.25:0), pt)*LH(pt)*((p.line||100000)/100000) + ((p.after||0)+(p.before||0))/72; }, 0);

/* ===== Case data to slide content ===== */
/* Colors of the boxes, labels and tables the generator draws. A template picks a palette that suits its
   background (light: tinted boxes; frost: see-through white boxes; dark: see-through boxes with light text),
   the accent colors to rotate through, and its colors for risk. */
const PALETTES = {
  light: { card:t=>t+':tint', label:t=>t+':dark', text:'tx1', free:'tx1', head:t=>t+':dark', headText:'bg1', row:(i,t)=> i%2 ? t+':tint' : 'bg1', line:'bg1:line', chipLine:t=>t+':soft', stat:t=>t+':dark', barText:'bg1' },
  frost: { card:()=>'lt1:frost', label:t=>t+':dark', text:'tx1', free:'tx1', head:t=>t+':dark', headText:'bg1', row:i=> i%2 ? 'lt1:frost2' : 'lt1:frost', line:'tx1:hair', chipLine:t=>t+':dark', stat:t=>t+':dark', barText:'bg1' },
  dark:  { card:()=>'lt1:glass', label:t=>t, text:'lt1', free:'lt1', head:t=>t, headText:'dk1', row:i=> i%2 ? 'lt1:glass2' : 'lt1:glass', line:'lt1:glassline', chipLine:t=>t, stat:t=>t, barText:'dk1' }
};
let PAL = null, TONES = [], RISK_TONE = {}, RISK = 'accent1', MSE_TONE = 'accent2';
function usePalette(cfg){
  const base = PALETTES[cfg.palette || 'light'], over = cfg.colors || {};
  PAL = { ...base };
  Object.entries(over).forEach(([k,v]) => { PAL[k] = typeof base[k]==='function' ? () => v : v; });
  TONES = cfg.tones || ['accent2','accent4','accent3','accent6','accent1'];
  RISK_TONE = cfg.riskTones || { Low:'accent3', Moderate:'accent4', High:'accent1' };
  RISK = cfg.riskTone || 'accent1'; MSE_TONE = TONES[0];
  CHAR_EM = cfg.charEm || 0.5;
}
// Text size: FS scales the reading text. FS0 is the deck's smallest size (1 = Normal, 1.3 = Large), set in generate();
// each section then grows up to FS_MAX while it still fits on the same number of slides (see paginate)
let FS=1, FS0=1, BODY=14, LABEL=12.5;
let FS_MAX = 2.3;
const z = n => Math.round(n*FS*10)/10;
const zs = n => Math.round(n*Math.min(FS,1.5)*10)/10;   // number tiles grow less than reading text
const setFS = f => { FS=f; BODY=z(14); LABEL=z(12.5); };

const asList = v => Array.isArray(v) ? v.filter(x=>S(x)) : [];
const firstLetter = t => (String(t).match(/[A-Za-z0-9]/)||['•'])[0].toUpperCase();
const quoteIt = s => /^["“]/.test(s) ? s : '“'+s+'”';

// One field as plain text (for table cells, notes and short facts)
function fieldText(f, d){
  const v=d[f.id];
  switch(f.t){
    case 'text': case 'area': return f.quote ? quoteIt(S(v)) : S(v);
    case 'checks': return asList(v).join(', ');
    case 'radio': { const det=S(d[f.id+'__d']); return [v||'', det].filter(Boolean).join(v&&det?'. ':''); }
    case 'radios': return (f.scale && typeof scaleLine==='function' ? [scaleLine(f,d)] : []).concat(f.p.filter(([k])=>v&&v[k]).map(([k])=>k+': '+v[k])).join('; ');
    case 'parts': return f.p.filter(k=>S((v||{})[k])).map(k=>k+': '+S(v[k])).join('; ');
    case 'table': return (v||[]).filter(r=>r.some(c=>S(c))).map(r=>f.c.map((c,i)=>S(r[i])?c+': '+S(r[i]):'').filter(Boolean).join('; ')).join('\n');
  }
  return typeof extText==='function' ? extText(f, d) : '';
}
const filled = (f,d) => (typeof isFilled==='function' ? isFilled(f,d) : !!fieldText(f,d));

// Turn a section's filled fields into blocks
function sectionBlocks(s, d){
  const out=[]; let facts=null;
  const fact = (label, value, tone) => { if(!facts){ facts={type:'facts', items:[]}; out.push(facts); } facts.items.push({label, value, tone}); };
  const endFacts = () => { facts=null; };
  s.fields.forEach(f=>{
    if(!filled(f,d)) return;
    const v=d[f.id];
    switch(f.t){
      case 'text': fact(f.label, S(v)); break;
      case 'radio': case 'radios': {
        if(f.scale && typeof scaleScore==='function'){   // a rating scale: the total as a number tile
          const sc=scaleScore(f,d); endFacts();
          out.push({type:'stats', label:f.label, items:[{value: sc.done ? sc.total+'/'+sc.max : sc.n+'/'+sc.of, label: sc.done ? f.scale+', '+sc.band : f.scale+' items scored', sub: sc.flag ? 'Item '+parseInt(f.flag,10)+' above 0' : (sc.done ? '' : 'Subtotal '+sc.total)}]});
          break;
        }
        const val=fieldText(f,d);
        if(val.length>90){ endFacts(); out.push({type:'text', label:f.label, text:val}); } else fact(f.label, val, f.id in RISK_FIELDS ? RISK_TONE[v] : null);
        break;
      }
      case 'parts': {
        const items=f.p.filter(k=>S((v||{})[k]));
        if(f.inline){ endFacts(); out.push({type:'stats', label:f.label, items:items.map(k=>({value:S(v[k]), label:k}))}); }
        else if(f.long){ endFacts(); out.push({type:'cards', items:items.map(k=>({label:k, text:S(v[k])}))}); }
        else items.forEach(k=>fact(k, S(v[k])));
        break;
      }
      case 'area': endFacts(); out.push({type:'text', label:f.label, text: f.quote ? quoteIt(S(v)) : S(v), feature: f.id==='primaryDx' || f.id==='admitImp'}); break;
      case 'checks': endFacts();
        if(f.score) out.push({type:'stats', label:f.label, items:[{value:asList(v).length+'/'+f.o.length, label:f.label+' positive', sub:asList(v).join(', ')}]});
        else out.push({type:'chips', label:f.label, items:asList(v)});
        break;
      case 'lines': endFacts(); {
        const list=asList(v);
        out.push(f.id==='objectives' || f.id==='refs' ? {type:'text', label:f.label, text:list.map((t,i)=>(i+1)+'. '+t).join('\n'), plain:true} : {type:'text', label:f.label, text:list.join('\n')});
        break;
      }
      case 'grid': endFacts(); {
        const g=v||{}, rows=f.rows.filter(r=>f.cols.some(c=>S(g[r+'|'+c]))), cols=f.cols.filter(c=>rows.some(r=>S(g[r+'|'+c])));
        out.push({type:'table', label:f.label, cols:['', ...cols], rows:rows.map(r=>[r, ...cols.map(c=>S(g[r+'|'+c]))])});
        break;
      }
      case 'labs': endFacts();
        out.push({type:'table', label:f.label, cols:['Test','Results'], rows:labsDone(d).map(x=>[x.panel.name, x.text || x.rows.map(labLine).join('; ')])});
        break;
      case 'family': endFacts();
        out.push({type:'table', label:f.label, cols:['Name','Relationship','Age','Description'], rows:famMembers(d).map(m=>[S(m.name), [S(m.rel), m.status==='Deceased'?'deceased':'', m.psych?(S(m.cond)||'psychiatric condition'):''].filter(Boolean).join(', '), S(m.age), S(m.desc)])});
        break;
      case 'table': endFacts(); {
        const rows=(v||[]).filter(r=>r.some(c=>S(c))).map(r=>f.c.map((_,i)=>S(r[i])));
        // drop columns nobody filled in
        const keep=f.c.map((_,i)=>rows.some(r=>r[i]));
        out.push({type:'table', label:f.label, cols:f.c.filter((_,i)=>keep[i]), rows:rows.map(r=>r.filter((_,i)=>keep[i]))});
        break;
      }
    }
  });
  // Short consecutive narratives sit side by side
  const merged=[];
  out.forEach(b=>{
    const prev=merged[merged.length-1];
    if(b.type==='text' && !b.feature && b.text.length<420 && prev && prev.type==='cards' && prev.items.length<3 && prev.short) prev.items.push({label:b.label, text:b.text});
    else if(b.type==='text' && !b.feature && b.text.length<420) merged.push({type:'cards', short:true, items:[{label:b.label, text:b.text}]});
    else merged.push(b);
  });
  return merged.map(b=> b.type==='cards' && b.short && b.items.length===1 ? {type:'text', label:b.items[0].label, text:b.items[0].text} : b);
}
const RISK_FIELDS = { suicideRisk:1, violenceRisk:1 };

/* Notes: everything entered for the section, in full */
function sectionNotes(s, d){
  return s.fields.filter(f=>filled(f,d)).map(f=>f.label+': '+fieldText(f,d)).join('\n\n');
}

/* ===== Laying out blocks on slides ===== */
const GAP = 0.2;
let GENO_MAXH = 4.5;   // height of the content area, set per template

function measure(b, w){
  switch(b.type){
    case 'facts': {
      const n=b.items.length, cols = b.wide && n>2 && n<=4 ? 2 : n<=4 ? n : n===5||n===6||n===9 ? 3 : 4;
      const cw=(w-GAP*(cols-1))/cols, rows=[];
      for(let i=0;i<n;i+=cols){ const r=b.items.slice(i,i+cols); rows.push(Math.max(...r.map(it=>0.2+lineCount(it.label,cw-0.28,LABEL*1.1)*LH(LABEL)+0.04+lineCount(it.value,cw-0.28,BODY)*LH(BODY)))+0.02); }
      return { h: rows.reduce((a,x)=>a+x,0)+GAP*(rows.length-1), cols, cw, rows };
    }
    case 'text': {
      const pt = b.feature ? Math.max(BODY, Math.min(z(18), 34)) : BODY;
      return { h: 0.22 + (b.label?LH(LABEL)+0.06:0) + parasHeight(textParas(b.text, pt, {plain:b.plain}), w-0.3) + 0.04, pt };
    }
    case 'cards': {
      const n=b.items.length, cw=(w-GAP*(n-1))/n;
      return { h: Math.max(...b.items.map(it=>0.22+lineCount(it.label,cw-0.3,LABEL*1.1)*LH(LABEL)+0.06+parasHeight(textParas(it.text,BODY), cw-0.3)+0.04)), cw };
    }
    case 'chips': {
      const ph=LH(z(12))+0.16, gapc=0.1; let x=0, lines=1;
      b.items.forEach(t=>{ const cw=Math.min(w, chipW(t)); if(x>0 && x+cw>w){ lines++; x=0; } x+=cw+gapc; });
      return { h: LH(LABEL)+0.08 + lines*ph + (lines-1)*0.1, ph };
    }
    case 'stats': {
      const n=b.items.length, tw=Math.min(zs(2.7),(w-GAP*(n-1))/n), hasSub=b.items.some(i=>i.sub);
      const subH = hasSub ? Math.max(...b.items.map(i=>i.sub?lineCount(i.sub,tw-0.24,zs(11))*LH(zs(11)):0)) : 0;
      return { h: zs(1.12) + subH, tw };
    }
    case 'table': {
      const cols=colWidths(b, w), head=rowH(b.cols, cols, z(12.5), true), rows=b.rows.map(r=>rowH(r, cols, b.pt||z(13)));
      return { h: (b.label?LH(LABEL)+0.08:0) + head + rows.reduce((a,x)=>a+x,0), cols, head, rowsH:rows };
    }
    case 'timeline': {
      const statLines = b.stats ? lineCount(b.stats, w-0.4, 14) : 0;
      return { h: 2.75 + statLines*LH(14) + 0.2 };
    }
    case 'genogram': {
      const fit = G => Math.min((w-0.4)/G.w, (GENO_MAXH-0.3)/G.h, 0.62);
      const G = b.G2 && fit(b.G2) > fit(b.G)*1.08 ? b.G2 : b.G, sc = fit(G);   // key beside the genogram when that makes it larger
      return { h: G.h*sc + 0.25 + 0.1, sc, G };
    }
    case 'mse': {
      const cols=[2.55, w-2.55], rows=b.rows.map(r=>Math.max(rowH([r.label],[cols[0]],z(13),true), cellH(r.paras, cols[1])));
      return { h: rows.reduce((a,x)=>a+x,0), cols, rowsH:rows };
    }
  }
  return { h:0 };
}
const chipW = t => Math.max(0.7, String(t).length*z(12)/72*0.55 + 0.36);
const rowH = (cells, cols, pt, bold) => Math.max(...cells.map((c,i)=>lineCount(c||' ', cols[i]-0.2, pt)*LH(pt)*(bold?1.04:1)))+0.14;
const cellH = (paras, w) => parasHeight(paras, w-0.2)+0.14;
function colWidths(b, w){
  const n=b.cols.length; if(!n) return [];
  // wider columns for longer text, within limits
  const len=b.cols.map((c,i)=>Math.max(c.length, ...b.rows.map(r=>Math.min(160,(r[i]||'').length)))+12);
  const tot=len.reduce((a,x)=>a+x,0);
  // no column narrower than its longest word, so words are not broken across lines
  const wordW = (t, pt, bold) => Math.max(0, ...String(t||'').split(/[\s/]+/).map(x=>x.length))*pt/72*CHAR_EM*(bold?1.18:1.08)+0.26;
  const need=b.cols.map((c,i)=>Math.min(w/n, Math.max(1.4, wordW(c, z(12.5), true), ...b.rows.map(r=>wordW(r[i], b.pt||z(13))))));
  let ws=len.map((l,i)=>Math.max(need[i], w*l/tot)); const s=ws.reduce((a,x)=>a+x,0);
  if(s>w){ const slack=ws.reduce((a,x,i)=>a+x-need[i],0), cut=s-w; ws = slack>=cut ? ws.map((x,i)=>x-(x-need[i])*cut/slack) : ws.map(x=>x*w/s); }
  else ws=ws.map(x=>x*w/s);
  return ws;
}
function textParas(text, pt, opt={}){
  const lines=String(text).split(/\n+/).map(s=>s.trim()).filter(Boolean);
  const bullet = !opt.plain && lines.length>1 && lines.every(l=>l.length<260);
  return lines.map(l=>({ runs:[{t:l.replace(/^[-•*]\s*/,''), sz:pt, color:opt.color||PAL.text, i:opt.i}], bullet, after: bullet?3:6 }));
}

// Split a text block so the first part fits in maxH; returns [head, rest] or null
function splitText(b, w, maxH){
  const sents=[]; String(b.text).split(/\n+/).forEach((par,pi)=>{ (par.match(/[^.!?]+[.!?]+["”’)]*\s*|[^.!?]+$/g)||[par]).forEach((s,si)=>sents.push({s:s.trim(), br: si===0 && pi>0})); });
  if(sents.length<2) return null;
  let best=0;
  for(let k=1;k<sents.length;k++){
    const t=join(sents.slice(0,k));
    if(measure({...b, text:t}, w).h<=maxH) best=k; else break;
  }
  if(!best) return null;
  return [{...b, text:join(sents.slice(0,best))}, {...b, text:join(sents.slice(best)), label: b.label ? b.label+' (cont.)' : b.label}];
  function join(list){ return list.map((x,i)=>(i&&x.br?'\n':i?' ':'')+x.s).join(''); }
}
function splitRows(b, w, maxH, key){
  const m=measure(b,w); let used=(key==='mse'?0:(b.label?LH(LABEL)+0.08:0)+m.head), k=0;
  while(k<b.rows.length && used+m.rowsH[k]<=maxH){ used+=m.rowsH[k]; k++; }
  if(k===0 || k===b.rows.length) return null;
  return [{...b, rows:b.rows.slice(0,k)}, {...b, rows:b.rows.slice(k), label: b.label ? b.label+' (cont.)' : b.label}];
}

/* Draw one block at (x,y) with width w */
function draw(ctx, b, x, y, w, toneIdx, sectionTone){
  const m=measure(b,w), tone = i => sectionTone || TONES[(toneIdx+i)%TONES.length];
  const labelP = (t, c) => ({ runs:[{t, sz:LABEL, b:true, color:PAL.label(c)}], after:3 });
  switch(b.type){
    case 'facts': {
      let yy=y;
      m.rows.forEach((rh,ri)=>{
        b.items.slice(ri*m.cols, ri*m.cols+m.cols).forEach((it,ci)=>{
          const t = it.tone || tone(ri*m.cols+ci);
          ctx.shape({ x:x+ci*(m.cw+GAP), y:yy, w:m.cw, h:rh, geom:'roundRect', adj:8000, fill:PAL.card(t), name:it.label,
            paras:[labelP(it.label, t), { runs:[{t:it.value, sz:BODY, color:PAL.text}] }] });
        });
        yy+=rh+GAP;
      });
      break;
    }
    case 'text': {
      const t=b.tone||tone(0), paras=[...(b.label?[labelP(b.label,t)]:[]), ...textParas(b.text, m.pt, {plain:b.plain})];
      ctx.shape({ x, y, w, h:m.h, geom:'roundRect', adj:b.feature?10000:5000, fill:PAL.card(t), name:b.label||'Text', paras, inset:[0.15,0.11,0.15,0.08] });
      break;
    }
    case 'cards': {
      b.items.forEach((it,i)=>{ const t=it.tone||tone(i);
        ctx.shape({ x:x+i*(m.cw+GAP), y, w:m.cw, h:m.h, geom:'roundRect', adj:6000, fill:PAL.card(t), name:it.label, inset:[0.15,0.11,0.15,0.08],
          paras:[labelP(it.label,t), ...textParas(it.text, BODY)] }); });
      break;
    }
    case 'chips': {
      const t=b.tone||tone(0);
      ctx.shape({ x, y, w, h:LH(LABEL)+0.04, paras:[{runs:[{t:b.label, sz:LABEL, b:true, color:PAL.free}]}], inset:[0,0,0,0], name:b.label });
      let cx=0, cy=y+LH(LABEL)+0.08;
      b.items.forEach(s=>{ const cw=Math.min(w, chipW(s)); if(cx>0 && cx+cw>w){ cx=0; cy+=m.ph+0.1; }
        ctx.shape({ x:x+cx, y:cy, w:cw, h:m.ph, geom:'roundRect', adj:50000, fill:PAL.card(t), line:PAL.chipLine(t), lineW:0.01, anchor:'ctr', inset:[0.1,0.02,0.1,0.02],
          paras:[{runs:[{t:s, sz:z(12), color:PAL.text}], align:'ctr'}], name:s });
        cx+=cw+0.1; });
      break;
    }
    case 'stats': {
      b.items.forEach((it,i)=>{ const t=it.tone||tone(i);
        const paras=[{runs:[{t:it.value, sz:Math.min(zs(it.value.length>9?20:28), Math.floor((m.tw-0.3)*72/(Math.max(3,it.value.length)*0.62))), b:true, color:PAL.stat(t), font:'head'}], align:'ctr', after:2},
                     {runs:[{t:it.label, sz:zs(12), color:PAL.text}], align:'ctr'}];
        if(it.sub) paras.push({runs:[{t:it.sub, sz:zs(11), color:PAL.text, i:true}], align:'ctr', before:3});
        ctx.shape({ x:x+i*(m.tw+GAP), y, w:m.tw, h:m.h, geom:'roundRect', adj:9000, fill:PAL.card(t), anchor:'ctr', paras, name:it.label, inset:[0.12,0.08,0.12,0.08] }); });
      break;
    }
    case 'table': {
      let yy=y; const t=b.tone||tone(0);
      if(b.label){ ctx.shape({ x, y, w, h:LH(LABEL)+0.04, paras:[{runs:[{t:b.label, sz:LABEL, b:true, color:PAL.free}]}], inset:[0,0,0,0], name:b.label }); yy+=LH(LABEL)+0.08; }
      const rows=[{ h:m.head, cells:b.cols.map(c=>[{runs:[{t:c, sz:z(12.5), b:true, color:PAL.headText}]}]), fill:b.cols.map(()=>PAL.head(t)) }];
      b.rows.forEach((r,ri)=>rows.push({ h:m.rowsH[ri], cells:r.map(c=>[{runs:[{t:c||'', sz:b.pt||z(13), color:PAL.text}]}]), fill:r.map(()=> PAL.row(ri,t)) }));
      ctx.table({ x, y:yy, cols:m.cols, rows, name:b.label||'Table' });
      break;
    }
    case 'timeline': {
      // Admissions on a time axis: dot color = medication status, ring = violence (dashed: threats or destructive; solid: assault)
      const ink=PAL.text, adm=b.adm, pad=0.55, ax=y+1.25, x0=x+pad, x1=x+w-pad;
      const tm = d => { const r=/^(\d{4})(?:-(\d{1,2}))?/.exec(String(d||'').trim()); return r ? Number(r[1])*12 + (r[2] ? Number(r[2])-1 : 6) : null; };
      const pts = adm.map(a=>({ a, t:tm(a.date) })).filter(p=>p.t!=null).sort((p,q)=>p.t-q.t);
      ctx.shape({ x, y, w, h:m.h, geom:'roundRect', adj:3500, fill:PAL.card(tone(0)), name:'Hospitalization timeline' });
      if(pts.length){
        const t0=pts[0].t, span=Math.max(pts[pts.length-1].t-t0, 12), X = t => x0 + (t-t0)/span*(x1-x0);
        ctx.shape({ x:x0-0.2, y:ax, w:(x1-x0)+0.4, h:0, geom:'line', line:ink, lineW:0.03, name:'Axis' });
        for(let yr=Math.ceil(t0/12); yr*12<=t0+span; yr++){
          const tx=X(yr*12); ctx.shape({ x:tx, y:ax+0.08, w:0, h:0.14, geom:'line', line:ink, lineW:0.014, name:'Tick' });
          ctx.shape({ x:tx-0.4, y:ax+0.24, w:0.8, h:0.28, inset:[0,0,0,0], paras:[{runs:[{t:String(yr), sz:11, color:ink}], align:'ctr'}], name:'Year' });
        }
        const COL={ off:'C8364B', partial:'D99A1E', adherent:'2E7D4F', unknown:'8A96A3' }, D=0.32, R=0.5;
        pts.forEach((p,i)=>{
          const cx=X(p.t), a=p.a, v=a.viol && a.viol!=='none';
          if(v) ctx.shape({ x:cx-R/2, y:ax-R/2, w:R, h:R, geom:'ellipse', line:ink, lineW:a.viol==='assault'?0.035:0.025, dash:a.viol!=='assault', name:'Violence' });
          ctx.shape({ x:cx-D/2, y:ax-D/2, w:D, h:D, geom:'ellipse', fill:COL[a.meds]||COL.unknown, name:'Admission '+(a.n||i+1) });
          ctx.shape({ x:cx-0.35, y:ax-(i%2?0.62:0.86), w:0.7, h:0.26, inset:[0,0,0,0], paras:[{runs:[{t:String(a.n||i+1), sz:12, b:true, color:ink}], align:'ctr'}], name:'Number' });
        });
        const leg=[['C8364B','Stopped medication'],['D99A1E','Partial'],['2E7D4F','Adherent']];
        let lx=x+0.35; const ly=ax+0.72;
        leg.forEach(([c,t])=>{ ctx.shape({ x:lx, y:ly+0.06, w:0.16, h:0.16, geom:'ellipse', fill:c, name:'Key' }); ctx.shape({ x:lx+0.22, y:ly, w:1.9, h:0.28, inset:[0,0,0,0], paras:[{runs:[{t, sz:11, color:ink}]}], name:'Key label' }); lx+=0.42+t.length*0.095; });
        ctx.shape({ x:lx, y:ly+0.03, w:0.22, h:0.22, geom:'ellipse', line:ink, lineW:0.02, dash:true, name:'Key' });
        ctx.shape({ x:lx+0.28, y:ly, w:4.2, h:0.28, inset:[0,0,0,0], paras:[{runs:[{t:'Violence (dashed: threats or destructive; solid: assault)', sz:11, color:ink}]}], name:'Key label' });
      }
      if(b.stats) ctx.shape({ x:x+0.2, y:ax+1.15, w:w-0.4, h:m.h-(ax+1.15-y)-0.1, inset:[0,0,0,0], paras:[{runs:[{t:b.stats, sz:14, b:true, color:ink}]}], name:'Summary' });
      break;
    }
    case 'genogram': {
      const G=m.G||b.G, sc=m.sc, gw=G.w*sc, ox=x+(w-gw)/2, oy=y+0.12, X=v=>ox+v*sc, Y=v=>oy+v*sc;
      const pt = fs => Math.max(5, Math.round(fs*sc*72*0.9*2)/2);
      ctx.shape({ x:ox-0.18, y:y, w:gw+0.36, h:G.h*sc+0.25, geom:'roundRect', adj:3500, fill:'FFFFFF', name:'Genogram' });
      G.prims.forEach(p=>{
        if(p.t==='line'){ let x1=X(p.x1), y1=Y(p.y1), x2=X(p.x2), y2=Y(p.y2); if(x2<x1){ [x1,x2]=[x2,x1]; [y1,y2]=[y2,y1]; }
          ctx.shape({ x:x1, y:Math.min(y1,y2), w:Math.max(0,x2-x1), h:Math.abs(y2-y1), geom:'line', line:p.c, lineW:Math.max(0.008, p.w*sc*0.8), flipV:y2<y1, dash:p.dash, name:'Line' }); }
        else if(p.t==='poly') ctx.shape({ pts:p.pts.map(q=>[X(q[0]), Y(q[1])]), close:p.close, fill:p.fill, line:p.c, lineW:Math.max(0.008, p.w*sc*0.8), dash:p.dash, name:'Relationship' });
        else if(p.t==='shape') ctx.shape({ x:X(p.x), y:Y(p.y), w:p.w*sc, h:p.h*sc, geom:p.g==='rect' && p.r ? 'roundRect' : p.g, adj:p.r ? 6000 : undefined, fill:p.fill||undefined, line:p.c, lineW:Math.max(0.008, p.sw*sc*0.8), dash:p.dash, anchor:'ctr', inset:[0,0,0,0], name:p.name||'Member',
          paras: p.text ? [{ runs:[{ t:p.text.t, sz:pt(p.text.fs), b:true, color:p.text.c }], align:'ctr' }] : undefined });
        else if(p.t==='text'){ const bw=p.w*sc*1.25+0.25, bh=p.h*sc*1.15+0.05, bx = p.a==='m' ? X(p.x)-bw/2 : p.a==='e' ? X(p.x)-bw : X(p.x);
          ctx.shape({ x:bx, y:Y(p.y)-0.01, w:bw, h:bh, inset:[0,0,0,0], name:'Label',
            paras:p.lines.map(l=>({ runs:[{ t:l.t, sz:pt(l.fs), b:l.b, color:l.c }], align:p.a==='m' ? 'ctr' : p.a==='e' ? 'r' : 'l' })) }); }
      });
      break;
    }
    case 'mse': {
      const rows=b.rows.map((r,ri)=>({ h:m.rowsH[ri], cells:[[{runs:[{t:r.label, sz:z(13), b:true, color:PAL.label(r.risk?RISK:MSE_TONE)}]}], r.paras], fill:[PAL.card(r.risk?RISK:MSE_TONE), PAL.row(0)] }));
      ctx.table({ x, y, cols:m.cols, rows, name:'Mental status examination' });
      break;
    }
  }
  return m.h;
}

/* ===== Building the deck ===== */
function deidentify(d, mode){
  // Older records kept "Name / MRN" in one field; newer ones have a separate MRN
  const raw = S(d.patient), legacy = !S(d.mrn) && /[\/|]|\bMRN\b/i.test(raw);
  const name = (legacy ? raw.split(/\s*[\/|]\s*/)[0].replace(/\s*,?\s*MRN\b.*$/i,'') : raw).trim();
  const mrn = S(d.mrn) || (legacy ? ((raw.match(/MRN[:#\s]*([\w-]+)/i)||[])[1] || (raw.split(/\s*[\/|]\s*/)[1]||'').trim()) : '');
  const ordered = /,/.test(name) ? name.split(/\s*,\s*/).reverse().join(' ') : name;
  const words = ordered.split(/\s+/).filter(w=>/^[A-Za-zÀ-ÿñÑ'.-]+$/.test(w) && !/^(jr|sr|ii|iii|iv|mr|mrs|ms|miss)\.?$/i.test(w));
  const initials = words.map(w=>w[0].toUpperCase()+'.').join('');
  if(mode==='full') return { d: { ...d, patient:name, mrn }, label: name || 'Patient', mrn };
  const label = mode==='alias' ? 'Patient A' : (initials || 'Patient');
  const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  const subs = [];
  if(ordered) subs.push(new RegExp(reEsc(ordered).replace(/\s+/g,'\\s+'),'gi'));
  if(name && name!==ordered) subs.push(new RegExp(reEsc(name).replace(/\s+/g,'\\s+'),'gi'));
  words.filter(w=>w.replace(/\./g,'').length>=3).forEach(w=>subs.push(new RegExp('\\b'+reEsc(w)+'\\b','g')));
  if(mrn && mrn.length>=3) subs.push(new RegExp(reEsc(mrn).replace(/[\s-]+/g,'[\\s-]*'),'g'));
  const scrub = s => { let t=s; subs.forEach(re=>{ t=t.replace(re, label); }); return t.replace(new RegExp('('+reEsc(label)+')(\\s+'+reEsc(label)+')+','g'),'$1'); };
  const walk = v => typeof v==='string' ? scrub(v) : Array.isArray(v) ? v.map(walk) : v && typeof v==='object' ? Object.fromEntries(Object.entries(v).map(([k,x])=>[k,walk(x)])) : v;
  const out = walk(d); out.patient = label; out.mrn = '';
  ['acAddress','acContact','acBrought','acSenior','acSeniorTold__d','acLeft'].forEach(k=>{ delete out[k]; });   // ACIU admission: these identify the patient, relatives or staff
  return { d: out, label, mrn:'' };
}

function mseRows(d, secs){
  return secs.filter(s=>s.group && s.id!=='mse' && s.fields.some(f=>filled(f,d))).map(s=>({
    label: s.title, risk: !!s.risk,
    paras: s.fields.filter(f=>filled(f,d)).map(f=>{
      const t=fieldText(f,d);
      if(f.t==='checks' || f.t==='area') return { runs:[{t, sz:z(13), u:13, color:PAL.text}], after:2 };
      return { runs:[{t:f.label+': ', sz:z(13), u:13, b:true, color:PAL.text},{t, sz:z(13), u:13, color:PAL.text}], after:2 };
    })
  }));
}

const longDate = dt => dt.toLocaleDateString('en-US',{ month:'long', day:'numeric', year:'numeric' });

/* Plan the deck: a list of slides { kind, title, blocks, notes, ... } */
function plan(data, opts){
  const secs = (opts.sections || (typeof SECTIONS!=='undefined' ? SECTIONS : [])).filter(s=>!s.aciu);   // ACIU admission details and orders never go on slides
  const { d, label, mrn } = deidentify(data, opts.patientAs||'initials');
  const incl = id => !opts.include || opts.include.includes(id);
  const byId = Object.fromEntries(secs.map(s=>[s.id,s]));
  const has = s => s && s.fields.some(f=>filled(f,d));
  const mseSecs = secs.filter(s=>s.group);
  // Parts in order; sections not listed in CASE_FORMAT join the part of the section before them
  const placed = new Set(); CASE_FORMAT.forEach(p=>p.sections.forEach(id=>placed.add(id)));
  const parts = CASE_FORMAT.map(p=>({ part:p.part, sections:p.sections.slice() }));
  secs.forEach((s,i)=>{ if(NOT_SLIDES.includes(s.id) || s.group || placed.has(s.id)) return;
    let prev=null; for(let j=i-1;j>=0;j--){ const id=secs[j].group?'mse':secs[j].id; if(placed.has(id)){ prev=id; break; } }
    const pt = parts.find(p=>p.sections.includes(prev)) || parts[parts.length-1];
    pt.sections.splice(prev ? pt.sections.indexOf(prev)+1 : pt.sections.length, 0, s.id); placed.add(s.id); });

  const slides=[], present=[];
  const presenter = S(opts.presenter) || S(d.preparedBy) || S(d.interviewer);
  parts.forEach(p=>{
    const items = p.sections.filter(id => id==='mse' ? incl('mse') && mseSecs.some(has) : incl(id) && has(byId[id]));
    if(items.length) present.push({ part:p.part, items });
  });

  slides.push({ kind:'title', title: S(opts.title)||'Case presentation', presenter, date: longDate(opts.date||new Date()),
    info: [label, mrn && 'MRN '+mrn, S(d.agesex), S(d.location)].filter(Boolean).join('  ·  '), attending: S(d.supervisedBy) ? 'Supervised by: '+S(d.supervisedBy) : S(d.attending) ? 'Attending: '+S(d.attending) : '' });
  const objectives = asList(d.objectives);
  if(objectives.length && (!opts.include || opts.include.includes('pres')))
    slides.push({ kind:'content', title:'Objectives', blocks:[{type:'text', label:'', text:objectives.map((t,i)=>(i+1)+'. '+t).join('\n'), plain:true, feature:true}], notes:'' });
  if(opts.dividers && present.length>1) slides.push({ kind:'agenda', title:'Outline', items: present.map(p=>p.part) });

  present.forEach((p,pi)=>{
    if(opts.dividers && present.length>1) slides.push({ kind:'section', title:p.part, kicker:'Part '+(pi+1), part:pi });
    const at = slides.length;
    p.items.forEach(id=>{
      if(id==='mse'){
        const rows=mseRows(d, mseSecs);
        const para = S(d.mseNarr) || (typeof draftMSE==='function' ? draftMSE(d) : '');
        if(rows.length) slides.push({ kind:'content', title:'Mental status examination', blocks:[{type:'mse', rows}], notes: para ? 'MSE (one paragraph): '+para : '' });
        else if(para) slides.push({ kind:'content', title:'Mental status examination', blocks:[{type:'text', label:'', text:para}], notes:'' });
        return;
      }
      const s=byId[id];
      if(id==='famprof'){
        const G = typeof genogramLayout==='function' ? genogramLayout(d) : null;
        if(G) slides.push({ kind:'content', title:'Family genogram', blocks:[{type:'genogram', G, G2:genogramLayout(d, { key:'right' })}], notes: sectionNotes(s,d) });
        const fam = s.fields.find(f=>f.t==='family');
        if(fam && filled(fam,d)) slides.push({ kind:'content', title:'Family profile', blocks:sectionBlocks({ ...s, fields:[fam] }, d).map(b=>({ ...b, label:'' })), notes:'' });
        return;
      }
      if(id==='disc'){
        if(S(d.discussion)) slides.push({ kind:'content', title:'Discussion', blocks:[{type:'text', label:'', text:S(d.discussion)}], notes:S(d.discNotes) });
        const refs = asList(Array.isArray(d.refs) ? d.refs : (typeof REFERENCES_DEFAULT!=='undefined' ? REFERENCES_DEFAULT : []));
        if(refs.length) slides.push({ kind:'content', title:'References', blocks:[{type:'text', label:'', text:refs.map((t,i)=>(i+1)+'. '+t).join('\n'), plain:true}], notes:'' });
        return;
      }
      if(id==='cc' && S(d.cc) && S(d.cc).length<=260 && opts.quoteLayout){ slides.push({ kind:'quote', title:quoteIt(S(d.cc)), sub:'Chief complaint, in the patient’s own words', notes:'' }); return; }
      slides.push({ kind:'content', title:s.title, blocks:sectionBlocks(s,d), notes:sectionNotes(s,d), risk:!!s.risk });
      if(id==='pph' && d.admChart && Array.isArray(d.admChart.adm) && d.admChart.adm.some(a=>a && a.date)){
        const A=d.admChart.adm;
        slides.push({ kind:'content', title:'Hospitalization timeline', blocks:[{type:'timeline', adm:A, stats:S(d.admChart.stats)}],
          notes:[S(d.admChart.stats)].concat(A.map((a,i)=>'Admission '+(a.n||i+1)+(a.date?' ('+a.date+')':'')+(a.trigger?': '+a.trigger:'')+(a.medsLabel?'. Medicines: '+a.medsLabel:'')+(a.violLabel?'. '+a.violLabel:'')+(a.subs?'. Substances: '+a.subs:''))).filter(Boolean).join('\n') });
      }
    });
    slides.slice(at).forEach(x=>{ x.part=pi; });
  });
  slides.push({ kind:'end', title:'Thank you', sub: presenter });
  return { slides, label };
}

/* Lay content slides out, adding "(cont.)" slides when a section runs long.
   Each section is first laid out at the deck's smallest text size; then the text is enlarged as far as it can go
   (up to FS_MAX) without needing more slides, so short sections are not left with small text on an empty slide. */
const atScale = b => b.type!=='mse' ? b : { ...b, rows: b.rows.map(r=>({ ...r, paras: r.paras.map(p=>({ ...p, runs: p.runs.map(x=> x.u ? { ...x, sz:z(x.u) } : x) })) })) };
function layoutSection(tpl, sl, f, wide){
  setFS(f);
  const A=tpl.area, out=[]; let over=false, tight=false;
  // a word wider than its box (short facts in narrow boxes) means the text is too big for this layout
  const wordIn = (t, pt, bold) => Math.max(0, ...String(t||'').split(/\s+/).map(x=>x.length))*pt/72*CHAR_EM*(bold?1.18:1.08);
  let queue=sl.blocks.map(atScale).map(b=> wide && b.type==='facts' ? { ...b, wide:true } : b), page={...sl, fs:f, blocks:[], placed:[]}, y=A.y, n=0;
  const flush = () => { out.push(page); n++; page={...sl, fs:f, title: sl.title+' (cont.)', blocks:[], placed:[]}; y=A.y; };
  while(queue.length){
    const b=queue.shift(), room=A.y+A.h-y, m=measure(b,A.w), h=m.h;
    if(b.type==='facts' && b.items.some(it=>wordIn(it.value,BODY)>m.cw-0.3 || wordIn(it.label,LABEL,true)>m.cw-0.3)) tight=true;
    if(b.type==='cards' && b.items.some(it=>wordIn(it.text,BODY)>m.cw-0.34 || wordIn(it.label,LABEL,true)>m.cw-0.34)) tight=true;
    if(h<=room){ page.placed.push({b, y}); y+=h+GAP; continue; }
    const sp = b.type==='text' ? splitText(b, A.w, room) : (b.type==='table'||b.type==='mse') ? splitRows(b, A.w, room, b.type) : null;
    if(sp && room>0.9){ page.placed.push({b:sp[0], y}); queue.unshift(sp[1]); flush(); continue; }
    if(page.placed.length){ queue.unshift(b); flush(); continue; }
    // Too big for an empty slide and cannot be split: place it anyway (smaller text for tables)
    over=true;
    if(b.type==='table' && !b.pt){ queue.unshift({...b, pt:z(11)}); continue; }
    page.placed.push({b, y}); y+=h+GAP;
  }
  if(page.placed.length || !n) out.push(page);
  return { pages: out, over, tight };
}
function paginate(tpl, slides){
  const out=[];
  slides.forEach(sl=>{
    if(sl.kind!=='content'){ out.push(sl); return; }
    let best=layoutSection(tpl, sl, FS0);
    // largest size that fits; three or four short facts may sit two to a row if that allows clearly bigger text
    const grow = wide => { for(let f=FS_MAX; f>FS0+0.01; f=Math.round((f-0.05)*100)/100){
      const r=layoutSection(tpl, sl, f, wide);
      if(!r.over && !r.tight && r.pages.length<=best.pages.length) return { r, f };
    } return null; };
    if(!best.over){
      const base=best, a=grow(false), w=sl.blocks.some(b=>b.type==='facts' && b.items.length>2 && b.items.length<=4) ? grow(true) : null;
      if(w && w.f >= (a ? a.f : FS0)+0.25) best=w.r; else if(a) best=a.r;
    }
    // A page with room left (often a "(cont.)" page) grows on its own
    best.pages.forEach(pg=>{
      if(best.over){ out.push(pg); return; }
      for(let f=FS_MAX; f>pg.fs+0.01; f=Math.round((f-0.05)*100)/100){
        const r=layoutSection(tpl, { ...pg, blocks:pg.placed.map(x=>x.b) }, f);
        if(!r.over && !r.tight && r.pages.length===1){ pg=r.pages[0]; break; }
      }
      out.push(pg);
    });
  });
  setFS(FS0);
  return out;
}

/* Letter widths of title fonts, in thousandths of the font size. Fonts not listed use a wide average. */
const FONT_W = {
  'Arial Black': (()=>{ const w={' ':333,'!':333,'"':500,'#':667,'$':667,'%':1000,'&':889,"'":278,'(':389,')':389,'*':556,'+':667,',':333,'-':333,'.':333,'/':278,':':333,';':333,'?':611,'@':778,'’':278,'‘':278,'“':500,'”':500,'–':500,'—':1000,'·':333,'•':500};
    '0123456789'.split('').forEach(c=>w[c]=667);
    Object.assign(w,{a:667,b:667,c:667,d:667,e:667,f:389,g:667,h:667,i:333,j:333,k:667,l:333,m:1000,n:667,o:667,p:667,q:667,r:444,s:611,t:444,u:667,v:611,w:944,x:667,y:611,z:556,
      A:778,B:778,C:778,D:778,E:722,F:667,G:833,H:833,I:389,J:667,K:833,L:667,M:944,N:833,O:833,P:722,Q:833,R:778,S:722,T:722,U:833,V:778,W:1000,X:778,Y:778,Z:722});
    return w; })()
};
// Width of text in inches at a point size, with 6% to spare
function textW(text, pt, font){
  // font: a name in FONT_W, or the template's average letter width in thousandths (capitals and spacing included)
  const t = typeof font==='number' ? null : FONT_W[font], avg = typeof font==='number' ? font : 640; let u=0;
  for(const ch of String(text)) u += t ? (t[ch] || 700) : avg;
  return u/1000*pt/72*1.06;
}
// Lines a text needs at a width; Infinity when one word is wider than the line
function wrapCount(text, widthIn, pt, font){
  let lines=0;
  for(const par of String(text).split('\n')){
    let line='', n=1;
    for(const w of par.split(/\s+/).filter(Boolean)){
      if(textW(w, pt, font) > widthIn) return Infinity;
      const tryL = line ? line+' '+w : w;
      if(textW(tryL, pt, font) <= widthIn) line=tryL; else { n++; line=w; }
    }
    lines+=n;
  }
  return lines;
}
/* Largest size (in points) at which text fits a placeholder box, from maxPt down to minPt; 0 if it never fits */
function fitSize(text, box, maxPt, minPt, maxLines, font){
  if(!box) return 0;
  const w = box.w-0.3, h = box.h-0.1;          // the placeholder's inner margins, plus a little to spare
  for(let pt=maxPt; pt>=minPt; pt-=1){
    const n = wrapCount(text, w, pt, font);
    if(n<=(maxLines||99) && n*pt*1.0/72 <= h) return pt;
  }
  return 0;
}

function renderSlide(tpl, sl, idx, total){
  const L = tpl.L;
  const partL = sl.part!=null && L.parts.length ? L.parts[sl.part % L.parts.length] : null;
  const secL = sl.part!=null && L.sections.length ? L.sections[sl.part % L.sections.length] : null;
  const layout = sl.kind==='title' ? L.title : sl.kind==='section' ? (secL||L.section) : sl.kind==='quote' ? (L.quote||L.content) : sl.kind==='end' ? L.end : (partL||L.content);
  const ctx = new SlideCtx(tpl, layout);
  const titleType = layout.ph.find(p=>p.type==='ctrTitle') ? 'ctrTitle' : 'title';
  const titleBox = (()=>{ const p=layout.ph.find(x=>x.type===titleType); return p ? tpl.boxOf(layout,p) : null; })();
  const bodyPh = p => (p.type==='body'||p.type==='obj'||p.type==='subTitle') && !(tpl.badge && String(p.idx)===String(tpl.badge.idx)) && (!p.box || p.box.w>1.2);
  const H = (t, extra) => [{ runs:[{t, ...(extra||{})}] }];
  // Titles keep the template's font; the size is set so the text fits its box. Each step: [largest, smallest, most lines]
  const fit = (t, box, steps) => { for(const [mx,mn,ln] of steps){ const pt=fitSize(t, box, mx, mn, ln, tpl.titleFont); if(pt) return pt; } return steps[steps.length-1][1]; };
  const T = (t, steps) => H(t, { sz: fit(t, titleBox, steps) });
  const phBox = test => { const p=layout.ph.find(test); return p ? tpl.boxOf(layout,p) : null; };
  const B = (test, t, steps) => ctx.ph(test, H(t, { sz: fit(t, phBox(test), steps) }));
  switch(sl.kind){
    case 'title': {
      ctx.ph(titleType, T(sl.title, [[59,30,2],[30,24,3]]));
      B(p=>p.type==='subTitle'||bodyPh(p), [sl.presenter, sl.date].filter(Boolean).join('  ·  '), [[24,16,1],[20,12,2]]);
      const tb = tpl.titleInfo || (titleBox ? { x:titleBox.x, y:Math.min(tpl.H-0.9, titleBox.y+titleBox.h+0.05), w:titleBox.w, h:0.9 } : null);
      const al = tb && tb.align;
      if(tb) ctx.shape({ ...tb, inset:[0,0,0,0], name:'Patient',
        paras:[ ...(sl.info?[{ runs:[{t:sl.info, sz:18, b:true, color:PAL.free}], align:al }]:[]),
                ...(sl.attending?[{ runs:[{t:sl.attending, sz:13, color:PAL.free}], before:2, align:al }]:[]) ] });
      const cb = tpl.confidential || { x:0.8, y:tpl.H-0.55, w:8, h:0.3 };
      ctx.shape({ ...cb, inset:[0,0,0,0], name:'Confidential', paras:[{ runs:[{t:'Confidential patient information. For case conference use only.', sz:11, i:true, color:PAL.free}], align:cb.align }] });
      break;
    }
    case 'agenda': {
      ctx.ph(titleType, T(sl.title, [[32,20,1]]));
      badge(ctx, tpl, layout, 'O');
      const A=tpl.area, bh=0.56, gap=0.2, cols=tpl.partColors;
      const top = A.y + Math.max(0,(A.h - sl.items.length*(bh+gap))/2.4);
      sl.items.forEach((t,i)=>{ const c=cols[i%cols.length], y=top+i*(bh+gap), w=Math.min(8.4, A.w-1);
        ctx.shape({ x:A.x+0.2, y, w, h:bh, geom:'roundRect', adj:12000, fill:c, anchor:'ctr', inset:[0.25,0.04,0.8,0.04], name:t, paras:[{runs:[{t, sz:20, color:PAL.barText}]}] });
        ctx.shape({ x:A.x+0.2+w-0.66, y:y+0.05, w:0.46, h:0.46, geom:'ellipse', fill:'bg1', line:c, lineW:0.02, anchor:'ctr', inset:[0,0,0,0], name:'Part '+(i+1),
          paras:[{runs:[{t:String(i+1), sz:16, b:true, color:c==='tx2'?'tx1':c+':dark'}], align:'ctr'}] }); });
      break;
    }
    case 'section':
      ctx.ph(titleType, T(sl.title, [[60,32,2],[34,24,3]]));
      B(bodyPh, sl.kicker, [[24,14,1]]);
      break;
    case 'quote': {
      ctx.ph(titleType, [{ runs:[{t:sl.title, sz:fit(sl.title, titleBox, [[44,18,6]]), i:true}] }]);
      B(bodyPh, sl.sub, [[18,12,1]]);
      break;
    }
    case 'end':
      ctx.ph(titleType, T(sl.title, [[60,28,1]]));
      if(sl.sub) B(bodyPh, sl.sub, [[18,11,2]]);
      break;
    default: {
      ctx.ph(titleType, T(sl.title, [[32,20,1],[22,14,2]]));
      badge(ctx, tpl, layout, firstLetter(sl.title));
      const A=tpl.area; setFS(sl.fs||FS0);
      sl.placed.forEach(({b,y},i)=>draw(ctx, b, A.x, y, A.w, i, (sl.risk && (b.type==='text'||b.type==='chips')) ? RISK : null));
    }
  }
  if(tpl.footer && (sl.kind==='content' || sl.kind==='agenda')) ctx.ph('ftr', H(tpl.footerText || 'Confidential'));
  if(tpl.slideNumbers && (sl.kind==='content' || sl.kind==='agenda')) ctx.ph('sldNum', [{ runs:[{ t:String(idx+1), fld:'slidenum' }] }]);
  ctx.notes = sl.kind==='content' ? (sl.title.endsWith('(cont.)') ? '' : sl.notes||'') : '';
  return { xml: ctx.xml(), layout: layout.path, notes: ctx.notes, items: ctx.items };
}
/* The colored circle beside the title, with the slide's letter on it. The circle is a placeholder of the
   layout, so the slide must include it to show it; the letter is a text box laid over the circle. */
function badge(ctx, tpl, layout, letter){
  const b = tpl.badge; if(!b) return;
  const p = layout.ph.find(x=>String(x.idx)===String(b.idx)); if(!p) return;
  ctx.ph(q=>q===p, [{ runs:[{t:letter}], align:'ctr' }]);
  const box = tpl.boxOf(layout, p); if(!box) return;
  ctx.shape({ ...box, inset:[0,0,0,0], anchor:'ctr', name:'Letter', paras:[{ runs:[{t:letter, sz:b.size||24, color:b.color||'bg1', font:'head-template'}], align:'ctr' }] });
}

function notesXML(text){
  const paras = String(text).split(/\n/).map(l=>`<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>${esc(l)}</a:t></a:r></a:p>`).join('') || '<a:p><a:endParaRPr lang="en-US"/></a:p>';
  return `${XMLH}<p:notes ${NS}><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>`+
    `<p:sp><p:nvSpPr><p:cNvPr id="2" name="Slide Image Placeholder 1"/><p:cNvSpPr><a:spLocks noGrp="1" noRot="1" noChangeAspect="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp>`+
    `<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder 2"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>${paras}</p:txBody></p:sp>`+
    `</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>`;
}

function assemble(tpl, rendered, meta){
  const files = new Map(tpl.files);
  const ct = [], rel = [];
  const relTo = (from, to) => { const a=from.split('/'); a.pop(); const b=to.split('/'); let i=0; while(i<a.length && a[i]===b[i]) i++; return '../'.repeat(a.length-i)+b.slice(i).join('/'); };
  rendered.forEach((r,i)=>{
    const n=i+1, sp=`ppt/slides/slide${n}.xml`;
    files.set(sp, enc.encode(r.xml));
    let rels = `<Relationship Id="rId1" Type="${REL}/slideLayout" Target="${relTo(sp, r.layout)}"/>`;
    ct.push(`<Override PartName="/${sp}" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>`);
    if(meta.notes && tpl.notesMaster && r.notes){
      const np=`ppt/notesSlides/notesSlide${n}.xml`;
      files.set(np, enc.encode(notesXML(r.notes)));
      files.set(relsPath(np), enc.encode(`${XMLH}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="${REL}/notesMaster" Target="${relTo(np, tpl.notesMaster)}"/><Relationship Id="rId2" Type="${REL}/slide" Target="../slides/slide${n}.xml"/></Relationships>`));
      rels += `<Relationship Id="rId2" Type="${REL}/notesSlide" Target="../notesSlides/notesSlide${n}.xml"/>`;
      ct.push(`<Override PartName="/${np}" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>`);
    }
    files.set(relsPath(sp), enc.encode(`${XMLH}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${rels}</Relationships>`));
    rel.push(`<Relationship Id="rIdCs${n}" Type="${REL}/slide" Target="slides/slide${n}.xml"/>`);
  });
  const T = k => dec.decode(files.get(k));
  let pres = T('ppt/presentation.xml');
  const ids = `<p:sldIdLst>${rendered.map((_,i)=>`<p:sldId id="${256+i}" r:id="rIdCs${i+1}"/>`).join('')}</p:sldIdLst>`;
  pres = pres.replace(/(<p:sldSz\b)/, ids+'$1');
  files.set('ppt/presentation.xml', enc.encode(pres));
  files.set('ppt/_rels/presentation.xml.rels', enc.encode(T('ppt/_rels/presentation.xml.rels').replace('</Relationships>', rel.join('')+'</Relationships>')));
  const now = new Date().toISOString().replace(/\.\d+Z$/,'Z');
  files.set('docProps/core.xml', enc.encode(`${XMLH}<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>${esc(meta.title)}</dc:title><dc:creator>${esc(meta.author||'')}</dc:creator><cp:lastModifiedBy>${esc(meta.author||'')}</cp:lastModifiedBy><dcterms:created xsi:type="dcterms:W3CDTF">${now}</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">${now}</dcterms:modified></cp:coreProperties>`));
  files.set('docProps/app.xml', enc.encode(`${XMLH}<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Application>Microsoft Office PowerPoint</Application><PresentationFormat>Widescreen</PresentationFormat><Slides>${rendered.length}</Slides></Properties>`));
  // Keep only parts still in use, and list them in [Content_Types].xml
  // Package-level links to parts that are not in the template (labels, custom properties) are dropped
  files.set('_rels/.rels', enc.encode(T('_rels/.rels').replace(/<Relationship\b[^>]*?\/>/g, m=>{ const t=attr(m,'Target'); return !t || attr(m,'TargetMode')==='External' || files.has(t.replace(/^\//,'')) ? m : ''; })));
  const keep = new Set(['[Content_Types].xml']);
  const visit = part => { if(keep.has(part) || !files.has(part)) return; keep.add(part); const rp=relsPath(part); if(files.has(rp)){ keep.add(rp); readRels(files, part).forEach(r=>{ if(!r.external) visit(resolve(part, r.target)); }); } };
  keep.add('_rels/.rels');
  dec.decode(files.get('_rels/.rels')).replace(/<Relationship\b([^>]*?)\/?>/g,(m,a)=>{ const t=attr(a,'Target'); if(t && attr(a,'TargetMode')!=='External') visit(t.replace(/^\//,'')); return m; });
  for(const k of [...files.keys()]) if(!keep.has(k)) files.delete(k);
  let types = T('[Content_Types].xml').replace(/<Override PartName="\/([^"]+)"[^>]*\/>/g, (m,p)=> files.has(p) ? m : '');
  types = types.replace('</Types>', ct.filter(o=>!types.includes(o.match(/PartName="[^"]+"/)[0])).join('')+'</Types>');
  if(!/Extension="rels"/i.test(types)) types = types.replace('</Types>','<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/></Types>');
  files.set('[Content_Types].xml', enc.encode(types));
  return zip(files);
}

/* Public: build the .pptx bytes. opts: { template (ArrayBuffer), templateCfg, title, presenter, patientAs, dividers, notes, include, date, textScale (smallest text: 1 = Normal, 1.3 = Large; sections with room grow up to FS_MAX) } */
async function generate(data, opts){
  FS0 = Math.min(1.6, Math.max(0.8, Number(opts.textScale)||1)); FS_MAX = Math.max(2.3, FS0+0.4); setFS(FS0);
  usePalette(opts.templateCfg || {});
  const tpl = await loadTemplate(opts.template, opts.templateCfg);
  GENO_MAXH = tpl.area.h;
  const { slides, label } = plan(data, { ...opts, quoteLayout: !!tpl.L.quote });
  const pages = paginate(tpl, slides);
  const rendered = pages.map((s,i)=>renderSlide(tpl, s, i, pages.length));
  const bytes = assemble(tpl, rendered, { notes: opts.notes!==false, title: (S(opts.title)||'Case presentation')+' – '+label, author: S(opts.presenter) });
  // What the PDF needs to draw the same slides
  const deck = { W:tpl.W, H:tpl.H, theme:tpl.theme, bg:tpl.bg, badgeIdx: tpl.badge ? tpl.badge.idx : null,
    titleFace: ((opts.templateCfg||{}).pdf||{}).titleFont || 'title',
    slides: rendered.map(r=>({ layout: r.layout.split('/').pop().replace(/\.xml$/,''), items: r.items })) };
  return { bytes, label, count: pages.length, deck };
}

/* Sections that have something to show, for the options sheet */
function availableSections(d, secs){
  secs = (secs || SECTIONS).filter(s=>!s.aciu);
  const out=[]; let mse=false;
  secs.forEach(s=>{ if(s.id==='enc') return; if(s.id==='pres'){ if(asList(d.objectives).length) out.push({ id:'pres', num:s.num, title:'Objectives' }); return; } const on=s.fields.some(f=>filled(f,d));
    if(s.group){ if(!mse && secs.filter(x=>x.group).some(x=>x.fields.some(f=>filled(f,d)))){ out.push({ id:'mse', num:s.num.replace(/[A-Z]$/,''), title:s.group }); mse=true; } return; }
    if(on) out.push({ id:s.id, num:s.num, title:s.title }); });
  return out;
}

return { TEMPLATES, CASE_FORMAT, generate, availableSections, deidentify, _test:{ loadTemplate, plan, paginate, unzip, assemble, zip } };
})();
if (typeof module !== 'undefined') module.exports = CaseSlides;
