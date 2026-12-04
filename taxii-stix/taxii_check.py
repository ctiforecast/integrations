#!/usr/bin/env python3
"""Check TAXII 2.1 access to CTI Forecast: list the collections and read a few objects.
Requires: pip install taxii2-client. Key in the CTI_FORECAST_KEY environment variable."""
import os
from taxii2client.v21 import Server

base = os.environ.get("CTI_FORECAST_URL", "https://ctiforecast.com")
server = Server(f"{base}/taxii2/", user="client", password=os.environ["CTI_FORECAST_KEY"])
print("Server:", server.title)
api_root = server.api_roots[0]
for col in api_root.collections:
    objects = col.get_objects(limit=5).get("objects", [])
    print(f"- {col.title} ({col.id}): readable={col.can_read}, sample objects={len(objects)}")
