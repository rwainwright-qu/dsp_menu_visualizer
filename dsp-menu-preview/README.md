# DSP menu preview

A prototype tool that renders what a Qu menu looks like after being
transformed into a DoorDash provider menu — including the validation
warnings and hard "clipped" items from the transformation report — so
merchants and internal teams can see the real output without needing
DoorDash access.

## What's in here

```
dsp-menu-preview/
├── render.yaml          Render Blueprint — deploys both services below in one go
├── app/
│   └── index.html       The app itself. Fully self-contained, static, no build step.
├── proxy/
│   ├── drive_proxy_server.js   Node.js CORS proxy for loading files from Google Drive
│   ├── drive_proxy_worker.js   Same proxy, written as a Cloudflare Worker (alternative)
│   └── package.json
└── source/
    └── build_html2.py  The generator script that produces app/index.html. Only needed
                         if you want to hand-edit the app's structure/styling again —
                         the shipped HTML doesn't depend on it at runtime.
```

The app has a sample menu baked in (click "Load sample data") so it works
immediately with no setup. To preview a different store, you provide URLs to
that store's provider menu JSON and validation-report CSV and the app fetches
and renders them client-side — nothing is uploaded to any server.

## Push this to GitHub

From inside this `dsp-menu-preview` folder:

```
git init
git add .
git commit -m "DSP menu preview prototype"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## Deploy to Render

### Option A — Blueprint (one step, deploys both services)

1. Push this repo to GitHub (above).
2. In the Render dashboard, click **New > Blueprint** and select the repo.
3. Render reads `render.yaml` and sets up two services:
   - `dsp-menu-preview` — a static site serving `app/index.html`.
   - `dsp-menu-preview-proxy` — the Google Drive CORS proxy (Node web service).
4. Click **Apply**. Once both deploy, open the static site's URL to use the app.

### Option B — Manual (if you'd rather not use Blueprints)

**Static site:**
1. **New > Static Site**, pick the repo.
2. Publish directory: `app`
3. Build command: leave blank or `true`
4. Deploy.

**Proxy (optional, only needed for Google Drive URLs):**
1. **New > Web Service**, pick the repo.
2. Root directory: `proxy`
3. Build command: `npm install`
4. Start command: `npm start`
5. Deploy. Render assigns a URL like `https://<service>.onrender.com`.

### Connecting the proxy

If you deployed the proxy, paste its Render URL into the app's **Proxy URL**
field the first time you load a Google Drive link. The app remembers it in
the browser after that. Drive files must be shared as "Anyone with the link"
— files restricted to specific accounts need real Drive API auth, which this
proxy doesn't do.

If you're only loading files from a host that already sends CORS headers
(e.g. a public S3 bucket), you don't need the proxy at all — skip that
service and leave the Proxy URL field blank.

## Known scope notes

- This renders an already-transformed DoorDash provider menu plus its
  validation report — it does not run the real Qu-to-DoorDash transformation
  logic itself. Re-run the real publish job and point the app at the fresh
  output to see changes reflected.
- The **Clipped items** tab shows items removed entirely from the menu by a
  hard clipping rule (exceeding DoorDash's 11-level depth limit, a virtual
  group in the hierarchy, two modifier groups stacked directly on each other,
  or a required selection group where every option is disabled) — confirmed
  against the real transformation code. Other validation-report categories
  (missing title/description/image/calories, included-quantity conversion,
  etc.) are warnings only; the item stays on the menu.
- Item-level modifier selectors (radio/checkbox/stepper) are rendered from
  the real `min_num_options`/`max_num_options`/`max_option_choice_quantity`
  fields, but aren't interactive yet (clicking them doesn't do anything).
- Tax/discount configuration never appears in the DoorDash payload at all, so
  it isn't shown anywhere in the app — confirmed against the real
  transformation code, not assumed.
