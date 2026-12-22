#!/usr/bin/env python3
"""Fetch the data the first real-data check needs, into data/.

Downloads stay out of git. data/MANIFEST.md lists what was fetched, from where and with what hash.
Needs curl and git on the path. Uses only the standard library.

Run:  python3 scripts/download.py secomb-networks   ten network files from the Secomb lab site
      python3 scripts/download.py secomb-code       shallow clones of four Secomb lab repositories
      python3 scripts/download.py imagecas-x         the ImageCAS-X archive, md5 checked
      python3 scripts/download.py imagecas-x-unpack  unpack that archive; nothing in it is run
"""
import hashlib
import os
import subprocess
import sys
import time
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
MANIFEST = os.path.join(DATA, "MANIFEST.md")
HEADERS = ("Item", "Path", "Source", "Retrieved", "Bytes", "SHA-256", "Licence / terms")

SECOMB_PAGES = "https://sites.arizona.edu/secomb/"
SECOMB_FILES = SECOMB_PAGES + "files/2024/01/"
SECOMB_TERMS = "Open; cite the papers. No licence file"

# (page on the Secomb lab site, file linked from that page)
SECOMB_NETWORKS = [
    ("microvascular-networks-3d-structural-information", "546-segment-network-92a4a277645feabe.txt"),
    ("microvascular-networks-3d-structural-information", "913-segment-network-5326404ccfb63684.txt"),
    ("microvascular-networks-3d-structural-information", "23-segment-network-3e18dfece347ba60.txt"),
    ("network-data-mesentery-1990", "mesen90-9da0600123a90183.txt"),
    ("skeletal-muscle-1994", "skel94-6b9e148bafa3ede8.txt"),
    ("three-dimensional-network-data-rat-tumor-1998", "rattum98-ffab1d1a873244ec.txt"),
    ("3d-network-data-brain-1999", "brain99-e3b4e90e0403c235.txt"),
    ("3d-network-data-brain-1999", "brainflow1-6e72340752302ea3.txt"),
    ("3d-network-data-rat-tumor-high-density-1993", "rattm93b-ee029dc63c66914d.txt"),
    ("3d-network-data-rat-tumor-low-density-1993", "rattm93a-fe489962e7258168.txt"),
]


def fetch(url, path):
    """curl with retries, which resumes an interrupted download."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    subprocess.run(["curl", "-4", "-sS", "-L", "--fail", "--retry", "8", "--retry-all-errors",
                    "--retry-delay", "5", "-C", "-", "-o", path, url], check=True)


def digest(path):
    """One pass over a file. Returns its size, md5 and sha256."""
    md5, sha, size = hashlib.md5(), hashlib.sha256(), 0
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            size += len(block)
            md5.update(block)
            sha.update(block)
    return size, md5.hexdigest(), sha.hexdigest()


def record(rows):
    """Add rows to data/MANIFEST.md, replacing any earlier row for the same path."""
    lines = open(MANIFEST, encoding="utf-8").read().split("\n") if os.path.exists(MANIFEST) else []
    table = next((i for i, line in enumerate(lines) if line.startswith("| Item")), None)
    head = lines[:table + 2] if table is not None else [
        "# Downloads",
        "",
        "Written by `scripts/download.py`. Nothing in this directory is committed except this file.",
        "Retrieved dates are UTC.",
        "",
        "| " + " | ".join(HEADERS) + " |",
        "|" + "---|" * len(HEADERS),
    ]
    paths = {row["Path"] for row in rows}
    kept = [line for line in lines[len(head):]
            if line.startswith("| ") and line.split(" | ")[1] not in paths]
    kept += ["| " + " | ".join(row[h] for h in HEADERS) + " |" for row in rows]
    kept.sort()
    os.makedirs(DATA, exist_ok=True)
    open(MANIFEST, "w", encoding="utf-8").write("\n".join(head + kept) + "\n")


def secomb_networks():
    rows = []
    for page, name in SECOMB_NETWORKS:
        path = os.path.join(DATA, "secomb-networks", name)
        if not (os.path.exists(path) and os.path.getsize(path) > 0):
            fetch(SECOMB_FILES + name, path)
        size, _, sha = digest(path)
        rows.append({"Item": "Secomb network data", "Path": os.path.relpath(path, ROOT),
                     "Source": SECOMB_PAGES + page + "/",
                     "Retrieved": time.strftime("%Y-%m-%d", time.gmtime()),
                     "Bytes": str(size), "SHA-256": sha, "Licence / terms": SECOMB_TERMS})
    record(rows)
    print("recorded %d Secomb network files" % len(rows))


SECOMB_CODE = ["NetFlowV2", "FlowEstimateV1", "AngioAdaptRetina", "AngioAdapt20"]
SECOMB_CODE_TERMS = "No licence file and no stated terms. Read for reference, not redistributed"
SECOMB_CODE_TERMS_README = {      # repositories whose README states terms, with what it says
    "FlowEstimateV1": "No licence file. README item 10: free for non-commercial use with acknowledgement",
}

# Zenodo record 23562647. Size and md5 are the record's own. The pretrained weights are not fetched.
IMAGECAS_X = {"item": "ImageCAS-X dataset archive", "md5": "d8fb4a91cd2d494af8db9153bf774e12",
              "size": 934098702, "terms": "CC BY 4.0",
              "url": "https://zenodo.org/api/records/23562647/files/ImageCAS-X_dataset_v2.zip/content",
              "path": "ImageCAS-X/ImageCAS-X_dataset_v2.zip"}


def secomb_code():
    """Shallow clones of the Secomb lab's flow and adaptation code. The manifest pins each commit."""
    rows = []
    for repo in SECOMB_CODE:
        url = "https://github.com/secomb/" + repo
        path = os.path.join(DATA, "secomb-code", repo)
        if not os.path.isdir(os.path.join(path, ".git")):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            subprocess.run(["git", "clone", "--quiet", "--depth", "1", url, path], check=True)
        commit = subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], check=True,
                                capture_output=True, text=True).stdout.strip()
        rows.append({"Item": "Secomb lab code: " + repo, "Path": os.path.relpath(path, ROOT),
                     "Source": url + " at commit " + commit[:10],
                     "Retrieved": time.strftime("%Y-%m-%d", time.gmtime()),
                     "Bytes": "-", "SHA-256": "-", "Licence / terms": SECOMB_CODE_TERMS_README.get(repo, SECOMB_CODE_TERMS)})
    record(rows)
    print("recorded %d Secomb code repositories" % len(rows))


def imagecas_x():
    """The dataset archive only, checked against the size and md5 that Zenodo lists for it."""
    path = os.path.join(DATA, IMAGECAS_X["path"])
    if not (os.path.exists(path) and os.path.getsize(path) == IMAGECAS_X["size"]):
        fetch(IMAGECAS_X["url"], path)          # curl resumes a partial file
    size, md5, sha = digest(path)
    if size != IMAGECAS_X["size"] or md5 != IMAGECAS_X["md5"]:
        raise SystemExit("The ImageCAS-X archive does not match the Zenodo record "
                         "(size %d, md5 %s). Delete it and run again." % (size, md5))
    record([{"Item": IMAGECAS_X["item"], "Path": IMAGECAS_X["path"], "Source": IMAGECAS_X["url"],
             "Retrieved": time.strftime("%Y-%m-%d", time.gmtime()),
             "Bytes": str(size), "SHA-256": sha, "Licence / terms": IMAGECAS_X["terms"]}])
    print("recorded the ImageCAS-X archive, md5 verified")


def unpack_imagecas_x():
    """Unpack the archive into data/ImageCAS-X/unpacked/. Nothing in it is run."""
    target = os.path.join(DATA, "ImageCAS-X", "unpacked")
    if os.path.isdir(target) and os.listdir(target):
        print("already unpacked into", os.path.relpath(target, ROOT))
        return
    os.makedirs(target, exist_ok=True)
    with zipfile.ZipFile(os.path.join(DATA, IMAGECAS_X["path"])) as archive:
        files = [i for i in archive.infolist() if not i.is_dir()]
        archive.extractall(target)
    print("unpacked %d files, %.2f GB, into %s" % (
        len(files), sum(i.file_size for i in files) / 1e9, os.path.relpath(target, ROOT)))


if __name__ == "__main__":
    STEPS = {"secomb-networks": secomb_networks, "secomb-code": secomb_code, "imagecas-x": imagecas_x,
             "imagecas-x-unpack": unpack_imagecas_x}
    if len(sys.argv) == 2 and sys.argv[1] in STEPS:
        STEPS[sys.argv[1]]()
    else:
        raise SystemExit(__doc__)
