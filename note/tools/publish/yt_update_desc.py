"""Set title-unchanged description + hashtag tags of videos from their Drive *_metadata.txt (e.g. new timeline after a re-render).
Env: PAIRS = JSON list of {"id": videoId, "meta": "path under ROOT_ID to *_metadata.txt"}, DRY_RUN=1, ROOT_ID, YT secrets, rclone configured."""
import os, re, json, subprocess, pathlib
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
DRY = os.environ.get("DRY_RUN") == "1"
creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"], scopes=["https://www.googleapis.com/auth/youtube"])
creds.refresh(Request())
yt = build("youtube", "v3", credentials=creds)
def desc_tags(d):
    d = d.replace("#MiyasNote", "#Miya's Note").replace("<", "").replace(">", "")
    out, seen = ["Miya's Note"], {"miya's note", "miya"}
    for h in re.findall(r"#([A-Za-z0-9]+)", d):
        if h.lower() not in seen: seen.add(h.lower()); out.append(h)
    while len(d.encode("utf-8")) > 4900: d = d[:-50]
    return d, out[:8]
for p in json.loads(os.environ["PAIRS"]):
    loc = "/tmp/meta.txt"
    subprocess.run(["rclone", "copyto", "gdrive:" + p["meta"], loc, "--drive-root-folder-id", os.environ["ROOT_ID"]], check=True)
    t = pathlib.Path(loc).read_text(encoding="utf-8")
    m = re.search(r"=== TITLE ===\s*(.+?)\s*=== DESCRIPTION ===\s*(.*)", t, re.S)
    mt, md = m.group(1).strip(), m.group(2).strip()
    v = yt.videos().list(part="snippet", id=p["id"]).execute()["items"][0]
    sn = v["snippet"]
    d, tags = desc_tags(md)
    print(p["id"], "| yt title:", sn["title"], "| meta title:", mt, "| same:", sn["title"].strip().lower() == mt.lower())
    print("--- old desc head:", sn.get("description", "")[:200].replace("\n", " | "))
    print("--- new desc head:", d[:200].replace("\n", " | "))
    if DRY: continue
    sn["description"] = d; sn["tags"] = tags
    yt.videos().update(part="snippet", body={"id": p["id"], "snippet": sn}).execute()
    print("updated", p["id"])
