"""
Gather CloudBank projects from the ACCESS-CI Current Projects API.

Replaces manually stepping through the web form at
https://allocations.access-ci.org/current-projects

Paginates the full public project dump, keeps only projects that use a
CloudBank resource ("CloudBank Research" or "CloudBank Classroom"), and writes
one JSON file per (resource, allocationType) combination into ./data/:

    data/cloudbank-research-explore.json
    data/cloudbank-research-discover.json
    data/cloudbank-research-accelerate.json
    data/cloudbank-research-maximize.json

    data/cloudbank-classroom-explore.json

Note: allocationType filtering is done client-side. The API's server-side
allocationType filter exists, but resources are never filterable server-side,
so we page through everything once and bucket locally (see API_QUICK_REFERENCE.md).

Usage:
    pixi run python gather-cloudbank-projects.py
"""

import json
import re
import time
import urllib.request
import urllib.error
from pathlib import Path

BASE_URL = "https://allocations.access-ci.org/current-projects.json"
OUT_DIR = Path(__file__).parent / "data"

# Exact resourceName strings as they appear in the API, mapped to the
# allocation types worth collecting for each. CloudBank Classroom only ever
# has "Explore" awards, so we don't create empty buckets for the other tiers.
RESOURCES = {
    "research": "CloudBank Research",
    "classroom": "CloudBank Classroom",
}
ALLOCATION_TYPES = {
    "research": ["Explore", "Discover", "Accelerate", "Maximize"],
    "classroom": ["Explore"],
}

RETRIES = 3
RETRY_WAIT = 2.0  # seconds


def fetch_page(page):
    """Fetch one page of the project dump, retrying on transient errors."""
    url = f"{BASE_URL}?page={page}"
    for attempt in range(1, RETRIES + 1):
        try:
            with urllib.request.urlopen(url) as response:
                return json.loads(response.read())
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == RETRIES:
                raise
            print(f"  ! page {page} attempt {attempt} failed ({exc}); retrying...")
            time.sleep(RETRY_WAIT)


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# Shared cloud cost-calculator links (e.g. cloud.google.com/products/calculator/...)
# are view-by-link URLs; some IDs also trip GitHub secret scanning. Keep the host
# so the cloud provider is still identifiable.
CALC_URL_RE = re.compile(r"https?://([^/\s\"]+)/[^\s\"]*(?:calculator|pricing|estimate)[^\s\"]*", re.I)


def redact_emails(project):
    """Strip emails and shared calculator links that PIs paste into titles/abstracts."""
    for key in ("requestTitle", "abstract"):
        if isinstance(project.get(key), str):
            text = EMAIL_RE.sub("[email redacted]", project[key])
            text = CALC_URL_RE.sub(r"[cloud calculator link: \1]", text)
            project[key] = text
    return project


def resource_names(project):
    """Set of resourceName strings attached to a project."""
    return {r.get("resourceName") for r in project.get("resources", [])}


def main():
    # buckets[(resource_key, allocationType)] -> list of projects
    buckets = {
        (res_key, alloc): []
        for res_key, allocs in ALLOCATION_TYPES.items()
        for alloc in allocs
    }

    first = fetch_page(1)
    total_pages = first["pages"]
    print(f"API reports {total_pages} pages (~{total_pages * 20} projects). Scanning...")

    def ingest(page_data):
        for project in page_data.get("projects", []):
            names = resource_names(project)
            alloc = project.get("allocationType")
            for res_key, res_name in RESOURCES.items():
                if res_name in names and alloc in ALLOCATION_TYPES[res_key]:
                    buckets[(res_key, alloc)].append(redact_emails(project))

    ingest(first)
    for page in range(2, total_pages + 1):
        data = fetch_page(page)
        ingest(data)
        if page % 25 == 0:
            print(f"  ...scanned page {page}/{total_pages}")

    OUT_DIR.mkdir(exist_ok=True)
    print(f"\nWriting results to {OUT_DIR}/")
    total = 0
    for (res_key, alloc), projects in buckets.items():
        out_path = OUT_DIR / f"cloudbank-{res_key}-{alloc.lower()}.json"
        out_path.write_text(json.dumps(projects, indent=2))
        total += len(projects)
        print(f"  {out_path.name:45s} {len(projects):4d} projects")

    print(f"\nDone. {total} CloudBank project entries written across "
          f"{len(buckets)} files.")


if __name__ == "__main__":
    main()
