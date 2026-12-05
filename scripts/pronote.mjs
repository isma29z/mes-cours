// Récupère les devoirs et l'emploi du temps Pronote (bibliothèque pawnote) et écrit pronote.json.
// Le jeton de connexion est stocké chiffré dans pronote-state.enc (clé : secret GitHub PRONOTE_KEY).
import * as pronote from "pawnote";
import crypto from "node:crypto";
import fs from "node:fs";

const KEY = process.env.PRONOTE_KEY;
if (!KEY) { console.error("Secret PRONOTE_KEY manquant."); process.exit(1); }
const STATE = "pronote-state.enc";
const key = crypto.scryptSync(KEY, "mes-cours-pronote", 32);
const enc = (obj) => { const iv = crypto.randomBytes(12); const c = crypto.createCipheriv("aes-256-gcm", key, iv);
  const d = Buffer.concat([c.update(JSON.stringify(obj), "utf8"), c.final()]); return Buffer.concat([iv, c.getAuthTag(), d]).toString("base64"); };
const dec = (b64) => { const b = Buffer.from(b64, "base64"); const d = crypto.createDecipheriv("aes-256-gcm", key, b.subarray(0, 12));
  d.setAuthTag(b.subarray(12, 28)); return JSON.parse(Buffer.concat([d.update(b.subarray(28)), d.final()]).toString("utf8")); };

const session = pronote.createSessionHandle();
let refresh;
const QR = (process.env.PRONOTE_QR || "").trim(), PIN = (process.env.PRONOTE_PIN || "").trim();
if (QR) {
  // Première connexion : QR code généré depuis Pronote (version PC) + code à 4 chiffres choisi.
  const qr = JSON.parse(QR);
  if (!/^\d{4}$/.test(PIN)) { console.error("Le code PIN doit faire exactement 4 chiffres."); process.exit(1); }
  try { const d = crypto.createDecipheriv("aes-128-cbc", crypto.createHash("md5").update(PIN).digest(), Buffer.alloc(16));
    Buffer.concat([d.update(Buffer.from(qr.login, "hex")), d.final()]); console.log("Code PIN cohérent avec le QR code.");
  } catch { console.error("Le code PIN ne correspond pas à ce QR code : refais un QR code et tape exactement le même code."); process.exit(1); }
  const deviceUUID = crypto.randomUUID();
  refresh = await pronote.loginQrCode(session, { deviceUUID, pin: PIN, qr });
  refresh = { ...refresh, deviceUUID };
  console.log("Connexion par QR code réussie.");
} else {
  if (!fs.existsSync(STATE)) { console.error("Pas encore de connexion : lance le workflow à la main avec le QR code et le code PIN."); process.exit(1); }
  const st = dec(fs.readFileSync(STATE, "utf8"));
  const r = await pronote.loginToken(session, { url: st.url, kind: st.kind, username: st.username, token: st.token, deviceUUID: st.deviceUUID, navigatorIdentifier: st.navigatorIdentifier });
  refresh = { ...r, deviceUUID: st.deviceUUID };
}
// Le jeton change à chaque connexion : on garde le nouveau.
fs.writeFileSync(STATE, enc({ url: refresh.url, kind: refresh.kind, username: refresh.username, token: refresh.token, deviceUUID: refresh.deviceUUID, navigatorIdentifier: refresh.navigatorIdentifier }));

const day = 86400000, now = new Date();
const monday = new Date(now); monday.setHours(0, 0, 0, 0); monday.setDate(monday.getDate() - ((monday.getDay() + 6) % 7));
const text = (h) => String(h || "").replace(/<br\s*\/?>/gi, "\n").replace(/<\/(p|div|li)>/gi, "\n").replace(/<[^>]+>/g, "")
  .replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/\n{3,}/g, "\n\n").trim();

const hw = await pronote.assignmentsFromIntervals(session, new Date(now.getTime() - 7 * day), new Date(now.getTime() + 35 * day));
const devoirs = hw.map((a) => ({ id: a.id, matiere: a.subject?.name || "", texte: text(a.description), pour: a.deadline.toISOString(), couleur: a.backgroundColor || "", pj: (a.attachments || []).map((p) => p.name).filter(Boolean) }))
  .sort((x, y) => x.pour.localeCompare(y.pour));

const tt = await pronote.timetableFromIntervals(session, monday, new Date(monday.getTime() + 14 * day));
pronote.parseTimetable(session, tt, { withCanceledClasses: true, withPlannedClasses: true, withSuperposedCanceledClasses: false });
const cours = tt.classes.filter((c) => c.is === "lesson").map((c) => ({ matiere: c.subject?.name || "", debut: c.startDate.toISOString(), fin: c.endDate.toISOString(),
  prof: (c.teacherNames || []).join(", "), salle: (c.classrooms || []).join(", "), groupe: (c.groupNames || []).join(", "), annule: !!c.canceled, statut: c.status || "", controle: !!c.test, couleur: c.backgroundColor || "" }))
  .sort((x, y) => x.debut.localeCompare(y.debut));

const data = { devoirs, cours };
const old = fs.existsSync("pronote.json") ? JSON.parse(fs.readFileSync("pronote.json", "utf8")) : null;
if (old && JSON.stringify({ devoirs: old.devoirs, cours: old.cours }) === JSON.stringify(data)) { console.log("Rien de nouveau sur Pronote."); }
else { fs.writeFileSync("pronote.json", JSON.stringify({ maj: now.toISOString(), ...data })); console.log(`pronote.json : ${devoirs.length} devoirs, ${cours.length} cours.`); }
