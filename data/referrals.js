/* ACIU admission and referral content: units, message wording, admitting orders, reminders and missing-item rules.
   Source: the First Year Guide (ACIU/ER/Triage Guide). Lines marked "added" are not in the guide.
   This file is shared with Ward Kit (isaymotion/wardkit). Keep it free of any page or PsychInterview code:
   everything here is a plain function of a "facts" object (see FACTS below), so both apps can use the same copy.
   Rules: never fill in a finding, a negative or a dose that was not entered. A gap is printed in [brackets]. */
(function (root) {
  'use strict';
  /* FACTS (all optional; text unless noted): name, mrn, age (number), sex ('M' | 'F' | ''), agesex, unit, hd, address, edu, religion, brought, contact,
     cc, hpi, brief, anamnesis, pastPsych, medical, family, substance, vs, mse, si, hi, dx, meds, goals, escape, assault,
     seniorTold ('Yes' | 'No' | ''), senior, seniorSaid, changes, readmitted (true/false), labs: [{test, value, range, flag}], cxr, otherLabs,
     orders: {unit, relatives, diet: [], dx: [], prec: [], other} */
  var s = function (v) { return typeof v === 'string' ? v.trim() : v == null ? '' : String(v).trim(); };
  var one = function (v) { return s(v).replace(/\s*\n+\s*/g, ' ').replace(/\s{2,}/g, ' '); };
  var or = function (v, gap) { return one(v) || '[' + gap + ']'; };
  var dot = function (v) { v = one(v); return !v || /[.!?”"\]]$/.test(v) ? v : v + '.'; };
  var quote = function (v) { v = one(v); return !v ? '"[verbatim]"' : /["“”]/.test(v) ? v : '"' + v + '"'; };

  /* ---------- Who a message goes to ---------- */
  var TARGETS = [
    { id: 'senior', group: 'New ACIU admission', label: 'ACIU senior', note: 'Refer to the ACIU senior first, before the consultant. Send the history before 7 AM or before the endorsement.' },
    { id: 'consultant', group: 'New ACIU admission', label: 'Consultant', note: 'A shorter version, for after the ACIU senior has been told.' },
    { id: 'endorse', group: 'New ACIU admission', label: 'Morning endorsement', note: 'A script to read aloud, in the order of the First Year Guide.' },
    { id: 'reassess', group: 'Current patient', label: 'Reassessment', note: 'The endorsement for a patient reassessed yesterday.' },
    { id: 'update', group: 'Current patient', label: 'Update to a senior or consultant', note: 'If in doubt: Senior ACIU, then Senior Ward, then Consultant.' },
    { id: 'gms', group: 'Another unit', label: 'GMS (IM/FM)', to: 'GMS-IM/FM', note: 'Name the exact abnormal result, in the message and in the side notes.' },
    { id: 'hact', group: 'Another unit', label: 'HACT', to: 'HACT', note: 'For reactive syphilis, known HIV, or HIV counseling and testing with consent. Send this as a direct message, not in a group chat. HACT gives verbal findings only.' },
    { id: 'vhc', group: 'Another unit', label: 'VHC', to: 'VHC', note: 'For a reactive hepatitis panel. Say which marker is reactive.' },
    { id: 'hftu', group: 'Another unit', label: 'HFTU', to: 'HFTU', note: 'For a suspicious chest X-ray. Also refer to the consultant. If in ACIU 2: solo room if available, or consider transfer to ACIU 1.' },
    { id: 'msw', group: 'Another unit', label: 'MSW', to: 'MSW', note: 'For discharge planning, calls to relatives, home visits and ward transfers.' },
    { id: 'ipcc', group: 'Another unit', label: 'IPCC', to: 'IPCC', note: 'For ward placement with an infectious diagnosis, such as lice, PTB, pneumonia, conjunctivitis or hepatitis.' },
    { id: 'dental', group: 'Another unit', label: 'Dental', to: 'Dental', note: '' },
    { id: 'urgent', group: 'Urgent event', label: 'Fall, seizure, suicide or escape attempt', note: 'Call the senior on duty first. Do not wait for a reply to a message.' }
  ];
  var target = function (id) { return TARGETS.filter(function (t) { return t.id === id; })[0]; };
  /* Ready-made reasons that can be tapped into the Reason box */
  var REASONS = {
    msw: ['discharge planning', 'contacting relatives', 'a home visit', 'notifying relatives about a ward transfer'],
    hact: ['HIV counseling', 'HIV testing, with the patient\'s consent', 'HACT evaluation'],
    ipcc: ['ward placement'],
    urgent: ['fall', 'seizure', 'suicide attempt', 'escape attempt']
  };
  var REASSESS = ['Needs improvement', 'May still be improved', 'Improving', 'Manageable'];

  /* ---------- Admitting orders ---------- */
  var ORDERS = {
    unit: ['ACIU 1', 'ACIU 2'], relatives: ['With relatives', 'Without relatives'],
    diet: ['DAT', 'Hypoallergenic', 'DM', 'Low salt', 'Low fat'],
    dx: ['CBC w/ PC', 'FBS, Lipid profile', 'BUN, BUA, Crea', 'SGOT, SGPT', 'Na, K', 'HBsAg, Anti-HCV', 'Syphilis screening', '12L ECG', 'CXR PA', 'TSH, FT3, FT4', 'UA', 'Lithium assay on Day 5', 'Pregnancy test'],
    prec: ['Suicide', 'Homicide', 'Escape', 'Assault']
  };
  var ONLY_IF = ['Lithium assay on Day 5', 'Pregnancy test'];   // not ticked at the start: they depend on the patient
  var DEFAULT_DX = ORDERS.dx.filter(function (x) { return ONLY_IF.indexOf(x) < 0; });
  var LITHIUM_ORDER = 'Ensure adequate hydration. WOF signs and symptoms of lithium toxicity';

  var who = function (f) { return or(f.name, 'full name') + ', ' + or(f.agesex, 'age/sex'); };
  function ordersText(f) {
    var o = f.orders || {}, L = [], dx = o.dx || [], prec = o.prec || [];
    L.push('ADMITTING ORDERS (draft, for review by the admitting physician)', who(f), '');
    L.push('- Please admit patient to ' + (o.unit || '[ACIU 1 / ACIU 2]') + ', ' + (o.relatives ? o.relatives.toLowerCase() : '[with / without relatives]'));
    L.push('- Secure consent for admission and management', '- Routine ward care');
    L.push('- Diet: ' + ((o.diet || []).join(', ') || '[diet]'), '- Monitor VS and I/O q4hrs then record');
    L.push('- Diagnostics:' + (dx.length ? '' : ' [none ticked]')); dx.forEach(function (x) { L.push('   - ' + x); });
    L.push('- Medications:' + (s(f.meds) ? '' : ' [to be decided with senior/consultant]')); s(f.meds).split(/\s*;\s*/).filter(Boolean).forEach(function (x) { L.push('   - ' + x); });
    s(o.other).split(/\n+/).map(s).filter(Boolean).forEach(function (x) { L.push('- ' + x.replace(/^[-•]\s*/, '')); });
    L.push(prec.length ? '- Strict ' + list(prec.map(function (x) { return x.toUpperCase(); })) + ' precautions' : '- [precautions]', '- Refer');
    return L.join('\n');
  }
  function list(a) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + (a.length > 2 ? ',' : '') + ' and ' + a[a.length - 1]; }

  /* ---------- Reading results ---------- */
  var num = function (v) { var m = s(v).replace(/,/g, '').match(/-?\d+(?:\.\d+)?/); return m ? parseFloat(m[0]) : null; };
  var top = function (range) { var m = s(range).replace(/,/g, '').match(/\d+(?:\.\d+)?\s*(?:-|–|—|to)\s*(\d+(?:\.\d+)?)/i); return m ? parseFloat(m[1]) : null; };
  var reactive = function (v) { v = s(v); return /reactive|positive|\(\+\)/i.test(v) && !/non[\s-]*reactive|not reactive|negative/i.test(v); };
  var findLab = function (f, re) { return (f.labs || []).filter(function (r) { return re.test(r.test) && s(r.value); }); };
  var line = function (r) { return r.test + ' ' + s(r.value) + (s(r.range) ? ' (normal ' + s(r.range) + ')' : ''); };
  var flagged = function (r) { return !!r.flag; };

  /* What the guide says about the results entered: [{to, reason, result, t}]; to is '' when the guide says a referral is not needed yet */
  function labHints(f) {
    var out = [], lft = findLab(f, /SGOT|SGPT|\bAST\b|\bALT\b/i).filter(function (r) { return r.flag === 'H'; });
    if (lft.length) {
      var high = lft.some(function (r) { var t = top(r.range), v = num(r.value); return t && v >= 2 * t; }), res = lft.map(line).join('; ');
      out.push(high ? { to: 'gms', reason: 'transaminitis', result: res, t: 'Liver enzymes are at least twice the upper limit: refer to GMS.' }
        : { to: '', reason: 'transaminitis', result: res, t: 'Liver enzymes are less than twice the upper limit: referral to GMS is generally not encouraged. Repeat before discharge.' });
    }
    var eo = findLab(f, /eosinophil/i).filter(function (r) { return r.flag === 'H'; });
    if (eo.length) out.push({ to: 'gms', reason: 'eosinophilia', result: eo.map(line).join('; '), t: 'High eosinophils. If mild: request fecalysis and check for rash, allergic reaction or asthma. If moderate to severe: refer to GMS.' });
    var hb = findLab(f, /h(a)?emoglobin|^hgb$|^hb$/i).filter(function (r) { return r.flag === 'L'; });
    if (hb.length) {
      var mcv = findLab(f, /\bMCV\b/i)[0], rbc = findLab(f, /\bRBC\b/i)[0], m = mcv && rbc && num(rbc.value) ? num(mcv.value) / num(rbc.value) : null;
      if (m != null && (m < 5 || m > 60)) m = null;   // the two values are not in fL and 10^12/L, so no index is shown
      out.push({ to: m == null || m < 13 ? 'gms' : '', reason: 'anemia', result: hb.map(line).join('; ') + (m == null ? '' : '; Mentzer index ' + m.toFixed(1)),
        t: 'Low hemoglobin. ' + (m == null ? 'Compute the Mentzer index (MCV divided by RBC). If below 13, request a PBS and refer to GMS.' : m < 13 ? 'Mentzer index is ' + m.toFixed(1) + ', below 13: request a PBS and refer to GMS.' : 'Mentzer index is ' + m.toFixed(1) + ', not below 13.') });
    }
    var hep = findLab(f, /HBsAg|HCV/i).filter(function (r) { return reactive(r.value); });
    if (hep.length) out.push({ to: 'vhc', reason: 'reactive ' + hep.map(function (r) { return r.test; }).join(' and '), result: hep.map(line).join('; '), t: 'Reactive hepatitis panel: refer to VHC.' });
    var sti = findLab(f, /syphilis|VDRL|RPR|HIV|TPHA/i).filter(function (r) { return reactive(r.value); }).map(line)
      .concat(s(f.otherLabs).split(/[\n;]+/).filter(function (x) { return /syphilis|VDRL|RPR|TPHA|\bHIV\b/i.test(x) && reactive(x); }).map(one));
    if (sti.length) out.push({ to: 'hact', reason: 'HACT evaluation', result: '', t: 'Reactive result for HACT. Give the result to the HACT contact directly.' });
    if (s(f.cxr) && !/\b(normal|clear|unremarkable|no significant|no active)\b/i.test(f.cxr)) out.push({ to: 'hftu', reason: 'suspicious chest X-ray findings', result: 'CXR: ' + one(f.cxr), t: 'If the chest X-ray reading is suspicious: refer to HFTU and to the consultant.' });
    return out;
  }

  /* Reminders to check before signing: [{t, add?}]; add is {dx: 'test'} or {other: 'order'} for a one-tap button */
  function checks(f) {
    var o = f.orders || {}, dx = o.dx || [], med = s(f.meds), out = [], has = function (re) { return re.test(med); };
    var li = has(/lithium/i), liver = findLab(f, /SGOT|SGPT|\bAST\b|\bALT\b/i), renal = findLab(f, /creatinine|\bcrea\b|\bBUN\b/i), thy = findLab(f, /TSH|FT3|FT4/i);
    if (f.sex === 'F' && f.age >= 12 && f.age <= 55 && dx.indexOf('Pregnancy test') < 0) out.push({ t: 'Female patient of reproductive age: the guide includes a pregnancy test.', add: { dx: 'Pregnancy test' } });
    if (li) {
      if (dx.indexOf('Lithium assay on Day 5') < 0) out.push({ t: 'Lithium is on the list: the guide includes a lithium assay on Day 5.', add: { dx: 'Lithium assay on Day 5' } });
      if (!/hydration/i.test(s(o.other))) out.push({ t: 'When starting lithium, the guide orders adequate hydration and watching for lithium toxicity.', add: { other: LITHIUM_ORDER } });
      if (renal.some(function (r) { return r.flag === 'H'; }) || thy.some(flagged)) out.push({ warn: true, t: 'Lithium with an abnormal kidney or thyroid result: the guide says to refrain. Discuss with your senior.' });
      else if (!renal.length || !thy.length) out.push({ t: 'Lithium: no ' + (!renal.length && !thy.length ? 'kidney or thyroid' : !renal.length ? 'kidney' : 'thyroid') + ' results are entered yet. The guide says to refrain if either is impaired.' });
    }
    if (has(/valpro/i)) {
      if (liver.some(function (r) { return r.flag === 'H'; })) out.push({ warn: true, t: 'Valproic acid with abnormal liver enzymes: the guide says to refrain. Discuss with your senior.' });
      else if (!liver.length) out.push({ t: 'Valproic acid: no liver results are entered yet. The guide says to refrain in hepatic derangement.' });
    }
    if (has(/clozapine/i)) out.push({ t: 'Clozapine: repeat CBC one week after every dose adjustment.' });
    if (f.age && (f.age < 18 || f.age >= 60)) out.push({ t: (f.age < 18 ? 'Adolescent' : 'Elderly') + ' patient: start low, go slow.' });
    if (f.readmitted) out.push({ t: 'Previously admitted: the guide recommends a chest X-ray every 6 months and hepatitis screening yearly, so a recent result may be enough.' });
    if (med) out.push({ t: 'Doses are usually first adjusted on the 3rd day, then every other day if needed. Antidepressants take longer.' });
    return out;
  }

  /* ---------- Messages ---------- */
  var greet = function (now) { var n = (now || new Date()).getHours(); return 'Good ' + (n < 12 ? 'morning' : n < 18 ? 'afternoon' : 'evening') + ', Doc.'; };
  function mseLine(f) {
    var a = [dot(f.mse) || '[pertinent findings]', safety(f)];
    return a.filter(Boolean).join(' ');
  }
  /* SI and HI typed only in the MSE paragraph count as documented; they are not repeated as a gap */
  var told = function (f, k) { return !!one(f[k]) || (k === 'si' ? /\bSI\b|suicid|\bSI\/HI\b/ : /\bHI\b|homicid/i).test(one(f.mse)); };
  function safety(f) {
    var a = [['si', 'SI'], ['hi', 'HI']].map(function (r) { return one(f[r[0]]) ? r[1] + ': ' + one(f[r[0]]) : told(f, r[0]) ? '' : r[1] + ': [not documented]'; }).filter(Boolean).join('. ');
    return dot(a) + (one(f.escape) ? ' Escape risk: ' + dot(f.escape) : '') + (one(f.assault) ? ' Assault risk: ' + dot(f.assault) : '');
  }
  var place = function (f) { return or(f.unit, 'unit') + (s(f.hd) ? ', HD ' + s(f.hd) : ''); };
  var precLine = function (f) { var p = (f.orders && f.orders.prec) || []; return p.length ? 'strict ' + list(p.map(function (x) { return x.toLowerCase(); })) + ' precautions' : '[precautions]'; };

  /* x: { reason, result, findings, status (reassessment), now }. Returns { text, side } (side = a line for the side notes) */
  function build(id, f, x) {
    x = x || {}; f = f || {};
    var L = [], G = greet(x.now), t = target(id), side = '';
    if (id === 'senior' || id === 'consultant') {
      var unit = one((f.orders && f.orders.unit) || f.unit);
      L.push(G + ' Respectfully referring a new patient for admission to ' + (unit || '[ACIU 1 / ACIU 2]') + '.', '');
      L.push(who(f) + ', brought by ' + or(f.brought, 'relatives/barangay/social worker'), 'CC: ' + quote(f.cc), 'HPI: ' + or(f.brief || f.hpi, 'onset to today'), 'Past psych: ' + or(f.pastPsych, 'not stated'));
      if (id === 'senior') L.push('Medical / substance: ' + [or(f.medical, 'medical history not stated'), or(f.substance, 'substance use not stated')].join('; '));
      L.push('MSE: ' + mseLine(f));
      if (id === 'senior') L.push('VS: ' + or(f.vs, 'BP, HR, RR, Temp, O2 sat'));
      L.push('Impression: ' + or(f.dx, 'diagnosis'));
      L.push('Plan: ' + (one(f.meds) || 'medications for your guidance') + '; admission labs; ' + precLine(f));
      if (id === 'consultant' && f.seniorTold === 'Yes') L.push('Discussed with ACIU senior, ' + (one(f.senior) ? (/^dr/i.test(one(f.senior)) ? '' : 'Dr. ') + one(f.senior) : 'Dr. [name]') + '.' + (one(f.seniorSaid) ? ' ' + dot(f.seniorSaid) : ''));
      L.push('', 'For your guidance, Doc. Thank you.');
    } else if (id === 'endorse') {
      L.push('Respectfully endorsing ' + [who(f), or(f.address, 'address'), or(f.edu, 'educational attainment'), or(f.religion, 'religion')].join(', ') + ', brought yesterday with ' + or(f.brought, 'relatives/barangay/social worker') + ', who came in with a chief complaint of ' + quote(f.cc) + '.', '');
      [['For the history of present illness', f.hpi || f.brief], ['For the anamnesis', f.anamnesis], ['For the past psychiatric history', f.pastPsych], ['For the past medical history', f.medical],
        ['For the family medical and psychiatric history', f.family], ['For the substance use', f.substance]].forEach(function (r) { L.push(r[0] + ': ' + dot(or(r[1], 'not stated')), ''); });
      L.push('For the MSE: ' + mseLine(f), '', 'Patient was assessed as a case of ' + dot(or(f.dx, 'diagnosis')).replace(/\.$/, '') + '; for medications: ' + dot(or(f.meds, 'medications')));
      if (one(f.goals)) L.push('', 'Goals for management with the patient while at the ACIU: ' + dot(f.goals));
    } else if (id === 'reassess') {
      L.push('For patient ' + who(f) + ', reassessed yesterday as ' + (s(x.status).toLowerCase() || '[needs improvement / may still be improved / improving / manageable]') + '.', '', 'MSE: ' + (one(x.findings) ? dot(x.findings) + ' ' + safety(f) : mseLine(f)), '');
      L.push(one(x.reason) ? 'Adjustments were made with medications: ' + dot(x.reason) : '[Adjustments were made with medications: ___ / Current doses were maintained.]');
      if (one(f.meds)) L.push('Current medications: ' + dot(f.meds));
    } else if (id === 'update') {
      L.push(G + ' Re: ' + who(f) + ', ' + place(f) + ', case of ' + dot(or(f.dx, 'diagnosis')), or(x.findings, 'what changed, and when'), 'MSE: ' + mseLine(f), 'VS: ' + or(f.vs, 'vital signs'), 'Current meds: ' + or(f.meds, 'medications'), or(x.reason, 'the question or decision needed'), 'Thank you, Doc.');
    } else if (id === 'urgent') {
      L.push(G + ' URGENT: ' + or(x.reason, 'fall / seizure / suicide attempt / escape attempt') + '.', who(f) + ', ' + place(f) + ', case of ' + dot(or(f.dx, 'diagnosis')), 'What happened: ' + or(x.findings, 'what, when, witnessed or not'), 'Now: [current condition, GCS, injuries]', 'VS: [BP, HR, RR, Temp, O2 sat, taken now]', 'Done: ' + or(x.result, 'what was done'), 'Current meds: ' + or(f.meds, 'medications'), 'Needed now: [request]');
    } else if (id === 'msw') {
      L.push(G + ' Respectfully referring ' + who(f) + (s(f.mrn) ? ', hospital no. ' + s(f.mrn) : '') + ', ' + place(f) + ',', 'case of ' + dot(or(f.dx, 'diagnosis')), 'For assistance with ' + dot(or(x.reason, 'discharge planning / contacting relatives / home visit / ward transfer')));
      if (one(x.findings)) L.push(dot(x.findings));
      L.push('Relative / contact: ' + ([one(f.brought), one(f.contact)].filter(Boolean).join(', ') || '[name and number]'), 'Thank you.');
    } else {
      var why = one(x.reason).replace(/\.$/, '');
      L.push(G + ' Respectfully referring ' + who(f) + (s(f.mrn) ? ', hospital no. ' + s(f.mrn) : '') + ', ' + place(f) + ',', 'case of ' + dot(or(f.dx, 'diagnosis')));
      var plain = /^(ward placement|HIV |HACT evaluation)/i.test(why);
      L.push('Reason: for ' + (plain ? '' : 'further evaluation and management of ') + (why || '[specific problem]') + '.');
      if (one(x.result)) L.push('Pertinent result: ' + dot(x.result)); else if (id !== 'dental' && id !== 'hact') L.push('Pertinent result: [test, value, reference range, date]');
      L.push('Pertinent findings: ' + or(x.findings, 'symptoms, vital signs, PE'), 'Current meds: ' + or(f.meds, 'medications'), 'Thank you, Doc.');
      side = 'Refer to ' + t.to + ' for ' + (plain ? '' : 'further evaluation and management of ') + (why || '[specific problem]') + '.';
    }
    return { text: L.join('\n'), side: side };
  }

  /* What the receiver is likely to ask about: [{k, t}]; k names the fact, so the app can link to its field */
  function missing(id, f, x) {
    x = x || {}; var out = [], need = function (k, t, ok) { if (!(ok === undefined ? one(f[k]) : ok)) out.push({ k: k, t: t }); };
    need('name', 'full name'); need('agesex', 'age and sex');
    if (id === 'senior' || id === 'consultant' || id === 'endorse') {
      need('unit', 'ACIU 1 or 2', one((f.orders && f.orders.unit) || f.unit)); need('cc', 'chief complaint'); need('hpi', 'HPI', one(f.hpi) || one(f.brief)); need('mse', 'MSE findings'); need('si', 'SI', told(f, 'si')); need('hi', 'HI', told(f, 'hi'));
      if (id !== 'consultant') need('vs', 'vital signs');
      need('allergies', 'allergies'); need('medical', 'medical history'); need('substance', 'substance use and last intake'); need('pastPsych', 'past psychiatric history'); need('brought', 'who brought the patient'); need('dx', 'impression'); need('meds', 'medications');
      if (f.sex === 'F' && f.age >= 12 && f.age <= 55) need('pregnancy', 'pregnancy status or LMP');
      if (id === 'consultant') need('seniorTold', 'ACIU senior told first', f.seniorTold === 'Yes');
      if (id === 'endorse') { need('address', 'address'); need('edu', 'educational attainment'); need('religion', 'religion'); need('anamnesis', 'anamnesis'); need('family', 'family history'); }
    } else {
      if (id !== 'reassess') need('unit', 'unit'); need('dx', 'diagnosis');
      if (id !== 'msw') need('meds', 'current medications');
      if (id === 'reassess' || id === 'update') { need('mse', 'MSE findings', one(f.mse) || (id === 'reassess' && one(x.findings))); need('si', 'SI', told(f, 'si')); need('hi', 'HI', told(f, 'hi')); }
    }
    return out;
  }

  /* ---------- Reading a typed write-up (the aciu-admission-writeup skill's headings) ----------
     Returns { set: {fact: text}, left: [text that could not be placed] }. Nothing is guessed: an unknown line goes to left. */
  var HEADS = [
    [/^identifying data/i, 'id'], [/^(informants?|sources? of information)\b/i, 'informant'], [/^chief complaints?/i, 'cc'], [/^(history of present illness|HPI)\b/i, 'hpi'], [/^anamnesis/i, 'ana'],
    [/^past psychiatric history/i, 'pastPsych'], [/^past medical history/i, 'medical'], [/^family (medical|psychiatric|history)/i, 'family'], [/^substance (use|history)/i, 'substance'],
    [/^(vital signs|physical exam)/i, 'pe'], [/^(mental status( exam(ination)?)?|MSE)\b/i, 'mse'], [/^(assessment|(admitting |working |initial )?impression|(admitting |working )?diagnosis)\b/i, 'dx'], [/^goals\b/i, 'goals'],
    [/^(part \d|needs attention|draft\b|draft admitting orders|admitting orders|still missing|check before signing)/i, 'skip'], [/^admission history/i, 'none']
  ];
  var IDS = [[/^(full )?(patient('s)? )?name$/i, 'name'], [/^(hospital (number|no\.?)|MRN|HRN)$/i, 'mrn'], [/^age$/i, 'ageOnly'], [/^sex$/i, 'sexOnly'], [/^age\s*(\/|and)\s*sex$/i, 'agesex'], [/^address$/i, 'address'], [/^educational? ?(attainment)?$/i, 'edu'],
    [/^religion$/i, 'religion'], [/^(marital|civil) status$/i, 'marital'], [/^occupation$/i, 'occupation'], [/^(who )?brought (the patient|by|in by)/i, 'brought']];
  var ANA = [[/^(birth( and early childhood)?|infancy|early childhood)/i, 'anaInfancy'], [/^((middle and )?(late )?childhood)/i, 'anaChild'], [/^adolescence/i, 'anaAdol'], [/^adulthood/i, 'anaAdult'], [/^current (situation|living|psychosocial)/i, 'living']];
  function parseWriteup(text) {
    var set = {}, left = [], cur = 'none', sub = '';
    var blank = function (v) { return !v || /^\[?\s*(not stated|not asked|not documented|none stated|unclear)\s*\]?\.?$/i.test(v); };
    var add = function (k, v) { v = s(v); if (blank(v)) return; set[k] = set[k] ? set[k] + '\n' + v : v; };
    var pick = function (map, v) { for (var i = 0; i < map.length; i++) if (map[i][0].test(v)) return map[i][1]; return ''; };
    s(text).split(/\r?\n/).forEach(function (raw) {
      var ln = raw.replace(/^\s*(#+|[-•*]\s)\s*/, '').replace(/\*\*/g, '').replace(/^\s*\d{1,2}[.)]\s+/, '').trim(); if (!ln || /^[-=_]{3,}$/.test(ln) || /^```/.test(ln)) return;
      var colon = ln.indexOf(':'), label = s(colon < 0 ? ln : ln.slice(0, colon)), rest = colon < 0 ? '' : s(ln.slice(colon + 1)), key = label.length < 70 ? pick(HEADS, label) : '';
      // a heading stands alone on its line or is followed by a colon; "Family history of..." inside a paragraph is not one
      if (key && (colon >= 0 || (!/[.!?]$/.test(ln) && ln.split(/\s+/).length <= 9))) {
        var inner = (cur === 'medical' || cur === 'pe' || cur === 'mse') && key === cur;
        if (!inner) { cur = key; sub = ''; if (!rest) return; ln = rest; colon = -1; label = ''; }
      }
      if (cur === 'skip') return;
      if (cur === 'none') { left.push(ln); return; }
      if (cur === 'id') { var k = colon >= 0 ? pick(IDS, label) : ''; if (k) add(k, rest); else add('idsummary', ln); return; }
      if (cur === 'ana') { var a = colon >= 0 ? pick(ANA, label) : pick(ANA, ln.length < 60 ? ln : ''); if (a) { sub = a; if (rest) add(a, rest); } else if (sub) add(sub, ln); else if (!blank(ln)) left.push('Anamnesis: ' + ln); return; }
      if (cur === 'medical' && colon >= 0 && /^allerg/i.test(label)) { add('allergies', rest); return; }
      if (cur === 'cc') { add('cc', ln.replace(/^["“](.*)["”]$/, '$1')); return; }
      if (cur === 'dx') { add('dx', ln.replace(/^patient was assessed as (a )?case of\s*/i, '').replace(/\.$/, '')); return; }
      add(cur, ln);
    });
    if (!set.agesex && (set.ageOnly || set.sexOnly)) set.agesex = [set.ageOnly, set.sexOnly].filter(Boolean).join(' / ');
    delete set.ageOnly; delete set.sexOnly;
    return { set: set, left: left };
  }
  /* BP, HR, RR, Temp and O2 sat out of a line of vital signs */
  function vitalsIn(text) {
    var t = one(text), out = {}, g = function (k, re) { var m = t.match(re); if (m) out[k] = m[1]; };
    g('BP', /\bBP\s*:?\s*(\d{2,3}\s*\/\s*\d{2,3})/i); g('HR', /\b(?:HR|PR|CR)\s*:?\s*(\d{2,3})\b/); g('RR', /\bRR\s*:?\s*(\d{1,2})\b/); g('Temp', /\b(?:Temp(?:erature)?|T)\s*:?\s*(\d{2}(?:\.\d+)?)\b/); g('SpO₂', /\b(?:SpO₂|SpO2|O2 ?sat|O₂ ?sat)\w*\s*:?\s*(\d{2,3}\s*%?)/i);
    return out;
  }

  root.REFERRALS = { TARGETS: TARGETS, REASONS: REASONS, REASSESS: REASSESS, ORDERS: ORDERS, DEFAULT_DX: DEFAULT_DX, target: target, build: build, missing: missing, ordersText: ordersText, checks: checks, labHints: labHints, parseWriteup: parseWriteup, vitalsIn: vitalsIn };
  if (typeof module !== 'undefined') module.exports = root.REFERRALS;
})(typeof window !== 'undefined' ? window : globalThis);
