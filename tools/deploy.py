"""Prepare a fresh Jekyll build for native AWS CLI sync."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time

PREFIX = "my-website/"
PENDING = ".pending-invalidation"
FEED = Path("_site/feed.xml")
CACHE = Path("_site/assets/js/data/swconf.js")


def aws(*args):
    return subprocess.check_output(["aws", *args])


def prepare(bucket, objects):
    remote = {obj["Key"].removeprefix(PREFIX): obj for obj in objects
              if not obj["Key"].startswith(PREFIX + "IaC/")}
    pending = remote.pop(PENDING, None)
    files = {p.relative_to("_site").as_posix(): p for p in Path("_site").rglob("*")
             if p.is_file() and not p.is_relative_to("_site/IaC")}
    if PENDING in files or "index.html" not in files:
        raise ValueError("Reserved deployment key or missing homepage")

    def download(key):
        return aws("s3", "cp", f"s3://{bucket}/{PREFIX}{key}", "-", "--only-show-errors")

    # Preserve Atom's feed-level update time only when every other byte matches.
    if "feed.xml" in remote:
        previous = download("feed.xml")
        updated = re.compile(rb"<updated>[^<]+</updated>")
        if updated.sub(b"", previous, 1) == updated.sub(b"", FEED.read_bytes(), 1):
            FEED.write_bytes(previous)

    # Chirpy uses the wall clock as its offline cache version.
    cache = re.sub(rb"cacheName: 'chirpy-\d+'", b"cacheName: 'chirpy-'", CACHE.read_bytes())
    version = hashlib.sha256(cache)
    for key, path in sorted(files.items()):
        if path != CACHE:
            version.update(key.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    CACHE.write_bytes(cache.replace(b"chirpy-'", b"chirpy-" + version.hexdigest().encode() + b"'", 1))

    changes = remote.keys() ^ files.keys()
    for key in remote.keys() & files.keys():
        path = files[key]
        obj = remote[key]
        etag = obj["ETag"].strip('"')
        same = path.stat().st_size == obj["Size"]
        if same:
            # Single-part SSE-S3 PUTs expose MD5. Multipart ETags do not.
            if "-" in etag:
                same = path.read_bytes() == download(key)
            else:
                same = hashlib.md5(path.read_bytes(), usedforsecurity=False).hexdigest() == etag
        stamp = 1 if same else time.time() + 60
        os.utime(path, (stamp, stamp))
        if not same:
            changes.add(key)
    return changes, pending


def invalidation(changes):
    if len(changes) == 1:
        key = next(iter(changes))
        if re.fullmatch(r"[\w./-]+", key, re.ASCII) and not key.endswith(("index.html", "404.html")):
            return "/" + key
    # One billable path covers viewer aliases, rewrites and cached errors.
    return "/*"


def deploy(bucket, distribution):
    if bucket != "rstuhlmuller-s3-use1-personal-site" or distribution != "EFQ36XOOE7NEJ":
        raise ValueError("Unexpected production destination")
    listing = aws("s3api", "list-objects-v2", "--bucket", bucket, "--prefix", PREFIX, "--output", "json")
    changes, pending = prepare(bucket, json.loads(listing).get("Contents", []))
    print(f"{len(changes)} changed website paths", flush=True)
    if not changes and not pending:
        return
    target = f"s3://{bucket}/{PREFIX}"
    # Leave a durable receipt across cancellation, including deletion-only syncs.
    if changes:
        if not pending:
            aws("s3api", "put-object", "--bucket", bucket, "--key", PREFIX + PENDING)
        aws("s3", "sync", "_site", target, "--delete", "--only-show-errors",
            "--exclude", "IaC/*", "--exclude", PENDING, "--no-follow-symlinks")
    aws("cloudfront", "create-invalidation", "--distribution-id", distribution,
        "--paths", "/*" if pending else invalidation(changes))
    aws("s3", "rm", target + PENDING, "--only-show-errors")


if __name__ == "__main__":
    deploy(os.environ["BUCKET"], os.environ["DISTRIBUTION"])
