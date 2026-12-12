# streming-server

Maintain your movie streaming list on GitHub and watch it directly on your TV (Kodi) or phone (VLC).

## Files

- `movies.json` — Main movie list (`title`, `poster`, `url`, `category`). **The order in this file is the exact order shown on your TV.**
- `movies.m3u` — Auto-generated M3U playlist for VLC, mobile IPTV apps, or Kodi PVR IPTV Simple Client.
- `scripts/sync_m3u.py` — Regenerates `movies.m3u` from `movies.json`.
- `.github/workflows/sync-m3u.yml` — Automatically updates `movies.m3u` whenever you edit `movies.json` on GitHub.
- `kodi-addon/plugin.video.stremingserver/` — Lightweight Kodi 21 video add-on (`plugin.video.stremingserver.zip`) that shows **movie posters**, **titles**, and the **main streaming link** in your exact file order.

## 1. Push This Repo to GitHub

Create a new GitHub repo named `streming-server` and push:

```bash
cd ~/streming-server
gh repo create streming-server --public --source=. --push
```

Or manually:

```bash
cd ~/streming-server
git remote add origin https://github.com/<YOUR_USERNAME>/streming-server.git
git push -u origin main
```

Your raw URLs will be:
- JSON (for the Kodi add-on): `https://raw.githubusercontent.com/<YOUR_USERNAME>/streming-server/main/movies.json`
- M3U (for VLC / mobile / IPTV): `https://raw.githubusercontent.com/<YOUR_USERNAME>/streming-server/main/movies.m3u`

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

## 3. Use on TV (Kodi)

1. Install `kodi-addon/plugin.video.stremingserver.zip` in Kodi (**Add-ons → Install from zip file**).
2. Open **Add-ons → Video add-ons → Streaming Server** (check add-on **Settings** if your GitHub username or repo name differs).
3. You will see each movie's **poster**, **title**, and **stream link** in the exact order from `movies.json`. Click **[Refresh Movie List]** anytime after pushing an update.
