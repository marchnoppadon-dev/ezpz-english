// Email magic link (STUB until a mail-sending service is chosen).
// Flow: start() stores SHA-256(token) + email for 15 minutes and mails a link /api/auth/callback?provider=email&token=...;
// callback() uses the token once. Only the email address is stored (PDPA: minimum data).
// Needs: MAIL_FROM (e.g. "EZPZ English <login@ezpzenglish.xyz>") + a sender. sendMail() below has an example for Resend
// (RESEND_API_KEY); swap it for the chosen service. UNTESTED against a real service.
import { HttpError, NotConfigured, db, now } from "../http.js";
import { randomHex, sha256hex } from "../crypto.js";

const TTL = 15 * 60;

async function sendMail(env, to, subject, text) {
  if (!env.MAIL_FROM || !env.RESEND_API_KEY) throw new NotConfigured("email sending (MAIL_FROM + RESEND_API_KEY)");
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({ from: env.MAIL_FROM, to: [to], subject, text }),
  });
  if (!r.ok) throw new HttpError(502, "mail send failed");
}

export default {
  name: "email",
  configured: (env) => !!(env.MAIL_FROM && env.RESEND_API_KEY),
  async start({ env, body, callbackUrl }) {
    const email = String(body.email || "").trim().toLowerCase();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 254) throw new HttpError(400, "email required");
    const token = randomHex(32);
    await db(env).prepare("DELETE FROM login_tokens WHERE expires_at < ?").bind(now()).run();
    await db(env).prepare("INSERT INTO login_tokens (token_hash, email, expires_at) VALUES (?, ?, ?)")
      .bind(await sha256hex(token), email, now() + TTL).run();
    const link = `${callbackUrl}&token=${token}`;
    await sendMail(env, email, "ลิงก์เข้าสู่ระบบ EZPZ English",
      `กดลิงก์นี้เพื่อเข้าสู่ระบบ EZPZ English (ใช้ได้ 15 นาที ครั้งเดียว)\n\n${link}\n\nถ้าคุณไม่ได้ขอ ไม่ต้องทำอะไร`);
    return { sent: true };
  },
  async callback({ env, url }) {
    const token = url.searchParams.get("token") || "";
    if (!/^[0-9a-f]{64}$/.test(token)) throw new HttpError(400, "bad token");
    const h = await sha256hex(token);
    const row = await db(env).prepare("SELECT email, expires_at FROM login_tokens WHERE token_hash = ?").bind(h).first();
    await db(env).prepare("DELETE FROM login_tokens WHERE token_hash = ?").bind(h).run();
    if (!row || row.expires_at < now()) throw new HttpError(400, "link expired");
    return { kind: "email", subject: row.email };
  },
};
