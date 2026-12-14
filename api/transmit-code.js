/* ---------------------------------------------------------------------------
   Transmit OSC student codes  ·  used by the hidden page /humansthatlisten.html

   The codes NEVER live in this repo (it is public). They sit in an Upstash
   Redis store connected to the Vercel project, one set per platform:
     transmit:codes:android   codes not handed out yet
     transmit:codes:ios
     transmit:given           every code already handed out (never re-added)
     transmit:log             "time · platform · code", newest first

   Each "take" pops one code atomically, so two students can never get the
   same one, and it is gone from the pool the moment it is shown.

   Environment variables (Vercel → Project → Settings → Environment Variables):
     KV_REST_API_URL / KV_REST_API_TOKEN   set automatically by the Upstash
       (or UPSTASH_REDIS_REST_URL / _TOKEN) integration
     STUDENT_PASS   the word you tell the class (optional; empty = no word)
     CODES_ADMIN    your own password for adding codes / seeing the count
--------------------------------------------------------------------------- */

const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const PLATFORMS = ['android', 'ios'];
const key = (p) => `transmit:codes:${p}`;

async function redis(...cmd) {
  const r = await fetch(URL_, {
    method: 'POST',
    headers: { Authorization: `Bearer ${TOKEN}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(cmd),
  });
  const j = await r.json();
  if (j.error) throw new Error(j.error);
  return j.result;
}

const same = (a, b) => typeof a === 'string' && typeof b === 'string' && a.trim().toLowerCase() === b.trim().toLowerCase();

async function counts() {
  const out = {};
  for (const p of PLATFORMS) out[p] = await redis('SCARD', key(p));
  out.given = await redis('SCARD', 'transmit:given');
  return out;
}

export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  if (!URL_ || !TOKEN) return res.status(500).json({ error: 'code store not connected yet' });

  const body = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  const { action, platform } = body;

  try {
    // ------------------------------------------------------------ student
    if (action === 'take') {
      const want = process.env.STUDENT_PASS || '';
      if (want && !same(body.pass, want)) return res.status(403).json({ error: 'wrong class word' });
      if (!PLATFORMS.includes(platform)) return res.status(400).json({ error: 'pick a phone' });
      const code = await redis('SPOP', key(platform));
      if (!code) return res.status(410).json({ error: 'no codes left · ask Denis' });
      await redis('SADD', 'transmit:given', code);
      await redis('LPUSH', 'transmit:log', `${new Date().toISOString()} · ${platform} · ${code}`);
      return res.status(200).json({ code, platform });
    }

    // ------------------------------------------------------------ admin
    const admin = process.env.CODES_ADMIN || '';
    if (!admin || body.admin !== admin) return res.status(403).json({ error: 'wrong admin password' });

    if (action === 'stats') {
      const log = await redis('LRANGE', 'transmit:log', 0, 49);
      return res.status(200).json({ counts: await counts(), log });
    }

    if (action === 'add') {
      if (!PLATFORMS.includes(platform)) return res.status(400).json({ error: 'pick a platform' });
      // Accept a pasted CSV: keep anything that looks like a code, drop the header.
      const raw = String(body.codes || '').split(/[\s,;]+/).map((s) => s.trim().toUpperCase());
      const codes = [...new Set(raw.filter((s) => /^[A-Z0-9-]{6,40}$/.test(s) && s !== 'PROMOTION' && s !== 'CODE'))];
      if (!codes.length) return res.status(400).json({ error: 'no codes found in that text' });
      const given = await redis('SMISMEMBER', 'transmit:given', ...codes);
      const fresh = codes.filter((_, i) => !given[i]);
      const added = fresh.length ? await redis('SADD', key(platform), ...fresh) : 0;
      return res.status(200).json({ found: codes.length, added, skipped_given: codes.length - fresh.length, counts: await counts() });
    }

    return res.status(400).json({ error: 'unknown action' });
  } catch (e) {
    return res.status(500).json({ error: 'code store error' });
  }
}
