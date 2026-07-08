# /// script
# requires-python = ">=3.9"
# dependencies = ["acled-client"]
#
# [tool.uv.sources]
# acled-client = { path = "..", editable = true }
# ///
from acled_client import AcledClient

client = AcledClient()
data = client.read(limit=5)
for item in data["data"]:
    print(item["event_date"], item["country"], item["event_type"])
