"""아직 안 쓴 대본(scripts/<종류>/*.txt, used/ 제외)을 새 방식(소재 노트 + 사실 확인 + 새로 쓰기)으로 다시 쓴다.

2026-12-12 (miya 요청). 대본 한 편마다 제미나이를 4~7번 부르므로 크레딧을 쓴다. --limit로 편수를 정한다.
- 레퍼런스 영상: 파일의 '레퍼런스 영상:' 줄, 없으면 '레퍼런스 주제:'(원본 제목)를 원본 채널 업로드 목록에서 찾는다.
- 성공하면 같은 날짜로 새 파일을 쓰고 옛 파일은 지운다(제목이 바뀔 수 있음). 실패하면 옛 파일을 그대로 둔다.
- history.txt와 used/는 건드리지 않는다.

사용: python generators/rework.py --channel daily --limit 3 [--files 이름1 이름2] [--out 폴더] [--dry-run]
  --out: 저장 폴더를 바꾸면 옛 파일을 지우지 않는다(시험용).
  --dry-run: 원본 영상만 찾고 제미나이는 부르지 않는다(비용 없음).
"""
import argparse
import glob
import html
import importlib
import os
import re
import sys
import unicodedata
from datetime import datetime, timezone, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import source_notes as sn  # noqa: E402

CHANNELS = {
    "daily": {"handle": "@sciencedream"},
    "igwahyung": {"handle": "@이과형"},
    "owl": {"id": "UCrBpV_pG2kyMMEHCMTNzjAQ"},
}


def norm(t):
    t = unicodedata.normalize("NFC", html.unescape(t or ""))  # 검색 API 제목은 &#39; 같은 HTML 문자로 옴
    t = re.sub(r"[\s​]+", " ", t)
    return re.sub(r"[^\w가-힣]", "", t).lower()


def parse_header(path):
    head = open(path, encoding="utf-8").read(3000)
    m = re.search(r"레퍼런스 주제:\s*(.+)", head)
    ref = m.group(1).strip() if m else None
    part = total = None
    if ref:
        pm = re.search(r"\s*\(총 (\d+)부작 중 (\d+)부\)\s*$", ref)
        if pm:
            total, part = int(pm.group(1)), int(pm.group(2))
            ref = ref[:pm.start()].strip()
    v = re.search(r"레퍼런스 영상:\s*([\w-]{11})", head)
    d = re.search(r"날짜:\s*(\d{4}-\d{2}-\d{2})", head)
    date = d.group(1) if d else os.path.basename(path)[:10]
    already = "원본 활용: 소재 노트" in head
    return ref, part, total, (v.group(1) if v else None), date, already


def channel_uploads(youtube, conf, max_pages=40):
    """채널 업로드 목록 {정규화 제목: (video_id, 제목)}. playlistItems는 페이지당 1포인트."""
    cid = conf.get("id")
    if not cid:
        res = youtube.channels().list(part="id,contentDetails", forHandle=conf["handle"]).execute()
        cid = res["items"][0]["id"]
    uploads = "UU" + cid[2:]
    out, token = {}, None
    for _ in range(max_pages):
        res = youtube.playlistItems().list(part="snippet", playlistId=uploads, maxResults=50, pageToken=token).execute()
        for it in res.get("items", []):
            sn_ = it["snippet"]
            vid = sn_.get("resourceId", {}).get("videoId")
            if vid:
                out.setdefault(norm(sn_["title"]), (vid, sn_["title"]))
        token = res.get("nextPageToken")
        if not token:
            break
    sn.log(f"📺 원본 채널 업로드 {len(out)}개 확인")
    return out


def history_titles(youtube, history_file):
    """history.txt의 영상 ID들의 제목 {정규화 제목: (video_id, 제목)}. 예전 원본 채널(일본어 채널 등)도 찾는다.
    videos.list는 50개당 1포인트."""
    if not os.path.exists(history_file):
        return {}
    ids = [x.strip() for x in open(history_file, encoding="utf-8") if re.fullmatch(r"[\w-]{11}", x.strip())]
    out = {}
    for i in range(0, len(ids), 50):
        res = youtube.videos().list(part="snippet", id=",".join(ids[i:i + 50])).execute()
        for it in res.get("items", []):
            out.setdefault(norm(it["snippet"]["title"]), (it["id"], it["snippet"]["title"]))
    sn.log(f"📜 진도표(history.txt) 영상 {len(out)}/{len(ids)}개 제목 확인")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", required=True, choices=list(CHANNELS))
    ap.add_argument("--limit", type=int, default=1)
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--out", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--newest-first", action="store_true")
    args = ap.parse_args()
    # 워크플로 입력: 파일 이름을 줄마다 하나씩(이름에 공백이 있어서 환경 변수로 받는다)
    args.files += [x.strip() for x in os.environ.get("REWORK_FILES", "").splitlines() if x.strip()]

    mod = importlib.import_module(args.channel)
    save_dir = mod.SAVE_DIR
    out_dir = args.out or save_dir
    os.makedirs(out_dir, exist_ok=True)

    files = sorted(glob.glob(os.path.join(save_dir, "*.txt")), reverse=args.newest_first)
    files = [f for f in files if os.path.basename(f) != "history.txt"]
    if args.files:
        want = {os.path.basename(x) for x in args.files}
        files = [f for f in files if os.path.basename(f) in want]
        missing = want - {os.path.basename(f) for f in files}
        for name in sorted(missing):
            sn.log(f"⚠️ 파일 없음(이미 used/로 옮겼거나 이름이 다름): {name}")

    from googleapiclient.discovery import build
    youtube = build("youtube", "v3", developerKey=mod.YOUTUBE_API_KEY)
    uploads = None
    today = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")

    done, failed, skipped = [], [], []
    for path in files:
        if len(done) + len(failed) >= args.limit:
            break
        name = os.path.basename(path)
        ref, part, total, vid, date, already = parse_header(path)
        if already and not args.files:
            skipped.append((name, "이미 새 방식"))
            continue
        if not vid:
            if uploads is None:
                uploads = history_titles(youtube, os.path.join(save_dir, "history.txt"))
                try:
                    for k, v in channel_uploads(youtube, CHANNELS[args.channel]).items():
                        uploads.setdefault(k, v)
                except Exception as e:
                    sn.log(f"⚠️ 채널 업로드 목록 실패 ({type(e).__name__}).")
            hit = uploads.get(norm(ref)) if ref else None
            if not hit:
                skipped.append((name, f"원본 영상을 못 찾음(레퍼런스 주제: {ref})"))
                sn.log(f"⚠️ {name}: 원본 영상을 못 찾음")
                continue
            vid = hit[0]
        sn.log(f"\n===== 다시 쓰기: {name} ← {ref} ({vid}){f' Part {part}' if part else ''} =====")
        if args.dry_run:
            done.append((name, vid, "(dry-run)"))
            continue
        extra = f"다시 씀: {today} (이전 파일: {name})\n"
        if args.channel == "owl":
            paths = mod.write_parts(ref, vid, date, save_dir=out_dir, only_part=part or 1,
                                    extra_header=extra, total_override=total or 1)
            new_path = paths[0] if paths else None
        else:
            new_path = mod.write_script(ref, vid, date, save_dir=out_dir, extra_header=extra)
        if not new_path:
            failed.append((name, "대본 생성 실패(옛 파일 유지)"))
            sn.log("⛔ 실패해서 여기서 멈춥니다(크레딧·한도 문제일 수 있어 더 부르지 않음).")
            break
        if args.out is None and os.path.abspath(new_path) != os.path.abspath(path):
            os.remove(path)
        done.append((name, vid, os.path.basename(new_path)))

    sn.log("\n===== 결과 =====")
    for name, vid, new in done:
        sn.log(f"✅ {name} → {new}")
    for name, why in failed:
        sn.log(f"❌ {name}: {why}")
    for name, why in skipped:
        sn.log(f"⏭️ {name}: {why}")
    sn.log(sn.usage_report())
    if failed and not done:
        sys.exit(1)


if __name__ == "__main__":
    main()
