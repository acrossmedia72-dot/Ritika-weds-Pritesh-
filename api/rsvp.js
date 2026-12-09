// RSVP backend
// POST /api/rsvp  {name, guests, attending, arrival, departure, days, message, photo(dataURL), website}
//   -> saves the Aadhaar photo (random, unlisted path) + the RSVP details, returns {ok, photoUrl}
// GET  /api/rsvp  with header x-admin-key -> all RSVPs (family only)
import { put, list } from "@vercel/blob";
import { randomBytes } from "node:crypto";

const clean = (s, n) =>
  String(s ?? "").replace(/[\u0000-\u001f\u007f<>]/g, " ").replace(/\s+/g, " ").trim().slice(0, n);
const MAX_PHOTO = 3.5 * 1024 * 1024;

export default async function handler(req, res) {
  try {
    if (req.method === "POST") {
      let b = req.body || {};
      if (typeof b === "string") { try { b = JSON.parse(b); } catch { b = {}; } }
      if (b.website) return res.status(200).json({ ok: true });            // spam trap
      const r = {
        name: clean(b.name, 80),
        guests: Math.max(1, Math.min(50, parseInt(b.guests, 10) || 1)),
        attending: b.attending === "yes" ? "yes" : "no",
        arrival: clean(b.arrival, 60),
        departure: clean(b.departure, 60),
        days: clean(b.days, 160),
        message: clean(b.message, 600),
        at: Date.now(),
      };
      if (r.name.length < 2) return res.status(400).json({ error: "Please write the guest name." });

      const id = randomBytes(16).toString("hex");
      if (r.attending === "yes") {
        const m = /^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+/=]+)$/.exec(String(b.photo || ""));
        if (!m) return res.status(400).json({ error: "Please upload a photo of the Aadhaar card." });
        const buf = Buffer.from(m[2], "base64");
        if (buf.length > MAX_PHOTO) return res.status(413).json({ error: "The photo is too large. Please choose a smaller one." });
        const ext = m[1].split("/")[1].replace("jpeg", "jpg");
        const slug = r.name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40) || "guest";
        const photo = await put(`aadhaar/${id}/${slug}.${ext}`, buf, {
          access: "public", contentType: m[1], addRandomSuffix: true,
        });
        r.photoUrl = photo.url;
      }
      await put(`rsvps/${r.at}-${id}.json`, JSON.stringify(r), {
        access: "public", contentType: "application/json", addRandomSuffix: true,
      });
      return res.status(201).json({ ok: true, photoUrl: r.photoUrl || "" });
    }

    if (req.method === "GET") {
      const key = req.headers["x-admin-key"];
      if (!process.env.WISHES_ADMIN_KEY || key !== process.env.WISHES_ADMIN_KEY)
        return res.status(403).json({ error: "Not allowed" });
      const blobs = [];
      let cursor;
      do {
        const l = await list({ prefix: "rsvps/", limit: 1000, cursor });
        blobs.push(...l.blobs);
        cursor = l.hasMore ? l.cursor : undefined;
      } while (cursor);
      const items = await Promise.all(blobs.map(async (x) => {
        try { return await (await fetch(x.url, { cache: "no-store" })).json(); } catch { return null; }
      }));
      res.setHeader("Cache-Control", "no-store");
      return res.status(200).json(items.filter(Boolean).sort((a, b) => b.at - a.at));
    }

    res.setHeader("Allow", "GET, POST");
    return res.status(405).json({ error: "Method not allowed" });
  } catch (e) {
    console.error(e);
    return res.status(500).json({ error: "Something went wrong. Please try again." });
  }
}
