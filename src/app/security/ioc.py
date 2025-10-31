
import re
from typing import Iterable

IOC_REGEX = {
    "ipv4": re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b"),
    "domain": re.compile(r"\b(?:(?!-)[A-Za-z0-9-]{1,63}(?<!-)\.)+[A-Za-z]{2,63}\b"),
    "hash_md5": re.compile(r"\b[a-fA-F0-9]{32}\b"),
    "hash_sha1": re.compile(r"\b[a-fA-F0-9]{40}\b"),
    "hash_sha256": re.compile(r"\b[a-fA-F0-9]{64}\b"),
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}

def extract_iocs(text: str) -> dict[str, list[str]]:
    found: dict[str, set[str]] = {k: set() for k in IOC_REGEX}
    for kind, rx in IOC_REGEX.items():
        for m in rx.finditer(text):
            found[kind].add(m.group(0))
    return {k: sorted(v) for k, v in found.items()}

def extract_iocs_from_lines(lines: Iterable[str]) -> dict[str, list[str]]:
    text = "\n".join(lines)
    return extract_iocs(text)
