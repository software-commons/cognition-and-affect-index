"""Join private, digest-checked abstract batches by exact edition without reranking."""
from hashlib import sha256
import json


def abstracts(cache, receipts):
    result = {}
    for line in receipts.read_bytes().splitlines():
        event = json.loads(line)
        if not event["file"].removesuffix(".json").isdecimal():
            raise ValueError("invalid batch name")
        raw = (cache / "enrichment" / event["file"]).read_bytes()
        if sha256(raw).hexdigest() != event["sha256"]:
            raise ValueError("abstract batch changed")
        for row in json.loads(raw)["results"]:
            code = row["id"].split("/")[-1]
            words = row["abstract_inverted_index"] or {}
            tokens = sorted((pos, word) for word, offsets in words.items() for pos in offsets)
            result[code] = (row, " ".join(word for _, word in tokens))
    return result


def enrich(data, extra):
    code = data["id"].split("/")[-1]
    if code not in extra:
        return data
    row, abstract = extra[code]
    if any(data.get(k) != row.get(k) for k in ("title", "doi", "publication_date")):
        raise ValueError("edition drift " + code)
    return dict(data, abstract=abstract)
