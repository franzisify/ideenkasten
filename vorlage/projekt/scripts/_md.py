"""Gemeinsame Helfer für die Markdown-Scripts (nur Standardbibliothek)."""
import os
import re
import subprocess


def zum_repo_root():
    """Alle Pfade gelten relativ zum Git-Root, egal von wo das Script läuft."""
    try:
        root = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                              text=True, check=True).stdout.strip()
        os.chdir(root)
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass


def ueberschriften(zeilen):
    """Liefert (zeilenindex, ebene, text) für alle Überschriften außerhalb von Codeblöcken."""
    im_code = False
    for i, z in enumerate(zeilen):
        if z.startswith("```"):
            im_code = not im_code
            continue
        m = None if im_code else re.match(r"^(#{1,6}) (.+?)\s*#*\s*$", z)
        if m:
            yield i, len(m.group(1)), m.group(2)
