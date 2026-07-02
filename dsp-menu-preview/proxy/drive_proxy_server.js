// Google Drive CORS proxy — plain Node.js server
//
// Run it locally:
//   1. Install Node.js 18 or newer if you don't have it (node -v to check).
//   2. In a terminal, cd into the folder with this file and package.json.
//   3. Run: npm install (there are no dependencies, this just sets things up)
//   4. Run: npm start
//   5. It listens on http://localhost:8787 — paste that into the app's Proxy URL field.
//
// Deploy it to Render instead:
//   1. Push this file and package.json to a new GitHub repo.
//   2. In Render, create a new Web Service from that repo.
//   3. Build command: (leave blank or "npm install")   Start command: npm start
//   4. Render assigns the PORT env var automatically — this script already reads it.
//   5. Paste the Render URL (https://<your-service>.onrender.com) into the app's Proxy URL field.
//
// This only proxies Google Drive URLs (drive.google.com / docs.google.com /
// drive.usercontent.google.com) — anything else gets a 403, so it can't be
// used as a general-purpose open proxy.
//
// The Drive file must be shared as "Anyone with the link" (Viewer). Files
// restricted to specific accounts require real Drive API auth, which this
// proxy does not do.

const http = require("http");

const ALLOWED_ORIGIN = "*";
const ALLOWED_HOSTS = ["drive.google.com", "docs.google.com", "drive.usercontent.google.com"];
const PORT = process.env.PORT || 8787;

function corsHeaders(extra) {
  return Object.assign({
    "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
    "Access-Control-Allow-Methods": "GET, OPTIONS",
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Max-Age": "86400"
  }, extra || {});
}

function extractDriveFileId(u) {
  const m = u.pathname.match(/\/file\/d\/([^/]+)/);
  if (m) return m[1];
  const idParam = u.searchParams.get("id");
  if (idParam) return idParam;
  return null;
}

const server = http.createServer(async (req, res) => {
  const reqUrl = new URL(req.url, "http://localhost");

  if (req.method === "OPTIONS") {
    res.writeHead(204, corsHeaders());
    res.end();
    return;
  }

  const target = reqUrl.searchParams.get("url");
  if (!target) {
    res.writeHead(400, corsHeaders());
    res.end("Missing ?url= parameter");
    return;
  }

  let targetUrl;
  try {
    targetUrl = new URL(target);
  } catch (e) {
    res.writeHead(400, corsHeaders());
    res.end("Invalid url parameter");
    return;
  }

  if (ALLOWED_HOSTS.indexOf(targetUrl.hostname) === -1) {
    res.writeHead(403, corsHeaders());
    res.end("This proxy only allows Google Drive URLs");
    return;
  }

  const fileId = extractDriveFileId(targetUrl);
  const fetchUrl = fileId
    ? "https://drive.usercontent.google.com/download?id=" + fileId + "&export=download&confirm=t"
    : target;

  try {
    const upstream = await fetch(fetchUrl, { redirect: "follow" });
    const buf = Buffer.from(await upstream.arrayBuffer());
    res.writeHead(upstream.status, corsHeaders({
      "Content-Type": upstream.headers.get("content-type") || "application/octet-stream",
      "Cache-Control": "no-store"
    }));
    res.end(buf);
  } catch (e) {
    res.writeHead(502, corsHeaders());
    res.end("Upstream fetch failed: " + e.message);
  }
});

server.listen(PORT, () => {
  console.log("Drive proxy listening on http://localhost:" + PORT);
});
