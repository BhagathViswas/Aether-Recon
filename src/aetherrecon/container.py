"""
Lightweight container to assemble adapters and services.
Change this file to swap adapters or provide mock adapters for testing.
"""
import os
from .adapters.async_shodan import AsyncShodanAdapter
from .adapters.aws_adapter import AWSAdapter
from .adapters.dns_adapter import DNSAdapter

def build_container():
    shodan_key = os.getenv("SHODAN_API_KEY")
    shodan = AsyncShodanAdapter(api_key=shodan_key, rate_per_sec=float(os.getenv("SHODAN_RATE_PER_SEC", "1.0")))
    aws = AWSAdapter(profile=os.getenv("AWS_PROFILE"), region=os.getenv("AWS_REGION"))
    dns = DNSAdapter()
    adapters = [dns, shodan, aws]
    return {"adapters": adapters}
