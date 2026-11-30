// DEV ONLY: "log in" with any email, no check. authAdapter() refuses it unless DEV_MODE=1 on localhost.
import { HttpError } from "../http.js";

export default {
  name: "dev",
  configured: () => true,
  async start({ body }) {
    const email = String(body.email || "").trim().toLowerCase();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) throw new HttpError(400, "email required");
    return { identity: { kind: "dev", subject: email } };
  },
  async callback() { throw new HttpError(400, "dev login has no callback"); },
};
