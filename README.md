# tv-stream (`streming-server`)

Maintain your movie streaming list on GitHub and watch it directly on your TV (Kodi) or phone (VLC).

## Files

- `movies.json` — Main movie list (`title`, `poster`, `url`, `category`). **The order in this file is the exact order shown on your TV.**
- `movies.m3u` — Auto-generated M3U playlist for VLC, mobile IPTV apps, or Kodi PVR IPTV Simple Client.
- `scripts/sync_m3u.py` — Regenerates `movies.m3u` from `movies.json`.
- `.github/workflows/sync-m3u.yml` — Automatically updates `movies.m3u` whenever you edit `movies.json` on GitHub.
- `kodi-addon/plugin.video.stremingserver/` — Lightweight Kodi 21 video add-on (`plugin.video.stremingserver.zip`) that shows **movie posters**, **titles**, and the **main streaming link** in your exact file order.
- `kodi-addon/index.html` & `.nojekyll` — GitHub Pages directory index so Kodi's HTTP File Manager can browse and install `plugin.video.stremingserver.zip` directly over HTTPS.

## Live URLs (`dikshagenai/tv-stream`)

- **JSON (for the Kodi add-on):** `https://raw.githubusercontent.com/dikshagenai/tv-stream/main/movies.json`
- **M3U (for VLC / mobile / Kodi PVR IPTV Simple Client):** `https://raw.githubusercontent.com/dikshagenai/tv-stream/main/movies.m3u`
- **Kodi File Manager Source (GitHub Pages):** `https://dikshagenai.github.io/tv-stream/kodi-addon/`
- **Direct Add-on Zip Download:** `https://github.com/dikshagenai/tv-stream/raw/main/kodi-addon/plugin.video.stremingserver.zip`

## 1. Enable GitHub Pages (One-Time Setup)

For Kodi's File Manager URL (`https://dikshagenai.github.io/tv-stream/kodi-addon/`) to work, enable GitHub Pages in this repository's settings:

1. Open **Settings → Pages** on `github.com/dikshagenai/tv-stream`.
2. Under **Build and deployment → Source**, choose **Deploy from a branch**.
3. Set **Branch** to `main` and folder to `/ (root)`, then click **Save**.
4. Wait ~1–2 minutes for GitHub Pages to publish `https://dikshagenai.github.io/tv-stream/kodi-addon/`.

## 2. Add or Reorder Movies

Edit `movies.json` directly on GitHub (or locally and `git push`):

```json
{
  "title": "My Movie Name",
  "poster": "https://example.com/poster.jpg",
  "url": "https://example.com/movie.mp4",
  "category": "Action"
}
```

- **To rearrange movie order:** Cut and paste the `{ ... }` block higher or lower in `movies.json`. Kodi and `movies.m3u` keep the exact top-to-bottom order.
- If editing locally, run `python3 scripts/sync_m3u.py` before committing so `movies.m3u` stays in sync (or let the GitHub Action update it automatically).

## 3. Use on TV (Kodi 21 "Omega")

1. **Allow Unknown Sources:** Kodi **Settings ⚙️ → System → Add-ons → Unknown sources (ON) → Yes**.
2. **Add the GitHub Pages source:** Kodi **Settings ⚙️ → File manager → `<Add source>`** → `<None>` → enter:
   ```text
   https://dikshagenai.github.io/tv-stream/kodi-addon/
   ```
   Name it `tv-stream` and click **OK**.
3. **Install from zip:** Kodi **Settings ⚙️ → Add-ons → Install from zip file** → select `tv-stream` → **`plugin.video.stremingserver.zip`**.
   *(Alternatively, download the direct zip URL above in a TV browser and select it from External storage → Download.)*
4. **Open & Watch:** Go to **Add-ons → Video add-ons → Streaming Server**. Click **`[Refresh Movie List]`** anytime after updating `movies.json`.
