#!/usr/bin/env python3
"""
Safe merger for VS Code user `settings.json` to enable common IntelliSense settings.

Usage: python3 scripts/apply_vscode_settings.py

The script searches common VS Code user settings locations, backs up any
existing `settings.json`, and merges recommended settings without overwriting
the user's existing preferences.
"""
import json
import os
import shutil
from datetime import datetime


RECOMMENDED = {
    "editor.quickSuggestions": {"other": True, "comments": False, "strings": True},
    "editor.suggestOnTriggerCharacters": True,
    "editor.suggest.showWords": True,
    "editor.wordBasedSuggestions": True,
    "javascript.suggest.enabled": True,
    "typescript.suggest.enabled": True,
    "css.validate": True,
    "html.validate.scripts": True,
    "emmet.includeLanguages": {"javascript": "javascript", "plaintext": "html"},
    "files.associations": {"*.html": "html"}
}


def deep_merge(base, extra):
    """Merge keys from extra into base without overwriting existing values.

    For dict values, merge recursively. For other types, do not overwrite.
    """
    for k, v in extra.items():
        if k in base:
            if isinstance(base[k], dict) and isinstance(v, dict):
                deep_merge(base[k], v)
            # otherwise keep existing user's value
        else:
            base[k] = v


def find_candidate_paths():
    home = os.path.expanduser("~")
    candidates = [
        os.path.join(home, ".config", "Code", "User", "settings.json"),
        os.path.join(home, ".config", "Code - Insiders", "User", "settings.json"),
        os.path.join(home, ".config", "Code - OSS", "User", "settings.json"),
        os.path.join(home, ".vscode", "data", "User", "settings.json"),
        os.path.join(home, ".vscode-server", "data", "User", "settings.json"),
        os.path.join(home, ".vscode-server", "data", "Machine", "settings.json"),
    ]
    return candidates


def backup_file(path):
    if not os.path.exists(path):
        return None
    ts = datetime.now().strftime("%Y%m%d%H%M%S")
    bk = f"{path}.bak.{ts}"
    shutil.copy2(path, bk)
    return bk


def ensure_parent(path):
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)


def merge_into(path):
    ensure_parent(path)
    existing = {}
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                existing = json.load(f)
        except Exception:
            existing = {}
        backup = backup_file(path)
        if backup:
            print(f"Backed up existing settings to: {backup}")

    deep_merge(existing, RECOMMENDED)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, sort_keys=True)
    print(f"Wrote merged settings to: {path}")


def main():
    candidates = find_candidate_paths()
    found = [p for p in candidates if os.path.exists(p)]

    if not found:
        # Choose default path to create
        default = candidates[0]
        print("No existing VS Code user settings found. Creating at:", default)
        merge_into(default)
        return

    print("Found existing settings at:")
    for p in found:
        print(" -", p)

    for p in found:
        merge_into(p)


if __name__ == "__main__":
    main()
