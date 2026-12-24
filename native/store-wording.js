/* App Store wording (owner's rule, Dec 2026, after Genogram's rejection under App Review guideline 2.3.10):
   the App Store app names no other stores, platforms, browsers, websites or apps (Genogram app, DSM-5-TR Study
   Companion, Claude, Google, Windows, Chrome, Edge, Android), and no hospital's name, logos or letterhead (MMWGH, Makati Medical Center). Word, PowerPoint and Keynote stay: they are file types.
   The website keeps its own wording, so the changes are made here, while build-web.js copies the app into www:
   index.html in the repo stays as on main, and patches from main keep applying cleanly.
   Each replacement must match exactly the number of times given (default 1), or the build stops, so a change on
   main that moves one of these sentences is noticed. check() then looks for any name left over in www.
   Features stay; only their wording changes (owner's choice 2026-12-17). */

// [from, to, times] in js/app.js (the app's main script, as written in index.html)
const APP = [
  // Genogram app -> genogram files
  ['shared with the Genogram app (isaymotion/genogram, js/genogram-engine.js)', 'shared with js/genogram-engine.js'],
  ["['update','Genograms whose people were moved by hand in the Genogram app keep those positions here.", "['update','Genograms opened from a genogram file keep the positions of people moved by hand."],
  ['These also open from and save to Genogram app files.', 'These also open from and save to genogram files.'],
  ['and Genogram app files with them open here.', 'and genogram files with them open here.'],
  ["title:'Genogram in step with the Genogram app'", "title:'Genogram files'"],
  ["'Opens and saves Genogram app files, so a family drawn in either app can be used in the other.'", "'Opens and saves genogram files, so a family drawn once can be used again.'"],
  ['>Open a Genogram app file<', '>Open a genogram file<'],
  ['>Save as a Genogram app file<', '>Save as a genogram file<'],
  ['/* One family as a file the Genogram app opens (isaymotion/genogram, "Open a genogram file"), and the other way round */', '/* One family as a genogram file, and the other way round */'],
  ['\'Saved. Open it in the Genogram app with "Open a genogram file".\'', "'Saved. Open it again with \"Open a genogram file\".'"],
  ["'That is not a genogram file from the Genogram app.'", "'That is not a genogram file.'"],
  // DSM-5-TR Study Companion (it cannot send material to the App Store app)
  ["title:'Works with the DSM-5-TR Study Companion', items:[\n      ['feature','Receive case material sent from the DSM-5-TR Study Companion; anticipated questions go to the speaker notes.'],\n", "title:'Slides: timeline and text size', items:[\n"],
  ['admissions sent from the DSM-5-TR Study Companion; drawn as its own slide after Past Psychiatric History.', 'admissions in this case; drawn as its own slide after Past Psychiatric History.'],
  [' Send again from the DSM app to update it.', ''],
  [' You can send it again from the DSM app.', ''],
  ['/* ----- inbox: case material sent from the DSM-5-TR Study Companion (same origin, isaymotion.github.io).', '/* ----- inbox: case material sent from another page on the same origin.'],
  ['The other app writes an array', 'The sender writes an array'],
  ['<h3>Case material from the DSM-5-TR Study Companion</h3>', '<h3>Case material received</h3>'],
  ["'Discard the material sent from the DSM-5-TR Study Companion?'", "'Discard the material received?'"],
  // Claude -> case JSON
  ['You can also paste text that Claude wrote from your photos.', 'You can also paste chart text copied from elsewhere.'],
  ['(scanned with the iPad or written by Claude)', '(scanned with the iPad or pasted)'],
  ['and a case JSON written by Claude', 'and a pasted case JSON'],
  ['/* A case JSON (from Claude or another iPad)', '/* A case JSON (pasted, or from another device)'],
  ["['feature','Import from Claude: send chart photos in a Claude chat, ask for the case JSON, and paste it in. Every visit becomes its own OPD note.']", "['feature','Import a case JSON: paste it in or choose the .json file. Every visit becomes its own OPD note.']"],
  ['>Import from Claude<', '>Import case JSON<'],
  ['<p><strong>Very messy pages: ask Claude</strong></p>', '<p><strong>Visits already in a case JSON</strong></p>'],
  ["<p>Send the photos in a Claude chat and ask for the <em>case JSON</em>. Copy the reply, paste it into the box and tap Sort into note: every visit becomes its own OPD note. Photos sent to Claude leave this device, so follow your hospital's rules for patient information.</p>", '<p>Paste a <em>case JSON</em> (the OPD case summary format) into the box and tap Sort into note: every visit becomes its own OPD note.</p>'],
  ["/* Claude's case JSON (pasted or as a file) -> OPD notes */", '/* A case JSON (pasted or as a file) -> OPD notes */'],
  ['<h3>Import a case from Claude</h3>', '<h3>Import a case JSON</h3>'],
  ['<p>In a Claude chat, send the chart photos and ask for the <strong>case JSON</strong> (the opd-case-summary format). Paste it here, or choose the .json file.</p>', '<p>Paste a <strong>case JSON</strong> (the OPD case summary format) here, or choose the .json file.</p>'],
  ["opdImportJSON(t, 'Claude case JSON')", "opdImportJSON(t, 'case JSON')"],
  // Google (the export buttons are already hidden in the App Store app; these are the visible mentions)
  ["title:'Page numbers in Google Docs'", "title:'Page numbers in Word exports'"],
  ['stay small and grey when a Word export is opened in Google Docs.', 'stay small and grey in every Word export.'],
  ["title:'Hospital protocol format, Google export, new name'", "title:'Hospital protocol format, new name'"],
  ["      ['feature','Save to Google Docs and Google Slides.'],\n", ''],
  ["hint:'Opens in PowerPoint, Keynote, or Google Slides, where you can edit it.'", "hint:'Opens in PowerPoint or Keynote, where you can edit it.'"],
  ["/* ---------- Google Docs and Slides export: the app's Google sign-in key", '/* ---------- Export sign-in key'],
  ['Leave it empty to hide the Google buttons.', 'Empty hides those buttons; the App Store app never shows them.'],
  ['/* ----- the files themselves, so Share and Google Drive make the same thing ----- */', '/* ----- the files themselves ----- */'],
  ['Google sign-in comes back with its own #access_token=..., which is left alone.', 'A sign-in return with #access_token=... is left alone.'],
  // Windows, browsers, the website
  ['(Preview or Photos on a Mac, Snipping Tool on Windows)', '(Preview or Photos on a Mac)'],
  ["so Microsoft Word opens them", "so Word opens them"],
  ['(iPad, Mac or Windows laptop)', '(iPad, iPhone or Mac)'],
  [' <strong>Windows 11:</strong> open Snipping Tool, snip the page, choose <strong>Text actions</strong>, then <strong>Copy all text</strong>.', ''],
  ['In <strong>Chrome or Edge</strong>, click the install button at the right end of the address bar. In <strong>Safari on a Mac</strong>, choose File &gt; Add to Dock. Records stay in the browser you install from.', ''],
  ['!/iPad|iPhone|Android/.test(navigator.userAgent)', '!/iPad|iPhone/.test(navigator.userAgent)'],
  ["const GUIDE_PDF = 'https://isaymotion.github.io/case-psychinterview/guide/PsychInterview-User-Guide.pdf';", ''],
  ['<p class="g-pdf">The full guide with pictures: <a href="${GUIDE_PDF}" target="_blank" rel="noopener">open the PDF</a> (needs internet).</p>', ''],
  // Rx Generator (another app of the owner's): prescriptions keep the import, without the name
  ["from the owner's Rx Generator (isaymotion/RXgenerator)", 'with its own checks'],
  ["(the first twelve are the Rx Generator's own, so its templates open here)", '(the first twelve labels are used in saved medicine files: keep them)'],
  ["/* The Rx Generator's backup file <-> prescribers and medicines here */", '/* A saved prescriber file <-> prescribers and medicines here */'],
  ['Open a file saved from Rx Generator or from PsychInterview on another device, or save one here.', 'Open a file saved from PsychInterview on another device, or save one here.'],
  ['>Copy from Rx Generator on this device<', '>Copy saved prescribers on this device<'],
  [' A backup file from Rx Generator opens here with its profiles and templates.', ' They can be moved to another device with one file.'],
  // No hospital's name, logos or letterhead built in (owner's choice 2026-12-17: Apple's rule on third-party logos).
  // Residents add their own: Letterhead (case protocol), My own logo / Header image / My headers (certificates).
  [/const PROTOCOL_HEAD = \{[\s\S]*?\n\};/, "const PROTOCOL_HEAD = { lines: [], logoLeft: null, logoRight: null };   // App Store: no built-in letterhead"],
  [/const HEADS = \{[\s\S]*?\n\};/, 'const HEADS = {};'],
  ["  {t:'radio', id:'headPreset', label:'Header', o:[...Object.keys(HEADS),'Custom'], hint:'Fills in the lines below; you can still change any of them. Remembered on this device.'},\n", ''],
  ["hint:'For example: Republic of the Philippines · Department of Health.'", "hint:'For example: Republic of the Philippines.'"],
  ["o:['Hospital logos (MMWGH)','My own logo','Header image','No logo']", "o:['My own logo','Header image','No logo']"],
  ["d.logo==='Hospital logos (MMWGH)' ? 'mmwgh' : ", ''],
  ["A preset fills the header lines; every line can still be changed. Only MMWGH's logos are built in (PROTOCOL_HEAD);\n   another hospital uses", 'No logos are built in: a hospital uses'],
  ["const OPD_HOSPITAL = 'Mariveles Mental Wellness and General Hospital';", "const OPD_HOSPITAL = '';"],
  ["[OPD_HOSPITAL, unit && !/^opd$/i.test(unit) ? unit : 'Out-Patient Unit'].join(' · ')", "[OPD_HOSPITAL, unit && !/^opd$/i.test(unit) ? unit : 'Out-Patient Unit'].filter(Boolean).join(' · ')"],
  ['        <p class="small"><button class="linkbtn" id="lhMM">Use the MMWGH letterhead</button></p>\n', ''],
  ["        s2.querySelector('#lhMM').onclick=()=>{ L.logoLeft=PROTOCOL_HEAD.logoLeft; L.logoRight=PROTOCOL_HEAD.logoRight;\n          s2.querySelector('#lhLines').value=PROTOCOL_HEAD.lines.map(l=>l.b?'*'+l.t:l.t).join('\\n'); show(); };\n", ''],
  ["MMWGH's two (left and right), or the user's own on the left", "two (left and right), or the user's own on the left"],
  ["'Choose your header on medical certificates, clinical abstracts and PWD certificates: Mariveles Mental Wellness and General Hospital, or your own. MMWGH\\'s logos are built in; add your own logo, or a picture of your whole letterhead.'", "'Choose your header on medical certificates, clinical abstracts and PWD certificates: type your hospital\\'s lines, add its logo, or a picture of your whole letterhead.'"],
  ["title:'Fewer built-in headers'", "title:'Headers on certificates'"],
  ['Certificates and abstracts now offer one built-in header and Custom. For another hospital, choose Custom, type its lines, and save it under My headers to switch to it in one tap.', 'Certificates and abstracts: type the lines of your hospital under Header, and save them under My headers to switch to them in one tap.'],
  // First-release clean-up (2026-12-24, her request): What's new says nothing about other apps, a browser, installing from the web or a PDF guide
  ["The app now says \"this device\" instead of \"this device\". The Backup card explains how to move records between an iPad and a laptop, and a laptop browser shows how to install PsychInterview as its own app.", 'The Backup card explains how to move records between an iPad and a Mac.'],
  ["      ['update','How to use and the PDF guide are updated to match.'],\n", ''],
  ['How to use and the PDF user guide now cover', 'How to use now covers'],
  [' The PDF with pictures is linked at the top.', ''],
  ['<p>Web app developed in 2026 by', '<p>App developed in 2026 by'],
  ['How to use and the PDF guide have a new Prescription part.', 'How to use has a new Prescription part.'],
];

// How to use (guide.js): changes per chapter number, on the decoded HTML. Chapter 2 is replaced whole.
const INSTALL = `<p class="lead">Get PsychInterview from the App Store on your iPad, iPhone or Mac (one with an Apple chip). It works offline from the first time you open it.</p>
<ol class="steps">
  <li>Open PsychInterview from its icon. Records are saved inside the app on this device only.</li>
  <li>Free use covers 2 patients; the sample patients do not count. <b>PsychInterview Monthly</b> unlocks unlimited patients (<b>Subscription</b> on the Records page).</li>
  <li>On the same page, turn on the <b>passcode lock</b> and <b>automatic backup</b> (section 10).</li>
</ol>`;
const GUIDE = {
  1: [[', Keynote or Google Slides)', ' or Keynote)'],
      ['(your iPad or laptop)', '(your iPad, iPhone or Mac)'],
      ["Deleting the app, or clearing the browser's website data, erases the records.", 'Deleting the app erases the records.']],
  6: [[' <span class="kbtn">Save to Google Docs</span> puts it in your Google Drive (sign in when asked).', '']],
  7: [['PowerPoint, PDF, Keynote or Google Slides.', 'PowerPoint, PDF or Keynote.']],
  9: [['<span class="kbtn">Import from Claude</span>', '<span class="kbtn">Import case JSON</span>', 2],
      [' <b>Windows 11:</b> snip the page with Snipping Tool and choose <b>Text actions &gt; Copy all text</b>.', ''],
      ['<h3>Very messy pages: ask Claude</h3>', '<h3>Visits already in a case JSON</h3>'],
      ['<p>Send the chart photos in a Claude chat and ask for the <i>case JSON</i>. Copy the reply, paste it into the Chart text box', '<p>Paste a <i>case JSON</i> (the OPD case summary format) into the Chart text box'],
      [" Photos sent to Claude leave your device, so follow your hospital's rules for patient data.", '']],
  8: [['If you use Rx Generator, <span class="kbtn">Open file</span> brings in its backup with your profiles and templates.', '<span class="kbtn">Save file</span> and <span class="kbtn">Open file</span> move your prescribers and medicines to another device.'],
      ["Tap <b>Mariveles Mental Wellness and General Hospital</b>, or <b>Custom</b> and type your own hospital's lines. Every line can still be changed. Under <b>Logo</b>, MMWGH's two logos are built in; another hospital can tap <b>My own logo</b>", "Type your hospital's lines. Under <b>Logo</b>, tap <b>My own logo</b>"]],
  12: [['On a Mac use ⌘ and ⌥ Option; on Windows use Ctrl and Alt.', 'On a Mac use ⌘ and ⌥ Option, or Ctrl and Alt on other keyboards.']],
  13: [['It works offline; the PDF with pictures needs internet.', 'It works offline.'],
       ['Only the first time, and for updates or Google export. Everything else works offline. The <b>Offline copy</b> panel at the bottom of the page shows whether the whole app is saved.', 'No. Everything works offline. Updates come through the App Store.'],
       ['Make sure you opened the app from its icon (Home Screen, Dock or Start menu), not a browser tab. Records are also lost if the browser\'s website data is cleared; restore your latest backup.', 'Records stay until you delete them or delete the app. Restore your latest backup (Records page).'],
       ['Microsoft Word shows a repair message.', 'Word shows a repair message.'],
       ['Update the app (open it with internet) and export again.', 'Update the app from the App Store and export again.'],
       ['Open the app from its icon; keep', 'Keep']],
};

// Names that must not appear anywhere in www (comments included). "edge" in lower case is ordinary English.
const BANNED_CS = /\bWindows\b|\bEdge\b|MMWGH/;   // 'mmwgh' in lower case is an internal code value
const BANNED = /rx ?generator|google play|play store|play console|android|chrome|\bclaude\b|genogram app\b|study companion|\bDSM app\b|github\.io(?!\/case-psychinterview\/privacy\.html)|start menu|address bar|microsoft|Mariveles|Makati|Central Luzon|Department of Health/i;
// "Google" is checked in the visible text: guide.js, What's new, and the app script outside the hidden Google export code
// (lines that only run when gReady(), i.e. never inside the App Store app).
const GOOGLE_OK = /wgoogle|gReady|gStart|gSignIn|GOOGLE_CLIENT_ID|googleusercontent|accounts\.google|vnd\.google-apps|googleapis|'google-|psyCaseApp\.google/;

function rep(s, list, where) {
  for (const [from, to, times = 1] of list) {
    const re = from instanceof RegExp, n = re ? (s.match(new RegExp(from.source, 'g')) || []).length : s.split(from).length - 1;
    if (n !== times) throw new Error(`store-wording: ${where}: expected ${times} of ${re ? from : JSON.stringify(from.slice(0, 80))}, found ${n}`);
    s = re ? s.replace(from, () => to) : s.split(from).join(to);
  }
  return s;
}
const app = s => rep(s, APP, 'app.js');
function guide(src) {
  const vm = require('vm'), ctx = { window: {} };
  vm.runInNewContext(src, ctx);
  const G = ctx.window.PI_GUIDE;
  if (!Array.isArray(G)) throw new Error('store-wording: guide.js has no PI_GUIDE');
  for (const c of G) {
    if (String(c.n) === '2') { if (!/^Installing the app/.test(c.title)) throw new Error('store-wording: guide chapter 2 is not the install chapter'); c.title = 'Installing the app'; c.html = INSTALL; }
    if (GUIDE[c.n]) c.html = rep(c.html, GUIDE[c.n], 'guide chapter ' + c.n);
  }
  return 'window.PI_GUIDE = ' + JSON.stringify(G, null, 1) + ';\n';
}
function check(out) {
  const fs = require('fs'), path = require('path'), vm = require('vm'), hits = [];
  // a replacement must never break the scripts (an apostrophe in a quoted string did once)
  for (const f of ['js/app.js', 'guide.js', 'slides.js', 'pdf.js']) {
    try { new vm.Script(fs.readFileSync(path.join(out, f), 'utf8'), { filename: f }); }
    catch (e) { console.error(`Store build FAILED: ${f} no longer runs after the wording changes: ${e.message}`); process.exit(1); }
  }
  (function walk(dir) {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const f = path.join(dir, e.name), rel = path.relative(out, f);
      if (e.isDirectory()) { walk(f); continue; }
      if (rel === path.join('js', 'capacitor.js') || !/\.(html|js|css|json|txt|webmanifest|svg)$/i.test(e.name)) continue;
      let gate = false;
      fs.readFileSync(f, 'utf8').split('\n').forEach((line, i) => {
        if (/\/\* ----- Google Docs and Slides: an editable copy/.test(line)) gate = true;      // hidden export code starts
        if (gate && /\/\* ----- (?!Google)/.test(line) && !/Google/.test(line)) gate = false;   // next block
        const m = line.match(BANNED) || line.match(BANNED_CS);
        if (m && m[0].toLowerCase() === 'microsoft' && /openxmlformats/.test(line)) return;   // file metadata inside .pptx, not shown
        if (m) hits.push(`${rel}:${i + 1}: "${m[0]}"`);
        if (!gate && /google/i.test(line) && !GOOGLE_OK.test(line)) hits.push(`${rel}:${i + 1}: "Google"`);
      });
    }
  })(out);
  // What's new is read by App Review: no web, browser or PDF guide wording either
  const js = fs.readFileSync(path.join(out, 'js', 'app.js'), 'utf8'), n0 = js.indexOf('const CHANGELOG=['), n1 = js.indexOf('const NEWS_TYPE');
  if (n0 < 0 || n1 < n0) throw new Error("store-wording: What's new not found");
  js.slice(n0, n1).split('\n').forEach(l => {
    const m = l.match(/\b(web ?apps?|web ?site|browser|PDF (user )?guide|PDF with pictures|other apps?|either app|google|DSM|companion app|usap tayo|MSE trainer|kaplan|shea|stahl|rx generator|canva|slidescarnival|play store|laptop browser)\b/i);
    if (m) hits.push(`What's new: "${m[0]}" in ${l.trim().slice(0, 90)}`);
  });
  if (hits.length) { console.error('Store wording check FAILED (names of other apps, stores or platforms):\n  ' + hits.join('\n  ')); process.exit(1); }
  console.log('store wording check passed');
}
module.exports = { app, guide, check };
