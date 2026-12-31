import json, os, time, urllib.parse, urllib.request

KEY = os.environ["YT_API_KEY"]
KEEP = 30 * 86400  # YouTube's default storage limit

def api(path, **q):
    q["key"] = KEY
    url = f"https://www.googleapis.com/youtube/v3/{path}?{urllib.parse.urlencode(q)}"
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

with open("data.json") as f:
    old = json.load(f)["channels"]
with open("channels.txt") as f:
    handles = [l.strip() for l in f if l.strip().startswith("@")]

now, out = int(time.time()), {}
for h in handles:
    prev = old.get(h)
    try:
        items = api("channels", part="snippet,statistics,contentDetails", forHandle=h).get("items")
        if not items:
            print("not found:", h); continue
        c = items[0]
        subs = int(c["statistics"].get("subscriberCount", 0))
        if subs <= 1000:
            print("skipped, needs over 1000 subs:", h); continue
        uploads = c["contentDetails"]["relatedPlaylists"]["uploads"]
        vids = api("playlistItems", part="contentDetails", playlistId=uploads, maxResults=10)["items"]
        ids = ",".join(v["contentDetails"]["videoId"] for v in vids)
        likes = [int(v["statistics"]["likeCount"])
                 for v in api("videos", part="statistics", id=ids)["items"]
                 if "likeCount" in v["statistics"]]
        if not likes:
            print("no public likes:", h); continue
        avg = sum(likes) / len(likes)
        hist = [p for p in (prev or {}).get("history", []) if p[0] > now - KEEP]
        hist.append([now, round(avg / subs * 100, 5)])
        out[h] = {"name": c["snippet"]["title"], "subs": subs, "likes": round(avg), "history": hist}
    except Exception as e:
        print("error:", h, type(e).__name__)
        if prev:
            out[h] = prev

with open("data.json", "w") as f:
    json.dump({"updated": now, "channels": out}, f, separators=(",", ":"))
