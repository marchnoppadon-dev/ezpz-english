import { db } from "./http.js";
// Sign-up profile choices (the page shows the Thai labels; the API stores the keys).
export const GOALS = { toeic: "สอบ TOEIC", uni: "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", gov: "สอบราชการ / ก.พ.", kru: "สอบครูผู้ช่วย",
  abroad: "เรียนต่อต่างประเทศ", job: "สมัครงาน", speak: "พูดให้คล่อง", basics: "ปูพื้นฐานใหม่" };
export const LEVELS = { beginner: "เริ่มจากศูนย์", basic: "พื้นฐาน", middle: "กลางๆ", good: "ค่อนข้างดี" };
export const HEARD = { google: "Google", facebook: "Facebook", tiktok: "TikTok", line: "LINE", friend: "เพื่อนแนะนำ", other: "อื่นๆ" };

// null when the user has not filled it (or before the table exists)
export async function getProfile(env, userId) {
  return db(env).prepare("SELECT goal, level, exam_month, heard_from, marketing_consent, updated_at FROM profiles WHERE user_id = ?").bind(userId).first()
    .catch(() => null);
}
