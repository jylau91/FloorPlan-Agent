#!/usr/bin/env python3
"""
Setup and validation script for the Strava MCP connector.

The Strava MCP is a remote HTTP server at https://mcp.strava.com/mcp
configured in .claude/settings.json. Authentication is handled via OAuth
when Claude Code first connects -- no API key is stored here.

Usage:
    python3 setup_strava_mcp.py           # Check configuration status
    python3 setup_strava_mcp.py --check   # Same as above
    python3 setup_strava_mcp.py --add     # Write MCP entry to settings.json
    python3 setup_strava_mcp.py --remove  # Remove MCP entry from settings.json
    python3 setup_strava_mcp.py --help    # Show usage
"""

import json
import sys
from pathlib import Path

MCP_NAME = "strava"
MCP_URL = "https://mcp.strava.com/mcp"

# Check both project-level and global settings
PROJECT_SETTINGS = Path(__file__).parent.parent.parent / "settings.json"
GLOBAL_SETTINGS = Path.home() / ".claude" / "settings.json"


def load_settings(path: Path) -> dict:
    if not path.exists():
        return {}
    with open(path) as f:
        return json.load(f)


def save_settings(path: Path, settings: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(settings, f, indent=2)
    print(f"Saved: {path}")


def find_strava_config() -> tuple[Path | None, dict | None]:
    for path in (PROJECT_SETTINGS, GLOBAL_SETTINGS):
        settings = load_settings(path)
        if MCP_NAME in settings.get("mcpServers", {}):
            return path, settings
    return None, None


def check_setup() -> bool:
    print("Strava MCP -- Configuration Check")
    print("=" * 40)

    found_path, settings = find_strava_config()

    if found_path is None:
        print(f"  [FAIL] '{MCP_NAME}' not found in project or global settings.")
        print(f"\n  Run: python3 {Path(__file__).name} --add")
        return False

    mcp = settings["mcpServers"][MCP_NAME]
    url = mcp.get("url", "(missing)")

    print(f"  [PASS] MCP server '{MCP_NAME}' configured in: {found_path}")
    print(f"  [PASS] URL: {url}")

    if url == MCP_URL:
        print(f"  [PASS] URL matches official Strava MCP endpoint")
    else:
        print(f"  [WARN] URL differs from expected: {MCP_URL}")

    print()
    print("Authorization: OAuth (handled by Claude Code on first connection)")
    print("Requirements:  Active Strava paid subscription")
    print()
    print("Status: Ready. Claude Code will prompt for OAuth on first use.")
    return True


def add_mcp(target: str = "project") -> None:
    path = PROJECT_SETTINGS if target == "project" else GLOBAL_SETTINGS
    settings = load_settings(path)
    settings.setdefault("mcpServers", {})[MCP_NAME] = {"url": MCP_URL}
    save_settings(path, settings)
    print(f"\nAdded '{MCP_NAME}' MCP server.")
    print(f"  URL: {MCP_URL}")
    print(f"\nRestart Claude Code, then authorize via OAuth when prompted.")


def remove_mcp() -> None:
    found_path, settings = find_strava_config()
    if found_path is None:
        print(f"'{MCP_NAME}' not found in any settings file.")
        return
    del settings["mcpServers"][MCP_NAME]
    save_settings(found_path, settings)
    print(f"Removed '{MCP_NAME}' from {found_path}.")


def main() -> None:
    args = sys.argv[1:]

    if "--help" in args or "-h" in args:
        print("Usage: python3 setup_strava_mcp.py [OPTIONS]")
        print()
        print("Options:")
        print("  --check          Verify configuration (default)")
        print("  --add            Add Strava MCP to project settings.json")
        print("  --add-global     Add Strava MCP to ~/.claude/settings.json")
        print("  --remove         Remove Strava MCP from settings")
        print("  --help, -h       Show this message")
        print()
        print(f"MCP URL: {MCP_URL}")
        print("Docs:    https://support.strava.com/hc/en-us/articles/46190267796237")
        return

    if "--remove" in args:
        remove_mcp()
    elif "--add-global" in args:
        add_mcp(target="global")
    elif "--add" in args:
        add_mcp(target="project")
    else:
        ok = check_setup()
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
