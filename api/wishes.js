// Guest wishes wall — stores each wish as a small JSON file in Vercel Blob.
// GET    /api/wishes            -> list of wishes (newest first)
// POST   /api/wishes {name,message}
// DELETE /api/wishes?id=wishes/... with header x-admin-key (family only)
import { put, list, del } from "@vercel/blob";

const clean = (s, n) =>
  String(s ?? "").replace(/[\u0000-\u001f\u007f<>]/g, " ").replace(/\s+/g, " ").trim().slice(0, n);

async function readAll() {
  const blobs = [];
  let cursor;
  do {
    const r = await list({ prefix: "wishes/", limit: 1000, cursor });
    blobs.push(...r.blobs);
    cursor = r.hasMore ? r.cursor : undefined;
  } while (cursor && blobs.length < 3000);
  const items = await Promise.all(blobs.map(async (b) => {
    try {
      const j = await (await fetch(b.url)).json();
      return { id: b.pathname, name: j.name, message: j.message, at: j.at };
    } catch { return null; }
  }));
  return items.filter(Boolean).sort((a, b) => b.at - a.at);
}

export default async function handler(req, res) {
  try {
    if (req.method === "GET") {
      res.setHeader("Cache-Control", "public, s-maxage=15, stale-while-revalidate=60");
      return res.status(200).json(await readAll());
    }
    if (req.method === "POST") {
      let body = req.body || {};
      if (typeof body === "string") { try { body = JSON.parse(body); } catch { body = {}; } }
      if (body.website) return res.status(200).json({ ok: true });          // spam trap
      const name = clean(body.name, 50), message = clean(body.message, 400);
      if (name.length < 2 || message.length < 2)
        return res.status(400).json({ error: "Please write your name and a message." });
      const at = Date.now();
      const blob = await put(`wishes/${at}.json`, JSON.stringify({ name, message, at }), {
        access: "public", contentType: "application/json", addRandomSuffix: true,
      });
      return res.status(201).json({ ok: true, wish: { id: blob.pathname, name, message, at } });
    }
    if (req.method === "DELETE") {
      const key = req.headers["x-admin-key"];
      if (!process.env.WISHES_ADMIN_KEY || key !== process.env.WISHES_ADMIN_KEY)
        return res.status(403).json({ error: "Not allowed" });
      const id = String(req.query.id || "");
      if (!/^wishes\/[\w.-]+$/.test(id)) return res.status(400).json({ error: "Bad id" });
      const r = await list({ prefix: id, limit: 1 });
      if (r.blobs[0]) await del(r.blobs[0].url);
      return res.status(200).json({ ok: true });
    }
    res.setHeader("Allow", "GET, POST, DELETE");
    return res.status(405).json({ error: "Method not allowed" });
  } catch (e) {
    console.error(e);
    return res.status(500).json({ error: "Something went wrong. Please try again." });
  }
}
