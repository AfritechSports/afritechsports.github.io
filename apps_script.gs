// Afritech Sports website: saves each "Tell us who you are" answer to the private visitors Sheet.
// Update: in the Sheet, Extensions > Apps Script, replace everything with this file, Save,
// then Deploy > Manage deployments > pencil > Version: New version > Deploy. The web address stays the same.
// (A "New deployment" would give a new address, and the website would keep posting to the old one.)
var SHEET_ID = '1PmBSBd0Iu6Yo_VGSMUAgmdWXvTyjm6NTXUlBCRC-Qxs';
var FIELDS = ['type', 'team', 'level', 'country', 'city', 'org', 'topic', 'page', 'lang', 'src', 'consent', 'name', 'contact'];

function clean_(v) {
  v = String(v || '').slice(0, 200);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.consent !== 'yes') return ContentService.createTextOutput('no consent');
  if (p.club !== undefined) p.org = p.club;  // the website's `org` also carries the name and contact, for the older script
  var row = [new Date()];
  for (var i = 0; i < FIELDS.length; i++) row.push(clean_(p[FIELDS[i]]));
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sheet = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
    if (!sheet.getRange(1, 13).getValue()) sheet.getRange(1, 13, 1, 2).setValues([['Name', 'Email or WhatsApp']]);
    sheet.appendRow(row);
  }
  finally { lock.releaseLock(); }
  return ContentService.createTextOutput('ok');
}
