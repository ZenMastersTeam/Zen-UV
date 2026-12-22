"""Build search metadata and static help links without fetching anything."""
import os
from pathlib import Path
import re
from urllib.parse import urljoin

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.plugins import event_priority


def read_yaml(name):
    return yaml.safe_load(Path(__file__).with_name(name).read_text(encoding="utf-8"))


@event_priority(-50)  # mike has already appended the version to site_url.
def on_config(config):
    version = os.getenv("MIKE_DOCS_VERSION")
    if not version and config.site_url.startswith("https://"):
        config.site_url = urljoin(config.site_url, "latest/")
    elif version and f"Zen UV {version} for Blender" == config.site_name:
        # Only the numbered copy of the active manual duplicates latest.
        config.site_url = urljoin(config.site_url.rstrip("/") + "/", "../latest/")

    config.extra["manual_pages"] = read_yaml("pages.yml")
    config.extra["release_notes"] = read_yaml("releases.yml")


def on_page_context(context, page, config, nav):
    key = page.file.src_uri.removesuffix(".md")
    data = config.extra["manual_pages"].get(key, {})
    title = data.get("title", page.title)
    description = data.get("description", page.meta.get("description"))
    release = re.match(r"Version ([0-9.]+)", page.title)
    if key.startswith("changelog/") and release:
        version = release[1]
        title = f"Zen UV {version} Release Notes"
        change = config.extra["release_notes"].get(version)
        if change:
            description = f"Read the Zen UV {version} release notes for Blender, including {change}."
        else:
            description = f"Review the changes and fixes in Zen UV {version} for Blender before updating."
    elif "Zen UV" not in title:
        title += " | Zen UV for Blender" if "Blender" not in title else " | Zen UV"

    by_path = {p.file.src_uri: p for p in nav.pages}
    related = []
    for target in data.get("guides", []):
        guide = by_path.get(target + ".md")
        if guide is None or guide is page:
            raise PluginError(f"Invalid related guide in {key}: {target}")
        related.append((guide.url, guide.title))

    context.update(
        manual_title=title,
        manual_description=description or f"Learn about {page.title} in the Zen UV manual for Blender.",
        manual_links=data,
        related_guides=related,
    )
