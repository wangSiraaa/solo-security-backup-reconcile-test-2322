"""Restore the exact page named by its original reservation."""

# A file invocation uses this checkout, just like the module entry point.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from client import TenantClient
from plant import Plant

plant = Plant()
plant.register_tenant("sample-owner", 100_000)
client = TenantClient(plant, "sample-owner")
for name, detail in (("press-v1", "blue"), ("press-v2", "green")):
    specs = [(1, "red"), (2, detail)]
    ticket = client.reserve(name, specs)
    client.upload_all(ticket, specs)
    if name == "press-v1":
        old_ticket_page = ticket["pages"][0]["page_id"]
old = client.restore("press-v1")
new = client.restore("press-v2")
assert old["volume_id"] == "press-v1"
assert old["pages"][0]["page_id"] == old_ticket_page
assert old["pages"][0]["data"] == new["pages"][0]["data"]
assert old["pages"][0]["page_id"] != new["pages"][0]["page_id"]
print("Both versions share the red sample bytes; the old reservation still identifies its page.")
