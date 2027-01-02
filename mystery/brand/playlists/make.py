"""Playlist covers: drawn with the rest of the channel art by tools/brand_identity/build.py (the old layout is in brand/archive/2026-12/playlists)."""
import os
import subprocess
import sys

sys.exit(subprocess.call([sys.executable, "-B", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "brand_identity", "build.py"), *sys.argv[1:]]))
