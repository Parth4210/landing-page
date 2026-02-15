VS Code IntelliSense: apply global settings

This repository includes a helper script to safely merge recommended
IntelliSense-related settings into your global VS Code `settings.json`.

Why: If IntelliSense is not appearing for HTML/CSS/JS, this script will add
non-destructive defaults to common VS Code user settings locations.

How to run (one-time):

```bash
python3 scripts/apply_vscode_settings.py
```

What the script does:
- Searches common VS Code user settings locations (local, Insiders, server)
- Backs up any existing `settings.json` to `settings.json.bak.YYYYMMDDHHMMSS`
- Merges recommended IntelliSense settings without overwriting existing keys

If you'd like, I can run the script for you now (I will not overwrite
existing settings; a backup will be created). Or you can run it locally.
