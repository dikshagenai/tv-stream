import json
import sys
import urllib.parse
import urllib.request

import xbmc
import xbmcaddon
import xbmcgui
import xbmcplugin

ADDON = xbmcaddon.Addon()
HANDLE = int(sys.argv[1])
BASE_URL = sys.argv[0]
DEFAULT_JSON_URL = (
    "https://raw.githubusercontent.com/deepanshu-prajapati01/"
    "streming-server/main/movies.json"
)


def fetch_movies(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Kodi-StreamingServer/1.0",
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def list_movies():
    json_url = ADDON.getSetting("json_url").strip() or DEFAULT_JSON_URL
    xbmcplugin.setContent(HANDLE, "movies")
    xbmcplugin.addSortMethod(HANDLE, xbmcplugin.SORT_METHOD_NONE)

    try:
        movies = fetch_movies(json_url)
    except Exception as exc:
        xbmcgui.Dialog().notification(
            "Streaming Server", f"Failed to load list: {exc}", xbmcgui.NOTIFICATION_ERROR, 5000
        )
        xbmcplugin.endOfDirectory(HANDLE, succeeded=False)
        return

    for item in movies:
        title = item.get("title", "Untitled")
        stream_url = item.get("url", "").strip()
        poster = item.get("poster", "").strip()
        category = item.get("category", "Movies").strip()
        if not stream_url:
            continue

        list_item = xbmcgui.ListItem(label=title)
        list_item.setProperty("IsPlayable", "true")
        if poster:
            list_item.setArt({"poster": poster, "thumb": poster, "icon": poster, "fanart": poster})

        plot = f"Category: {category}\n\nStream Link:\n{stream_url}"
        try:
            tag = list_item.getVideoInfoTag()
            tag.setTitle(title)
            tag.setPlot(plot)
            if category:
                tag.setGenres([category])
        except AttributeError:
            list_item.setInfo("video", {"title": title, "plot": plot, "genre": category})

        play_route = f"{BASE_URL}?action=play&url={urllib.parse.quote(stream_url, safe='')}"
        xbmcplugin.addDirectoryItem(HANDLE, play_route, list_item, isFolder=False)

    refresh_item = xbmcgui.ListItem(label="[Refresh Movie List]")
    xbmcplugin.addDirectoryItem(
        HANDLE, f"{BASE_URL}?action=refresh", refresh_item, isFolder=False
    )
    xbmcplugin.endOfDirectory(HANDLE, cacheToDisc=False)


def play_video(stream_url):
    play_item = xbmcgui.ListItem(path=stream_url)
    xbmcplugin.setResolvedUrl(HANDLE, True, listitem=play_item)


def main():
    params = dict(urllib.parse.parse_qsl(sys.argv[2].lstrip("?")))
    action = params.get("action")
    if action == "play" and params.get("url"):
        play_video(params["url"])
    elif action == "refresh":
        xbmc.executebuiltin("Container.Refresh")
    else:
        list_movies()


if __name__ == "__main__":
    main()
