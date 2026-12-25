#!/usr/bin/env python3
"""Look for warning signs in a link without opening it.

Works offline, using only the Python standard library.
Usage: python3 check_link.py 'https://example.com' ['another link' ...]
"""
import ipaddress
import json
import re
import sys
from urllib.parse import urlsplit

# Common targets and their real domains. Extend this for your country.
BRANDS = {
    "amazon": {"amazon.com", "amazon.co.uk", "amazon.ca", "amazon.de", "amazon.in",
               "amazon.com.au", "amazon.co.jp", "amazon.com.br", "amazon.com.mx",
               "amazon.fr", "amazon.it", "amazon.es", "amazon.nl"},
    "apple": {"apple.com"},
    "chase": {"chase.com"},
    "coinbase": {"coinbase.com"},
    "facebook": {"facebook.com"},
    "fedex": {"fedex.com"},
    "google": {"google.com", "google.co.uk", "google.ca", "google.de", "google.fr",
               "google.es", "google.it", "google.co.in", "google.com.au",
               "google.co.jp", "google.com.br", "google.com.mx"},
    "instagram": {"instagram.com"},
    "microsoft": {"microsoft.com"},
    "netflix": {"netflix.com"},
    "paypal": {"paypal.com", "paypal.me"},
    "roblox": {"roblox.com"},
    "usps": {"usps.com"},
    "venmo": {"venmo.com"},
    "whatsapp": {"whatsapp.com"},
}
SHORTENERS = {"bit.ly", "cutt.ly", "goo.gl", "is.gd", "ow.ly", "rb.gy",
              "rebrand.ly", "t.co", "t.ly", "tinyurl.com"}
# Small subset of the Public Suffix List, enough for common addresses.
TWO_PART_SUFFIXES = {"co.uk", "org.uk", "gov.uk", "ac.uk", "com.au", "co.in",
                     "co.nz", "co.jp", "com.br", "co.za", "com.mx"}
LOOKALIKES = str.maketrans("013457", "oleast")


def site_of(host):
    """Return the part of a hostname that someone actually registers."""
    labels = host.split(".")
    size = 3 if ".".join(labels[-2:]) in TWO_PART_SUFFIXES else 2
    return ".".join(labels[-size:])


def check(link):
    """Return the real site and a list of warnings for one link."""
    link = link.strip()
    if not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*://", link):
        link = "https://" + link
    try:
        parts = urlsplit(link)
        host = (parts.hostname or "").rstrip(".")
    except ValueError:
        host = ""
    if not host:
        return {"site": None, "warnings": ["This is not a readable web address."]}

    warnings = []
    if parts.scheme not in ("http", "https"):
        warnings.append(f"Unusual link type: {parts.scheme}.")
    if parts.scheme == "http":
        warnings.append("The connection is not encrypted (http).")
    if parts.username is not None:
        warnings.append("Text before an @ sign can disguise the real site.")

    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        warnings.append("Uses a raw number address instead of a name.")
        return {"site": host, "warnings": warnings}

    site = site_of(host)
    if not host.isascii() or "xn--" in host:
        warnings.append("Has non-English characters, which can imitate normal letters.")
    if site in SHORTENERS:
        warnings.append("Shortened link: the real destination is hidden.")
    if host.count(".") - site.count(".") >= 3:
        warnings.append("Has many subdomains, which can bury the real site name.")

    words = set(re.split(r"[.-]", host))
    plain_words = {word.translate(LOOKALIKES) for word in words}
    for brand, real_sites in BRANDS.items():
        if site in real_sites:
            continue
        if brand in words:
            warnings.append(f"Mentions {brand}, but the site is {site}.")
        elif brand in plain_words:
            warnings.append(f"Uses numbers to imitate the name {brand}.")
    return {"site": site, "warnings": warnings}


def main(links):
    if not links:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    print(json.dumps({
        "results": [{"link": link, **check(link)} for link in links],
        "note": "No warnings does not mean a link is safe.",
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
