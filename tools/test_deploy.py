import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import deploy


class Deployment(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(directory.name)
        deploy.CACHE.parent.mkdir(parents=True)
        self.home = Path("_site/index.html")
        self.home.write_text("old")
        self.build(1)
        deploy.prepare("test", [])
        self.objects = [
            {"Key": "my-website/" + str(p.relative_to("_site")), "Size": p.stat().st_size,
             "ETag": hashlib.md5(p.read_bytes(), usedforsecurity=False).hexdigest()}
            for p in [self.home, deploy.CACHE, deploy.FEED]
        ]

    def build(self, stamp):
        deploy.FEED.write_text(f"<updated>{stamp}</updated>")
        deploy.CACHE.write_text(f"cacheName: 'chirpy-{stamp}'")

    @patch("deploy.aws")
    def test_rebuild_and_recovery(self, aws):
        self.build(2)
        args = ("rstuhlmuller-s3-use1-personal-site", "EFQ36XOOE7NEJ")
        aws.side_effect = [json.dumps({"Contents": self.objects}), b"<updated>1</updated>"]
        deploy.deploy(*args)
        self.assertEqual(aws.call_count, 2)
        self.assertEqual(self.home.stat().st_mtime, 1)
        self.build(3)
        self.objects.append({"Key": "my-website/" + deploy.PENDING})
        aws.side_effect = [json.dumps({"Contents": self.objects}), b"<updated>1</updated>", b"", b""]
        deploy.deploy(*args)
        self.assertEqual(aws.call_args_list[-2].args[:2], ("cloudfront", "create-invalidation"))
        self.assertEqual(aws.call_args.args[:2], ("s3", "rm"))

    @patch("deploy.aws", return_value=b"<updated>1</updated>")
    def test_same_size_add_delete_and_exclusion(self, aws):
        self.build(2)
        self.home.write_text("new")
        Path("_site/new").touch()
        self.objects.extend([{"Key": "my-website/old"}, {"Key": "my-website/IaC/state"}])
        changed, _ = deploy.prepare("test", self.objects)
        self.assertEqual(changed, {"index.html", "assets/js/data/swconf.js", "old", "new"})
        self.assertGreater(self.home.stat().st_mtime, 1)
        self.assertEqual(deploy.invalidation(changed), "/*")
        self.assertEqual(deploy.invalidation({"posts/a/index.html"}), "/*")
        self.assertEqual(deploy.invalidation({"style.css"}), "/style.css")
