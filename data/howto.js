/* How to Use tour for PsychInterview: topics and steps. The written guide stays in guide.js; this only adds "Show me" on the real screens.
   Engine: js/tour.js (same file in every app, never fork it). Rules: app-howto-tour skill.
   Steps at #/r/tour use a made-up patient that exists only while the tour runs (PI_TOUR in index.html). No step opens a real record,
   and no step lets a button be pressed. */
window.HOWTO = {
  app: 'PsychInterview',
  prefix: 'psyCaseApp.',
  before: function () { return window.PI_TOUR ? window.PI_TOUR.begin() : null; },
  after: function (held) { if (window.PI_TOUR) window.PI_TOUR.end(held); },
  shared: [],
  quick: ['start', 'case', 'export', 'records', 'safe', 'comfort'],
  topics: [
    {
      id: 'start', title: 'Start a document', summary: 'Cases, notes, prescriptions and certificates',
      body: ['Home has a tile for each kind of document. Notes, summaries and certificates start from the patient’s earlier records, so the name, diagnosis and medicines carry over.', { note: 'Check everything that was carried over before you export it.' }],
      tour: [
        { quick: true, home: true, target: '#new', title: 'Start a new case', text: 'This is the full initial interview and MSE, in the order of the hospital’s case protocol.' },
        { quick: true, home: true, target: '#newpn', title: 'Follow-ups start here', text: 'A progress note can start from the case, so you don’t type the same details again. The other tiles work the same way.' },
        { home: true, target: '#newop', title: 'OPD notes', text: 'For initial consults and follow-ups. You can type the note or scan a chart page.' },
        { home: true, target: '#newrx', title: 'Prescriptions', text: 'Makes an A5 PDF. You confirm each carried-over medicine before it can be exported.' }
      ]
    },
    {
      id: 'case', title: 'Write a case', summary: 'Shown on a made-up patient',
      body: ['Go through the sections in any order. Every field is optional, and your typing is saved on this device as you go.', 'The dots beside each section show what is empty, partly filled or complete. **What’s still blank** lists what is left.'],
      tour: [
        { quick: true, at: '#/r/tour', target: ['#menu', { sel: ['#rail [data-sec="4"]', '#rail'], title: 'Jump to any section', text: 'Tap a section to open it. The dot beside it shows whether it is empty, partly filled or complete.' }], title: 'Jump to any section', text: 'Sections opens the full list, from identifying data to the MSE and discussion. This patient is made up.' },
        { at: '#/r/tour', target: ['#blanks', '#menu'], title: 'See what is missing', text: 'In the section list, What’s still blank shows the fields you have not filled in.' },
        { at: '#/r/tour', target: '#title', title: 'The patient’s other documents', text: 'Tap the name to move to another document of the same patient, or to add a progress note.', optional: true }
      ]
    },
    {
      id: 'aciu', title: 'Admit to the ACIU and refer', summary: 'Orders, reminders and Viber messages',
      body: [
        'An **ACIU admission** is the case form with two more sections: the ACIU details (C) and draft admitting orders (28B).',
        { steps: ['Tap **ACIU admission** on Home, then type, or paste a write-up from Claude.', 'Check the orders and the reminders under them.', 'Tap **Refer**, choose who it is for, and check what is still missing.', 'Tap **Copy** and paste the message into Viber.'] },
        { note: 'Referral messages use the patient’s full name. The app never sends a message and never suggests a dose.' }
      ],
      tour: [
        { home: true, target: '#newac', title: 'Admit to the ACIU', text: 'Opens the case form with the ACIU details, draft orders and referral messages added.' },
        { home: true, target: '#newrf', title: 'Write a referral', text: 'Writes a message for a senior, consultant or unit from a saved record. You copy it into Viber yourself.' }
      ]
    },
    {
      id: 'export', title: 'Export a file or slides', summary: 'Word file and case presentation',
      body: ['**Export** makes a Word file. You choose how the patient’s name is shown: full name, initials or “Patient A”.', '**Slides** builds a case presentation from the same record.', { note: 'Initials and “Patient A” replace only the patient’s name and MRN. Names of relatives, schools or employers that you typed into the text stay, so read the file before sharing it.' }],
      tour: [
        { quick: true, at: '#/r/tour', target: '#export', title: 'Make the Word file', text: 'Choose full name, initials or “Patient A” first. Then read the file before you share it.' },
        { quick: true, at: '#/r/tour', target: '#pres', title: 'Make the slides', text: 'Builds a case presentation from this record, in the design you choose.' }
      ]
    },
    {
      id: 'records', title: 'Find a record', summary: 'Search, or continue where you stopped',
      body: ['The **Continue** card on Home reopens the last record you worked on. **Records** lists everything saved on this device, by patient or as one list.', 'You can also continue a case from a Word file this app made: tap the **folder** button in the top bar.'],
      tour: [
        { quick: true, home: true, target: '#search-btn', title: 'Find a patient', text: 'Search by name, MRN or type of document.' },
        { home: true, target: ['.tabbar [data-go="records"]', '.navlinks [data-go="records"]'], title: 'All your records', text: 'Everything saved on this device is listed here.' },
        { home: true, target: '#imp', title: 'Continue from a Word file', text: 'Opens a Word file this app exported, ready to edit again.' }
      ]
    },
    {
      id: 'safe', title: 'Keep records safe', summary: 'Backup and passcode lock',
      body: [
        'Records are saved **only on this device**. Clearing the browser data or deleting the app icon can erase them.',
        { steps: ['Open **Records** and scroll to **Backup**.', 'Tap **Save a backup file** and set a password.', 'Keep the file in your hospital’s approved storage.'] },
        'A forgotten backup password cannot be recovered. **Passcode lock**, just below Backup, keeps a casual look out on a shared device. It does not encrypt the records.'
      ],
      tour: [
        { quick: true, at: '#/records', target: '#bkCard', title: 'Keep a backup', text: 'Records are saved only on this device. Save a backup file with a password, and keep it in approved storage.' },
        { at: '#/records', target: '#lockCard', title: 'Add a passcode', text: 'Useful on a shared iPad or laptop. It locks the screen but does not encrypt the records.', optional: true }
      ]
    },
    {
      id: 'comfort', title: 'Text size and help', summary: 'Aa, this guide and the sample patients',
      body: ['Tap **Aa** for text size and the light or dark theme.', 'The **?** in the top bar opens this guide. It has two made-up patients you can practise on.'],
      tour: [
        { quick: true, home: true, target: '#aa', title: 'Make it easy to read', text: 'Text size and the light or dark theme are here.' },
        { quick: true, home: true, target: '#guide', title: 'Help is always here', text: 'Open the full guide, this tour, and two sample patients to practise on.' }
      ]
    }
  ]
};
