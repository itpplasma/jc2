#!/usr/bin/env python3
"""Last bounded public author/archival retrieval probes; no PDF persistence."""
import concurrent.futures
import json
from retrieve import HERE, fetch

URLS = {
    "author-jacob": "https://www.mimuw.edu.pl/~zoladek/jacob.pdf",
    "author-jacobian": "https://www.mimuw.edu.pl/~zoladek/jacobian.pdf",
    "author-newton": "https://www.mimuw.edu.pl/~zoladek/newton.pdf",
    "author-jac": "https://www.mimuw.edu.pl/~zoladek/jac.pdf",
    "archive-pdf": "https://web.archive.org/cdx/search/cdx?url=www.sciencedirect.com/science/article/pii/S0040938308000207/pdf&output=json&filter=mimetype:application/pdf&collapse=digest&filter=statuscode:200",
    "ggv-accepted": "https://arxiv.org/pdf/1401.1784v4",
}


def one(item):
    key, url = item
    meta, text = fetch(url)
    if meta.get("pdf_pages"):
        # Only report the relevant locator, not the complete article text.
        for word in ["6.12", "flawed", "4.10"]:
            pos = text.lower().find(word)
            if pos >= 0:
                meta[word+"_page"] = text[:pos].count("\f")+1
                print(key, word, text[max(0,pos-350):pos+1800])
    else:
        meta["body_prefix"] = text[:1000]
    return key, meta


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        data = dict(pool.map(one,URLS.items()))
    (HERE/"final-probes.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))
