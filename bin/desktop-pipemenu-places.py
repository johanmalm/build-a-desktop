#!/usr/bin/env python3
#
# Inspired-by:
#   https://github.com/BunsenLabs/bunsen-pipemenus/blob/carbon/bin/bl-places-pipemenu
#

import argparse
import html
import os
import subprocess
import sys
from pathlib import Path

OPEN_FOLDER_CMD = "pcmanfm-qt"
DEFAULT_OPEN_CMD = "xdg-open"
TEXT_EDITOR = "featherpad"

SHOWN_DOTFILES = ['.config', '.local', '.bash_aliases', '.bashrc', '.inputrc',
                  '.profile', '.xsessionrc', '.xsession-errors']

def xml_escape(value):
    """Escape text for use in XML attributes."""
    return html.escape(str(value), quote=True).replace("&#x27;", "&apos;")

def shell_quote(value):
    """
      Quote a value for use in a POSIX shell command, then XML-escape it.
      To escape an apostrophe for the shell, we need to covert foo'bar
      to 'foo'"'"'bar'
    """
    value = str(value)
    value = value.replace("'", "'\"'\"'")
    return xml_escape(value)

def open_file(path):
    """Open a file using the configured application."""
    path = str(path)
    if os.access(path, os.X_OK):
        command = TEXT_EDITOR
    elif path.endswith(".desktop"):
        command = TEXT_EDITOR
    else:
        command = DEFAULT_OPEN_CMD
    subprocess.Popen([command, path])

def separator(label=None):
    if label is None:
        return "<separator />"
    return f'<separator label="{xml_escape(label)}" />'

def browse_item(path):
    """Generate the Browse here menu item."""
    quoted_path = shell_quote(path)
    return f"""<item label="Browse here...">
    <action name="Execute">
        <command>
         &apos;{xml_escape(OPEN_FOLDER_CMD)}&apos; &apos;{quoted_path}&apos;
        </command>
    </action>
</item>"""

def directory_item(path, name, script):
    """Generate a submenu for a directory"""
    quoted_path = shell_quote(path)
    quoted_script = shell_quote(script)
    label = xml_escape(name).replace("_", "__")
    return (
        f'<menu id="{quoted_path}" '
        f'label="{label}" '
        f'execute="&apos;{quoted_script}&apos; '
        f'&apos;{quoted_path}&apos;" />'
    )

def file_item(path, name, script):
    """Generate a menu item for a file"""
    quoted_path = shell_quote(path)
    quoted_script = shell_quote(script)
    label = xml_escape(name).replace("_", "__")
    return f"""<item label="{label}">
    <action name="Execute">
        <command>
        &apos;{quoted_script}&apos; --open &apos;{quoted_path}&apos;
        </command>
    </action>
</item>"""

def generate_menu(path):
    """Generate a labwc pipemenu for a directory"""

    path = Path(path).expanduser()

    if not path.is_dir():
        print(f"{sys.argv[0]} : {path} is not a directory", file=sys.stderr)
        sys.exit(1)

    path = str(path.resolve())

    output = ["<openbox_pipe_menu>"]
    output.extend([separator(path), browse_item(path), separator()])

    directories = []
    files = []

    entries = [
        entry for entry in Path(path).iterdir()
        if not entry.name.startswith(".")
    ]

    # Include only explicitly configured dotfiles when browsing HOME.
    if Path(path) == Path.home().resolve():
        for name in SHOWN_DOTFILES:
            candidate = Path(path) / name
            if candidate.exists() or candidate.is_symlink():
                entries.append(candidate)

    for entry in sorted(entries, key=lambda p: p.name):
        if entry.is_dir():
            directories.append(directory_item(str(entry), entry.name, sys.argv[0]))
        else:
            files.append(file_item(str(entry), entry.name, sys.argv[0]))

    output.extend(directories)
    output.extend(files)
    output.append("</openbox_pipe_menu>")
    return "\n".join(output) + "\n"

def main():
    parser = argparse.ArgumentParser(description="A labwc places pipemenu")
    parser.add_argument("--open", metavar="FILE",
                        help="Open a file with the configured application.")
    parser.add_argument("path", nargs="?", default=str(Path.home()),
                        help="Directory tree root (default: HOME).")
    args = parser.parse_args()

    if args.open:
        try:
            open_file(args.open)
        except OSError as error:
            print(f"{sys.argv[0]} : failed to open {args.open}: {error}", file=sys.stderr)
            return 1
        return 0

    try:
        print(generate_menu(args.path), end="",)
    except OSError as error:
        print(f"{sys.argv[0]} : {error}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
