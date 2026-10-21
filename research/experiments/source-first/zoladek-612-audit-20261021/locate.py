#!/usr/bin/env python3
"""Bounded, parallel read-only metadata/landing-page probes."""
import concurrent.futures
import json
import re
from retrieve import HERE, fetch

URLS = {
    "openalex": "https://api.openalex.org/works/https://doi.org/10.1016/j.top.2008.04.001",
    "semantic": "https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.top.2008.04.001?fields=title,openAccessPdf,url,externalIds",
    "crossref": "https://api.crossref.org/works/10.1016/j.top.2008.04.001",
    "author-old": "https://www.mimuw.edu.pl/~henrykz/",
    "author-users": "https://users.mimuw.edu.pl/~zoladek/",
    "author-users2": "https://www.mimuw.edu.pl/~henryk/",
    "elsevier-pdf": "https://api.elsevier.com/content/article/pii/S0040938308000207?httpAccept=application/pdf",
    "elsevier-plain": "https://api.elsevier.com/content/article/pii/S0040938308000207?httpAccept=text/plain",
    "elsevier-main": "https://pdf.sciencedirectassets.com/272116/1-s2.0-S0040938308X00047/1-s2.0-S0040938308000207/main.pdf",
}


def one(item):
    key, url = item
    meta, body = fetch(url)
    if body.startswith("{"):
        try:
            data = json.loads(body)
            if key == "openalex":
                meta["locations"] = data.get("locations")
            elif key == "crossref":
                meta["links"] = data["message"].get("link")
                meta["relations"] = data["message"].get("relation")
            else:
                meta["data"] = data
        except ValueError:
            meta["body_prefix"] = body[:800]
    else:
        meta["body_prefix"] = body[:1000]
        meta["hrefs"] = re.findall(r'href=["\x27]([^"\x27]+)', body)[:80]
    return key, meta


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        data = dict(pool.map(one, URLS.items()))
    (HERE / "locations.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))
