#!/usr/bin/env python3
"""Generate root llms.txt from this checkout's sitemap.xml and real HTML pages.

The embedded draft is owner-approved business copy: facts, pricing, descriptions,
section order and core selections remain editorial, not scraped marketing text.
Only dedicated locations expand, using sitemap + hub main links + location H1s.
Privacy/terms are the two explicit Optional noindex/missing-canonical exceptions.
No network, dependencies, subprocesses or models are used. The separately managed
Cloudflare Pages build command is: python3 tools/generate-llms.py
This script does not configure deployment or commit output. --check never writes.
"""

import argparse
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://callontheway.com"
APPROVED = """# On The Way Heating & Air

> On The Way Heating & Air is an HVAC company based in Lutz, Florida, providing air conditioning, heating, and indoor air quality services.

Address: 18711 N Dale Mabry Hwy, Suite 7, Lutz, Florida 33548. Phone: (813) 922-2209. The standard diagnostic is $89, waived with a completed repair; repair costs are separate. Replacement estimates are free.

## Start here

- [Home](https://callontheway.com/): Business overview and service information.
- [Pricing](https://callontheway.com/pricing.html): Diagnostic pricing, replacement estimates, and Comfort Club plans.
- [Contact and request service](https://callontheway.com/pages/contact.html): Contact details and the service request form.
- [Frequently asked questions](https://callontheway.com/faq.html): Answers about services, diagnostics, estimates, and membership.

## Air conditioning

- [Air conditioning services](https://callontheway.com/pages/services/ac/index.html): Overview of cooling services.
- [Air conditioning repair](https://callontheway.com/pages/services/ac/air-conditioning-repair.html): AC diagnosis and repair.
- [AC installation](https://callontheway.com/pages/services/ac/ac-installation.html): New air conditioning system installation.
- [AC replacement](https://callontheway.com/pages/services/ac/ac-replacement.html): Replacing an existing air conditioning system.
- [AC maintenance](https://callontheway.com/pages/services/ac/ac-maintenance.html): Routine air conditioning maintenance.

## Heating

- [Heating services](https://callontheway.com/pages/services/heating/index.html): Overview of heating services.
- [Furnace repair](https://callontheway.com/pages/services/heating/furnace-repair.html): Gas and electric furnace repair.
- [Heat Pump repair](https://callontheway.com/pages/services/heating/heat-pump-repair.html): Heat Pump diagnosis and repair.
- [Heat Pump installation](https://callontheway.com/pages/services/heating/heat-pump-installation.html): New Heat Pump system installation.
- [Heating Tune-Up](https://callontheway.com/pages/services/heating/heating-tune-up.html): Heating system maintenance.

## Indoor air quality

- [Indoor air quality services](https://callontheway.com/pages/services/air-quality/index.html): Overview of air quality and ductwork services.
- [Air purifier installation](https://callontheway.com/pages/services/air-quality/air-purifier-installation.html): Whole-home air purifier installation.
- [UV light installation](https://callontheway.com/pages/services/air-quality/uv-light-installation.html): HVAC UV light installation.
- [Whole-home dehumidifier installation](https://callontheway.com/pages/services/air-quality/whole-home-dehumidifier-installation.html): Whole-home humidity control equipment.
- [Duct sealing](https://callontheway.com/pages/services/air-quality/duct-sealing.html): Sealing leaks in existing ductwork.

## Areas we serve

- [Service locations](https://callontheway.com/pages/locations/index.html): Published service location directory.
- [Lutz](https://callontheway.com/pages/locations/lutz.html): AC repair and HVAC services in Lutz.
- [Wesley Chapel](https://callontheway.com/pages/locations/wesley-chapel.html): AC repair and HVAC services in Wesley Chapel.
- [Carrollwood](https://callontheway.com/pages/locations/carrollwood.html): AC repair and HVAC services in Carrollwood.
- [New Tampa](https://callontheway.com/pages/locations/new-tampa.html): AC repair and HVAC services in New Tampa.
- [Land O' Lakes](https://callontheway.com/pages/locations/land-o-lakes.html): AC repair and HVAC services in Land O' Lakes.
- [Seminole Heights](https://callontheway.com/pages/locations/seminole-heights.html): AC repair and HVAC services in Seminole Heights.
- [Temple Terrace](https://callontheway.com/pages/locations/temple-terrace.html): AC repair and HVAC services in Temple Terrace.
- [East Tampa](https://callontheway.com/pages/locations/east-tampa.html): AC repair and HVAC services in East Tampa.
- [University Area](https://callontheway.com/pages/locations/university-area.html): AC repair and HVAC services in University Area.
- [Northdale](https://callontheway.com/pages/locations/northdale.html): AC repair and HVAC services in Northdale.
- [Spring Hill](https://callontheway.com/pages/locations/spring-hill.html): AC repair and HVAC services in Spring Hill.
- [Dade City](https://callontheway.com/pages/locations/dade-city.html): AC repair and HVAC services in Dade City.
- [Zephyrhills](https://callontheway.com/pages/locations/zephyrhills.html): AC repair and HVAC services in Zephyrhills.

## Learning center

- [HVAC Learning Center](https://callontheway.com/pages/learning-center/index.html): Guides to HVAC repairs, replacement, equipment, and maintenance.
- [Choosing an AC filter](https://callontheway.com/pages/learning-center/choose-ac-filter-tampa.html): Filter fit, MERV ratings, and airflow compatibility.
- [Heat Pump vs. central AC](https://callontheway.com/pages/learning-center/heat-pump-vs-central-ac-florida.html): Comparing cooling and heating system options.
- [AC replacement quote checklist](https://callontheway.com/pages/learning-center/ac-replacement-quote-tampa-checklist.html): Questions about equipment, sizing, scope, permits, and warranties.

## Optional

- [Privacy policy](https://callontheway.com/privacy-policy.html): Website privacy information.
- [Terms and conditions](https://callontheway.com/terms-and-conditions.html): Website terms of use.
"""

# Stable main H1s identify core pages, including unambiguous future relocations.
HEADINGS = {
    "Home": "5-Star Rated AC Repair in Tampa & Surrounding Areas",
    "Pricing": "Transparent HVAC Pricing",
    "Contact and request service": "Contact Us",
    "Frequently asked questions": "Frequently Asked Questions",
    "Air conditioning services": "Air Conditioning Services",
    "Air conditioning repair": "Air Conditioning Repair in Tampa, Florida",
    "AC installation": "AC Installation in Tampa, Florida",
    "AC replacement": "AC Replacement in Tampa, Florida",
    "AC maintenance": "AC Maintenance in Tampa, Florida",
    "Heating services": "Heating Services",
    "Furnace repair": "Furnace Repair in Tampa, Florida",
    "Heat Pump repair": "Heat Pump Repair in Tampa, Florida",
    "Heat Pump installation": "Heat Pump Installation in Tampa, Florida",
    "Heating Tune-Up": "Heating Tune-Up in Tampa, Florida",
    "Indoor air quality services": "Indoor Air Quality Services",
    "Air purifier installation": "Air Purifier Installation in Tampa, Florida",
    "UV light installation": "UV Light Installation in Tampa, Florida",
    "Whole-home dehumidifier installation": "Whole-Home Dehumidifier Installation in Tampa, Florida",
    "Duct sealing": "Duct Sealing in Tampa, Florida",
    "Service locations": "Our Service Locations",
    "HVAC Learning Center": "The HVAC Learning Center",
    "Choosing an AC filter": "How to Choose an AC Filter for Your Tampa Home",
    "Heat Pump vs. central AC": "Heat Pump vs. Central AC for Florida Homes: Which Should You Choose?",
    "AC replacement quote checklist": "7 Questions to Ask Before Signing an AC Replacement Quote in Tampa",
    "Privacy policy": "Privacy Policy",
    "Terms and conditions": "Terms & Conditions",
}
HUBS = {"Air conditioning services", "Heating services", "Indoor air quality services",
        "Service locations", "HVAC Learning Center"}
OPTIONAL = {"Privacy policy", "Terms and conditions"}
ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\): (.+)$", re.M)


class Error(ValueError):
    """Unsafe or ambiguous input: leave the existing output untouched."""


def warn(message):
    print(f"Warning: {message}", file=sys.stderr)


def site_url(raw, base=None):
    """Allow ordinary relative HTML links, but never an escape above site root."""
    if not raw or re.search(r"[\s\\%?#<>\[\]()]", raw) or any(ord(c) < 32 for c in raw):
        raise Error(f"unsafe URL: {raw!r}")
    try:
        parts = urlsplit(raw)
    except ValueError as exc:
        raise Error(f"invalid URL: {raw!r}") from exc
    if parts.scheme or parts.netloc:
        if parts.scheme != "https" or parts.netloc != "callontheway.com":
            raise Error(f"cross-origin URL: {raw!r}")
    elif base is None or raw.startswith("//"):
        raise Error(f"expected absolute site URL: {raw!r}")
    path = parts.path
    if "//" in path:
        raise Error(f"non-normal URL path: {raw!r}")
    stack = [] if path.startswith("/") else urlsplit(base or ORIGIN).path.split("/")[1:-1]
    for part in path.split("/"):
        if part in (".", ".."):
            if path.startswith("/") or not stack:
                raise Error(f"path traversal: {raw!r}")
            if part == "..":
                stack.pop()
        elif part:
            stack.append(part)
    return urljoin(base or ORIGIN, raw)


def key(url):
    path = urlsplit(url).path
    if path.endswith("/index.html"):
        path = path[:-10]
    elif path.endswith(".html"):
        path = path[:-5]
    return path.rstrip("/") or "/"


def contained(path):
    if not path.resolve().is_relative_to(ROOT):
        raise Error(f"symlink path escapes checkout: {path}")
    return path


def source(url):
    stem = key(url).lstrip("/")
    paths = [ROOT / "index.html"] if not stem else [ROOT / stem, ROOT / (stem + ".html"), ROOT / stem / "index.html"]
    files = {contained(p).resolve() for p in paths if contained(p).is_file()}
    if len(files) > 1:
        raise Error(f"ambiguous local routing: {url}")
    return next(iter(files), None)


class Page(HTMLParser):
    """Collect visible body/main headings and links, never navigation or scripts."""
    VOID = set("area base br col embed hr img input link meta param source track wbr".split())
    EXCLUDE = set("header nav footer aside script style template noscript".split())

    def __init__(self, path, url):
        super().__init__(convert_charrefs=True)
        self.path, self.url = path, url
        self.stack, self.headings, self.links, self.canonicals = [], [], [], []
        self.mains = self.bodies = 0
        self.noindex = self.refresh = self.base = False
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = {name: value or "" for name, value in attrs}
        tags = [item[0] for item in self.stack]
        if tag == "body":
            self.bodies += 1
        if tag == "main":
            self.mains += 1
        if "head" in tags:
            if tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
                self.canonicals.append(site_url(attrs.get("href", ""), self.url))
            if tag == "base":
                self.base = True
        if tag == "meta":
            content = attrs.get("content", "").lower()
            if attrs.get("name", "").lower() in {"robots", "googlebot", "bingbot"}:
                self.noindex |= bool({"noindex", "none"} & set(re.split(r"[\s,]+", content)))
            self.refresh |= attrs.get("http-equiv", "").lower() == "refresh"
        blocked = (bool(self.stack and self.stack[-1][1]) or tag in self.EXCLUDE
                   or attrs.get("role", "").lower() in {"navigation", "banner", "contentinfo", "complementary"}
                   or "hidden" in attrs or "inert" in attrs or attrs.get("aria-hidden") == "true"
                   or bool(re.search(r"(?:display\s*:\s*none|visibility\s*:\s*hidden)", attrs.get("style", ""), re.I)))
        heading = None
        if "body" in tags and not blocked:
            if tag == "h1":
                heading = []
                self.headings.append(("main" in tags, heading))
            if tag == "a" and attrs.get("href"):
                self.links.append(("main" in tags, attrs["href"]))
        if tag not in self.VOID:
            self.stack.append((tag, blocked, heading))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.stack and not self.stack[-1][1]:
            for _, _, heading in reversed(self.stack):
                if heading is not None:
                    heading.append(data)
                    break

    @property
    def h1s(self):
        return [" ".join("".join(text).split()) for main, text in self.headings if main or not self.mains]

    @property
    def canonical(self):
        if len(self.canonicals) > 1:
            raise Error(f"multiple canonical declarations: {self.url}")
        return self.canonicals[0] if self.canonicals else None

    def problem(self, expected=None, optional=False):
        if self.bodies != 1 or self.mains > 1 or self.base:
            return "invalid body/main structure or unsupported base element"
        if self.refresh or (self.noindex and not optional):
            return "redirect/meta-refresh or noindex page"
        if len(self.h1s) != 1 or (expected is not None and self.h1s != [expected]):
            return "missing, multiple, or unexpected main H1"
        if not self.canonical and not optional:
            return "missing canonical"
        if self.canonical and key(self.canonical) != key(self.url):
            return "alias/non-equivalent canonical"
        return None

    def main_links(self):
        # Only fall back to visible body content when there is no main element;
        # header/nav/footer/aside and hidden content remain excluded either way.
        return [href for main, href in self.links if main or not self.mains]


def sitemap():
    data = contained(ROOT / "sitemap.xml").read_bytes()
    if b"<!DOCTYPE" in data.upper() or b"<!ENTITY" in data.upper():
        raise Error("sitemap DTD/entities are not supported")
    tree = ET.fromstring(data)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    if tree.tag != ns + "urlset":
        raise Error("sitemap must be a standard urlset")
    groups = {}
    for node in tree:
        locs = node.findall(ns + "loc")
        if node.tag != ns + "url" or len(locs) != 1 or list(locs[0]):
            raise Error("invalid sitemap URL entry")
        url = site_url((locs[0].text or "").strip())
        groups.setdefault(key(url), set()).add(url)
    if not groups:
        raise Error("empty sitemap")
    return groups


class Site:
    def __init__(self):
        self.groups = sitemap()
        self.cache = {}

    def page(self, url):
        if url not in self.cache:
            path = source(url)
            self.cache[url] = Page(path, url) if path else None
        return self.cache[url]

    def choose(self, urls, preferred):
        if preferred in urls:
            return preferred
        if len(urls) == 1:
            return next(iter(urls))
        canonicals = {self.page(u).canonical for u in urls if self.page(u)} & set(urls)
        if len(canonicals) == 1:
            return canonicals.pop()
        raise Error(f"ambiguous sitemap equivalents for {preferred}: {sorted(urls)}")

    def core(self, label, original, critical, optional):
        expected = HEADINGS[label]
        old = self.page(original)
        target_key = key(original)
        if old and old.canonical and key(old.canonical) != target_key:
            target_key = key(old.canonical)  # Explicit site-provided move, not a guessed slug.
        urls = self.groups.get(target_key, set())
        if not urls and target_key == key(original):
            # A stable exact main H1 is the only fallback for a moved core page.
            matches = {}
            for group_key, candidates in sorted(self.groups.items()):
                for url in sorted(candidates):
                    page = self.page(url)
                    if page and not page.problem(expected, optional):
                        matches[group_key] = candidates
                        break
            if len(matches) > 1:
                raise Error(f"ambiguous relocation for {label}: {sorted(matches)}")
            urls = next(iter(matches.values()), set())
        url = self.choose(urls, original) if urls else None
        page = self.page(url) if url else None
        # Stable curated URLs may receive ordinary SEO H1 edits. Exact historical
        # H1 matching is only for discovering an otherwise-unmapped relocation.
        problem = page.problem(optional=optional) if page else "not in sitemap or missing source HTML"
        if problem:
            message = f"{label}: {problem} ({url or original})"
            if critical:
                raise Error(message)
            warn(f"omitting {message}")
            return None
        if url != original:
            warn(f"mapped {label}: {original} -> {url}")
        return url

    def locations(self, hub_url, previous):
        found, seen, cities = [], set(), set()
        hub_path = urlsplit(hub_url).path
        family = hub_path if hub_path.endswith("/") else hub_path.rsplit("/", 1)[0] + "/"
        families = {"/pages/locations/"} | ({family} if family != "/" else set())
        for href in self.page(hub_url).main_links():
            if href.startswith(("tel:", "mailto:", "#")):
                continue
            try:
                linked = site_url(href, hub_url)
            except Error as exc:
                warn(f"excluding hub link: {exc}")
                continue
            group_key = key(linked)
            if group_key == key(hub_url) or group_key in seen:
                continue
            seen.add(group_key)
            # The service repair H1 also matches this pattern: only a dedicated
            # location family (including an explicitly relocated hub) is eligible.
            path = urlsplit(linked).path
            if (not any(path.startswith(prefix) for prefix in families)
                    or path.startswith(("/blog/", "/pages/learning-center/", "/pages/services/"))):
                continue
            urls = self.groups.get(group_key, set())
            if not urls:
                warn(f"excluding hub link absent from sitemap: {linked}")
                continue
            url = self.choose(urls, linked)
            page = self.page(url)
            if not page:
                warn(f"excluding hub link with missing HTML: {url}")
                continue
            match = re.fullmatch(r"AC Repair in ([^,\n]+), Florida", page.h1s[0]) if len(page.h1s) == 1 else None
            if not match:
                continue
            problem = page.problem()
            if problem:
                warn(f"excluding location {url}: {problem}")
                continue
            city = match[1]
            if not all(c.isalpha() or c in " '-’." for c in city) or not any(c.isalpha() for c in city):
                raise Error(f"invalid location name in H1: {city!r}")
            if city in cities:
                raise Error(f"ambiguous duplicate location H1: {city}")
            cities.add(city)
            found.append((city, url, f"AC repair and HVAC services in {city}."))
        for city in sorted(previous - cities):
            warn(f"removed dedicated location: {city} (requires sitemap, hub main link and genuine HTML/H1)")
        if not found:
            raise Error("no genuine dedicated locations remain")
        return found


def sections(text):
    parts = text.split("\n## ")
    return parts[0], [(part.split("\n", 1)[0], ENTRY.findall(part)) for part in parts[1:]]


def generate(target):
    intro, approved_sections = sections(APPROVED)
    baseline = {label for name, rows in approved_sections if name == "Areas we serve" for label, _, _ in rows[1:]}
    if target.exists():
        _, previous_sections = sections(target.read_text(encoding="utf-8"))
        baseline.update(label for name, rows in previous_sections if name == "Areas we serve" for label, _, _ in rows[1:])
    site, output, used = Site(), [intro.rstrip()], set()
    count = location_count = 0
    for name, rows in approved_sections:
        entries = []
        for label, original, description in rows:
            if name == "Areas we serve" and label != "Service locations":
                continue
            url = site.core(label, original, name == "Start here" or label in HUBS, label in OPTIONAL)
            if url:
                entries.append((label, url, description))
                if name == "Areas we serve":
                    locations = site.locations(url, baseline)
                    location_count = len(locations)
                    entries.extend(locations)
        if not entries:
            raise Error(f"required section is empty: {name}")
        lines = []
        for label, url, description in entries:
            if key(url) in used:
                raise Error(f"duplicate output target: {url}")
            used.add(key(url))
            lines.append(f"- [{label}]({url}): {description}")
        count += len(lines)
        output.append(f"## {name}\n\n" + "\n".join(lines))
    if count >= 60:
        raise Error(f"{count} links exceeds the under-60 limit; editorial review required (nothing truncated)")
    return ("\n\n".join(output) + "\n").encode("utf-8"), count, location_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if committed llms.txt is missing or stale; do not write")
    args = parser.parse_args()
    target = ROOT / "llms.txt"
    try:
        if target.is_symlink():
            raise Error("llms.txt must not be a symlink")
        content, count, locations = generate(target)
        if args.check:
            if not target.exists() or target.read_bytes() != content:
                raise Error("llms.txt is missing or stale; run python3 tools/generate-llms.py")
        else:
            # Validate everything before creating the temporary atomic-write file.
            fd, temporary = tempfile.mkstemp(dir=ROOT, prefix=".llms.txt.", suffix=".tmp")
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(content)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.chmod(temporary, 0o644)
                os.replace(temporary, target)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
        print(f"{'Checked' if args.check else 'Generated'} llms.txt: {count} links; {locations} dedicated locations")
        return 0
    except (Error, OSError, UnicodeError, ET.ParseError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
