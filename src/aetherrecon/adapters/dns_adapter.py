"""
DNS adapter: synchronous dnspython calls executed in executor for async compatibility.
Performs A records, CNAMEs and common subdomain suggestions.
"""
import dns.resolver
from ..model.asset import Asset
from .base import BaseAdapter
from ..utils.concurrency import run_blocking
import logging
logger = logging.getLogger(__name__)

COMMON_SUBDOMAINS = ["www","api","dev","staging","mail"]

class DNSAdapter(BaseAdapter):
    async def find(self, target: str, fast: bool = False):
        results = []
        # test target itself
        async def resolve_name(name):
            try:
                answers = dns.resolver.resolve(name, "A", lifetime=3)
                ips = [r.to_text() for r in answers]
                return ips
            except Exception:
                return []
        # base target + suggestions (limit suggestions if fast)
        candidates = [target] + [f"{s}.{target}" for s in (COMMON_SUBDOMAINS if not fast else COMMON_SUBDOMAINS[:3])]
        for c in candidates:
            ips = await run_blocking(lambda: (dns.resolver.resolve(c, "A", lifetime=2).rrset) if True else [])
            # rrset is dns.rdata.RdataSet; safer to run in try/catch
            try:
                ips = [str(r) for r in ips]
            except Exception:
                ips = []
            if ips:
                results.append(Asset(identifier=c, asset_type="domain", metadata={"ips": ips}, discovered_by=["dns"]))
        return results
