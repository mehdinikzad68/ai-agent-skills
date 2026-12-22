#!/usr/bin/env python3
"""Adapt Graphify's pinned HTML template without rewriting its graph data."""

import argparse
import re
from pathlib import Path

REPLACEMENTS = {
    "try { pref = localStorage.getItem('graphify-theme'); } catch (e) {}": "try { pref = window.__graphifyThemePreference || null; } catch (e) {}",
    "try { p = localStorage.getItem(THEME_KEY); } catch (e) {}": "try { p = window.__graphifyThemePreference || null; } catch (e) {}",
    "try { localStorage.setItem(THEME_KEY, pref); } catch (e) {}": "try { window.__graphifyThemePreference = pref; } catch (e) {}",
}
RESPONSIVE_STYLE = """<meta name="viewport" content="width=device-width, initial-scale=1">
<style id="computer-graphify-layout">
  #graph { min-width: 0; }
  @media (max-width: 720px) {
    body { flex-direction: column; height: 100dvh; }
    #graph { flex: 1 1 auto; min-height: 45dvh; width: 100%; }
    #sidebar { flex: 0 0 45dvh; width: 100%; overflow-y: auto;
               border-left: 0; border-top: 1px solid var(--border); }
    #legend-wrap { flex: 0 0 auto; overflow-y: visible; }
    #search-wrap, #theme-wrap, #info-panel, #stats { flex-shrink: 0; }
  }
</style>
"""


def prepare_preview(source: Path, destination: Path) -> None:
    if source.resolve() == destination.resolve():
        raise ValueError("Write a separate preview copy; preserve the original export.")
    text = source.read_text(encoding="utf-8")
    for original, replacement in REPLACEMENTS.items():
        # Anchoring to a complete statement avoids touching source labels or JSON.
        pattern = re.compile(r"(?m)^([ \t]*)" + re.escape(original) + r"$")
        text, count = pattern.subn(lambda match: match[1] + replacement, text)
        if count != 1:
            raise ValueError(
                "Unexpected Graphify theme template; do not adapt blindly."
            )
    if text.count("</head>") != 1:
        raise ValueError("Expected one HTML head.")
    text = text.replace("</head>", RESPONSIVE_STYLE + "</head>", 1)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    arguments = parser.parse_args()
    prepare_preview(arguments.source, arguments.destination)


if __name__ == "__main__":
    main()
