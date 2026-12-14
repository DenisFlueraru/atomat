<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Transmit OSC · student code — ATOMAT LAB</title>
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="/media/favicon.png">
__FONTS__
<link rel="stylesheet" href="/assets/shop.css">
<style>
body { background: var(--paper); }
.wrap { max-width: 520px; margin: 0 auto; padding: 48px var(--pad) 64px; display: grid; gap: 26px; }
h1 { font-size: 40px; line-height: 1; }
.mono { font-family: var(--mono); font-size: 12px; letter-spacing: .08em; text-transform: uppercase; color: var(--ink-60); }
label { display: grid; gap: 6px; }
input, textarea, select {
  font: 18px/1.3 var(--sans); color: var(--ink); background: #fff; border: 1px solid var(--ink-40);
  border-radius: 4px; padding: 11px 12px; width: 100%; min-width: 0;
}
textarea { font: 13px/1.4 var(--mono); min-height: 140px; resize: vertical; }
input:focus, textarea:focus, select:focus { outline: 2px solid var(--acc); outline-offset: 0; border-color: var(--ink); }
.pick { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.btn {
  font-family: var(--mono); font-size: 13px; letter-spacing: .08em; text-transform: uppercase;
  border: var(--line); border-radius: 999px; padding: 14px 18px; background: none; color: var(--ink); cursor: pointer;
}
.btn:hover, .btn.on { background: var(--ink); color: var(--paper); }
.btn.go { background: var(--acc); border-color: var(--acc); color: #fff; }
.btn:disabled { opacity: .4; cursor: default; }
.code {
  font: 500 26px/1.2 var(--mono); letter-spacing: .06em; word-break: break-all;
  background: #fff; border: var(--line); border-radius: 6px; padding: 18px; text-align: center;
}
.steps { margin: 0; padding-left: 20px; display: grid; gap: 6px; }
.err { color: var(--acc); font-family: var(--mono); font-size: 13px; min-height: 1em; }
.hide { display: none !important; }
.log { font: 12px/1.5 var(--mono); white-space: pre-wrap; color: var(--ink-60); }
hr { border: 0; border-top: var(--line); width: 100%; margin: 8px 0; }
</style>
</head>
<body>
<main class="wrap">
  <div>
    <p class="mono">atomat lab · transmit osc</p>
    <h1>Your free unlock code</h1>
  </div>

  <!-- ---------------------------------------------------------- student -->
  <section id="ask" class="wrap" style="padding:0">
    <div class="pick" role="group" aria-label="Your phone">
      <button class="btn" data-p="android">Android</button>
      <button class="btn" data-p="ios">iPhone</button>
    </div>
    <label><span class="mono">Class word</span>
      <input id="pass" autocomplete="off" autocapitalize="none" spellcheck="false">
    </label>
    <button class="btn go" id="take" disabled>Get my code</button>
    <p class="err" id="err"></p>
  </section>

  <section id="got" class="wrap hide" style="padding:0">
    <p class="mono">Your code · one use only · keep it</p>
    <div class="code" id="code"></div>
    <button class="btn" id="copy">Copy code</button>
    <a class="btn go" id="redeem" href="#" style="text-align:center">Redeem in Play Store</a>
    <ol class="steps" id="howto"></ol>
  </section>

  <!-- ---------------------------------------------------------- admin (#admin) -->
  <section id="admin" class="wrap hide" style="padding:0">
    <hr>
    <p class="mono">Admin</p>
    <label><span class="mono">Admin password</span><input id="apass" type="password"></label>
    <button class="btn" id="stats">Show what's left</button>
    <label><span class="mono">Add codes for</span>
      <select id="aplat"><option value="android">Android (Play promo codes)</option><option value="ios">iPhone (Apple offer codes)</option></select>
    </label>
    <label><span class="mono">Paste the CSV, or choose the file</span>
      <textarea id="acodes" placeholder="Promotion code&#10;JZHPEX89QNWVSEDUZ0VRG8M&#10;…"></textarea>
    </label>
    <input type="file" id="afile" accept=".csv,.txt">
    <button class="btn go" id="add">Add codes</button>
    <p class="err" id="aerr"></p>
    <div class="log" id="aout"></div>
  </section>
</main>

<script>
const $ = (id) => document.getElementById(id);
const KEEP = 'transmit-student-code';
let platform = null;

async function api(body) {
  const r = await fetch('/api/transmit-code', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
  });
  const j = await r.json().catch(() => ({ error: 'server not reachable' }));
  if (!r.ok) throw new Error(j.error || 'something went wrong');
  return j;
}

function show(code, p) {
  $('ask').classList.add('hide');
  $('got').classList.remove('hide');
  $('code').textContent = code;
  const a = $('redeem');
  if (p === 'android') {
    a.href = 'https://play.google.com/redeem?code=' + encodeURIComponent(code);
    a.textContent = 'Redeem in Play Store';
    $('howto').innerHTML =
      '<li>Tap <b>Redeem in Play Store</b> (or Play Store → profile → Payments &amp; subscriptions → Redeem code).</li>' +
      '<li>Install Transmit OSC if you haven\'t.</li>' +
      '<li>Open the app (close and reopen it if it was already open). It unlocks by itself.</li>';
  } else {
    a.classList.add('hide');
    $('howto').innerHTML =
      '<li>Copy the code.</li>' +
      '<li>App Store → your profile picture → <b>Redeem Gift Card or Code</b> → enter it manually.</li>' +
      '<li>Open Transmit OSC. If it is still locked, tap <b>restore</b> on the unlock screen.</li>';
  }
}

// A student who comes back sees the same code instead of taking another.
const kept = JSON.parse(localStorage.getItem(KEEP) || 'null');
if (kept) show(kept.code, kept.platform);

document.querySelectorAll('[data-p]').forEach((b) => b.onclick = () => {
  platform = b.dataset.p;
  document.querySelectorAll('[data-p]').forEach((x) => x.classList.toggle('on', x === b));
  $('take').disabled = false;
});

$('take').onclick = async () => {
  $('err').textContent = '';
  $('take').disabled = true;
  try {
    const j = await api({ action: 'take', platform, pass: $('pass').value });
    localStorage.setItem(KEEP, JSON.stringify(j));
    show(j.code, j.platform);
  } catch (e) {
    $('err').textContent = e.message;
    $('take').disabled = false;
  }
};

$('copy').onclick = async () => {
  try { await navigator.clipboard.writeText($('code').textContent); $('copy').textContent = 'Copied'; }
  catch { $('copy').textContent = 'Select and copy it'; }
};

// ---------------------------------------------------------------- admin
if (location.hash === '#admin') $('admin').classList.remove('hide');

function report(j) {
  const c = j.counts;
  let t = `left · android ${c.android} · iphone ${c.ios} · handed out ${c.given}`;
  if (j.added !== undefined) t = `found ${j.found} · added ${j.added} · already handed out ${j.skipped_given}\n` + t;
  if (j.log && j.log.length) t += '\n\nlast handed out\n' + j.log.join('\n');
  $('aout').textContent = t;
}
$('stats').onclick = async () => {
  $('aerr').textContent = '';
  try { report(await api({ action: 'stats', admin: $('apass').value })); } catch (e) { $('aerr').textContent = e.message; }
};
$('afile').onchange = async () => { const f = $('afile').files[0]; if (f) $('acodes').value = await f.text(); };
$('add').onclick = async () => {
  $('aerr').textContent = '';
  try {
    report(await api({ action: 'add', admin: $('apass').value, platform: $('aplat').value, codes: $('acodes').value }));
    $('acodes').value = '';
  } catch (e) { $('aerr').textContent = e.message; }
};
</script>
</body>
</html>
