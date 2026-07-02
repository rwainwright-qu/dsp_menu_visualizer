// Google Drive CORS proxy — Cloudflare Worker
//
// Deploy this yourself (Cloudflare's free plan is enough):
//   1. Go to https://workers.cloudflare.com and sign in (or create a free account).
//   2. Create a new Worker ("Create application" -> "Create Worker").
//   3. Delete the placeholder code and paste this entire file in its place.
//   4. Click Deploy. You'll get a URL like https://<name>.<subdomain>.workers.dev
//   5. Paste that URL into the "Proxy URL" field in the DSP menu preview app.
//
// This only proxies Google Drive URLs (drive.google.com / docs.google.com /
// drive.usercontent.google.com) — it will refuse anything else, so it can't be
// used as a general-purpose open proxy.
//
// The Drive file must be shared as "Anyone with the link" (Viewer). Files
// restricted to specific accounts require real Drive API auth, which this
// proxy does not do.

const ALLOWED_ORIGIN = "*";
const ALLOWED_HOSTS = ["drive.google.com", "docs.google.com", "drive.usercontent.google.com"];

function corsHeaders(extra) {
  return Object.assign({
    "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
    "Access-Control-Allow-Methods": "GET, OPTIONS",
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Max-Age": "86400"
  }, extra || {});
}

function extractDriveFileId(u) {
  var m = u.pathname.match(/\/file\/d\/([^/]+)/);
  if (m) return m[1];
  var idParam = u.searchParams.get("id");
  if (idParam) return idParam;
  return null;
}

async function handleRequest(request) {
  if (request.method === "OPTIONS") {
    return new Response(null, { headers: corsHeaders() });
  }

  const reqUrl = new URL(request.url);
  const target = reqUrl.searchParams.get("url");
  if (!target) {
    return new Response("Missing ?url= parameter", { status: 400, headers: corsHeaders() });
  }

  let targetUrl;
  try {
    targetUrl = new URL(target);
  } catch (e) {
    return new Response("Invalid url parameter", { status: 400, headers: corsHeaders() });
  }

  if (ALLOWED_HOSTS.indexOf(targetUrl.hostname) === -1) {
    return new Response("This proxy only allows Google Drive URLs", { status: 403, headers: corsHeaders() });
  }

  const fileId = extractDriveFileId(targetUrl);
  const fetchUrl = fileId
    ? "https://drive.usercontent.google.com/download?id=" + fileId + "&export=download&confirm=t"
    : target;

  const upstream = await fetch(fetchUrl, { redirect: "follow" });
  const body = await upstream.arrayBuffer();

  return new Response(body, {
    status: upstream.status,
    headers: corsHeaders({
      "Content-Type": upstream.headers.get("Content-Type") || "application/octet-stream",
      "Cache-Control": "no-store"
    })
  });
}

export default {
  fetch: handleRequest
};
