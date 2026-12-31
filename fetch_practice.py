"""按套从原站下载本次收录的练习，并按清单核对大小和 SHA256。"""

import argparse
import csv
import hashlib
import sys
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent


def entries(exam, numbers):
    directory = ROOT / exam.split("-")[0] / "print-2026"
    manifests = ["files.csv"]
    if exam == "toefl":
        manifests.append("concord-audio.csv")
    elif exam == "toefl-skills":
        manifests.append("prep-skills.csv")
    for name in manifests:
        with (directory / name).open(encoding="utf-8-sig", newline="") as src:
            for row in csv.DictReader(src):
                path = row["本地路径"]
                if exam == "gre":
                    if not path.startswith("local/cd-2025-"):
                        continue
                    host = "image-static.collegedunia.com"
                elif exam == "gre-vocab":
                    if path.startswith("local/vocab-"):
                        host = "test-ninjas.com"
                    elif path.startswith("local/word-"):
                        host = "wordmnemonic.com"
                    else:
                        continue
                elif exam == "toefl-skills":
                    if path.startswith("local/prep-skills/"):
                        host = "mwtynwzujbdvlonhkroa.supabase.co"
                    elif path.startswith("local/prep-"):
                        host = "prepdrills.com"
                    else:
                        continue
                else:
                    if "套号" in row:
                        number = int(row["套号"])
                    elif row["来源"] == "Concord Homework":
                        number = int(Path(path).stem.split("-")[-1])
                    else:
                        continue
                    if number not in numbers:
                        continue
                    host = "concordhomework.com"
                url = row.get("原站 PDF") or row["原站 MP3"]
                target = directory / path
                origin = urlsplit(url)
                if (origin.scheme != "https" or origin.hostname != host
                        or (directory / "local") not in target.resolve().parents):
                    raise ValueError(f"清单路径或地址异常 {path}")
                yield target, url, int(row["字节"]), row["SHA256"]


def fetch(target, url, size, digest):
    if target.exists():
        if target.stat().st_size == size and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
            return "已有"
        raise ValueError("已有文件与清单不符，保留原文件")
    request = Request(url, headers={
        "User-Agent": "gre-toefl-resources/1.0 (+https://github.com/dragonxia-ctrl/gre-toefl-resources)"
    })
    with urlopen(request, timeout=60) as response:
        data = response.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("下载内容与清单不符，未写入")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as out:
        out.write(data)
    return "已下载"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_subparsers(dest="exam", required=True)
    group.add_parser("gre", help="Collegedunia 2025 年的八份练习和解析")
    group.add_parser("gre-vocab", help="Test Ninjas 与 WordMnemonic 共 12 份词汇 PDF")
    group.add_parser("toefl-skills", help="PrepDrills 3 份专项 PDF 和 37 段录音")
    toefl = group.add_parser("toefl", help="每套含一份试卷和五段录音")
    toefl.add_argument("numbers", type=int, choices=range(1, 31), nargs="+", metavar="套号")
    args = parser.parse_args()
    errors = 0
    for item in entries(args.exam, getattr(args, "numbers", [])):
        path = item[0].relative_to(ROOT)
        try:
            print(fetch(*item), path)
        except (OSError, ValueError) as exc:
            errors += 1
            print(path, exc, file=sys.stderr)
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
