"""
AWS adapter: read-only enumeration of public S3 buckets and public resources.
Uses boto3 in a threadpool to avoid blocking event loop.

IMPORTANT: this adapter uses your local AWS credentials/profile.
Only run against accounts you control.
"""
import os
import logging
from typing import List
import boto3
from botocore.config import Config
from ..model.asset import Asset
from .base import BaseAdapter
from ..utils.concurrency import run_blocking

logger = logging.getLogger(__name__)

class AWSAdapter(BaseAdapter):
    def __init__(self, profile: str = None, region: str = None):
        session_kwargs = {}
        if profile:
            session_kwargs["profile_name"] = profile
        self.session = boto3.Session(**session_kwargs)
        self.region = region or os.getenv("AWS_REGION", "us-east-1")
        self.s3 = self.session.client("s3", config=Config(region_name=self.region))

    async def find(self, target: str, fast: bool = False) -> List[Asset]:
        # list buckets and probe ACL/policy in executor
        def list_and_check():
            out = []
            try:
                resp = self.s3.list_buckets()
                for b in resp.get("Buckets", []):
                    name = b.get("Name")
                    if target and target not in name and target not in (b.get("Name") or ""):
                        continue
                    item = {"name": name, "type": "s3_bucket", "public": False}
                    try:
                        acl = self.s3.get_bucket_acl(Bucket=name)
                        for g in acl.get("Grants", []):
                            gr = g.get("Grantee", {})
                            if gr.get("Type") == "Group" and "AllUsers" in gr.get("URI",""):
                                item["public"] = True
                    except Exception:
                        # ignore permission errors
                        pass
                    out.append(item)
            except Exception as e:
                logger.warning("AWS list_buckets failed: %s", e)
            return out
        results = await run_blocking(list_and_check)
        assets = [Asset(identifier=i["name"], asset_type=i["type"], metadata=i, discovered_by=["aws"]) for i in results]
        return assets
