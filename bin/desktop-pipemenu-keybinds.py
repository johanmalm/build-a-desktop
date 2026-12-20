#!/usr/bin/env python3

import argparse
import os
import sys
import xml.etree.ElementTree as ET

DEFAULT_BINDINGS = [
    ("A-Tab", "NextWindow", {}),
    ("A-S-Tab", "PreviousWindow", {}),
    ("W-Return", "Execute", {"command": "lab-sensible-terminal"}),
    ("A-F4", "Close", {}),
    ("W-a", "ToggleMaximize", {}),
    ("W-d", "ToggleShowDesktop", {}),
    ("W-Left", "SnapToEdge", { "direction": "left", "combine": "yes", }),
    ("W-Right", "SnapToEdge", { "direction": "right", "combine": "yes", }),
    ("W-Up", "SnapToEdge", { "direction": "up", "combine": "yes", }),
    ("W-Down", "SnapToEdge", { "direction": "down", "combine": "yes", }),
    ("A-Space", "ShowMenu", { "menu": "client-menu", "atCursor": "no", }),
    ("XF86AudioLowerVolume", "Execute", { "command": "pactl set-sink-volume @DEFAULT_SINK@ -5%", }),
    ("XF86AudioRaiseVolume", "Execute", { "command": "pactl set-sink-volume @DEFAULT_SINK@ +5%", }),
    ("XF86AudioMute", "Execute", { "command": "pactl set-sink-mute @DEFAULT_SINK@ toggle", }),
    ("XF86MonBrightnessUp", "Execute", { "command": "brightnessctl set +10%", }),
    ("XF86MonBrightnessDown", "Execute", { "command": "brightnessctl set 10%-", }),
]

DIRECTIONS = ("Left", "Right", "Up", "Down")

def describe_action(name, attributes):
    """Return a simplified action description."""
    if name == "Execute":
        return attributes.get("command", "").strip()
    return name


def get_user_bindings(keyboard):
    """Extract explicitly configured keyboard bindings."""
    bindings = []
    for keybind in keyboard.findall("keybind"):
        key = keybind.get("key")
        if not key:
            continue
        for action in keybind.findall("action"):
            name = action.get("name", "")
            attributes = dict(action.attrib)
            attributes.pop("name", None)
            command = action.find("command")
            if command is not None and command.text:
                attributes["command"] = command.text.strip()
            bindings.append((key, name, attributes))
    return bindings

def get_default_bindings(keyboard, user_bindings):
    """Return defaults if <default /> is enabled."""

    if keyboard.find("default") is None:
        return []

    overridden_keys = {
        key for key, _, _ in user_bindings
    }

    return [
        binding
        for binding in DEFAULT_BINDINGS
        if binding[0] not in overridden_keys
    ]


def consolidate_bindings(bindings):
    """
    Consolidate groups of four directional bindings.

    For example:
        W-Left  SnapToEdge
        W-Right SnapToEdge
        W-Up    SnapToEdge
        W-Down  SnapToEdge

    Becomes:
        W-Arrow SnapToEdge
    """

    groups = {}
    ordinary = []
    for key, name, attributes in bindings:
        direction = attributes.get("direction")
        if not direction or direction not in ("left", "right", "up", "down"):
            ordinary.append((key, name, attributes))
            continue

        # Remove the directional suffix from the key.
        suffix = "-" + direction.capitalize()
        if not key.endswith(suffix):
            ordinary.append((key, name, attributes))
            continue
        prefix = key[:-len(suffix)]

        # Group by key prefix and action name.
        group_key = prefix

        groups.setdefault(group_key, []).append(
            (key, name, attributes)
        )

    for prefix, entries in groups.items():

        directions = {
            entry[2]["direction"]
            for entry in entries
        }

        actions = {
            entry[1]
            for entry in entries
        }

        complete = directions == {
            "left", "right", "up", "down"
        }

        if not complete:
            ordinary.extend(entries)
            continue

        if len(actions) == 1:
            description = next(iter(actions))

        elif actions == {"GrowToEdge", "ShrinkToEdge"}:
            description = "Grow/ShrinkToEdge"

        else:
            ordinary.extend(entries)
            continue

        ordinary.append((
            prefix + "-Arrow",
            description,
            {}
        ))

    return ordinary

def remove_xf86(bindings):
    """
    Remove items beginning with XF86 like
        XF86AudioLowerVolume, XF86AudioRaiseVolume, XF86AudioMute
        XF86MonBrightnessUp, XF86MonBrightnessDown
    """
    ret = []
    for key, name, attributes in bindings:
        if not 'XF86' in key:
            ret.append((key, name, attributes))
    return ret

def generate_menu(filename):
    tree = ET.parse(filename)
    root = tree.getroot()
    keyboard = root.find("keyboard")
    if keyboard is None:
        raise ValueError("No <keyboard> element found")
    user_bindings = get_user_bindings(keyboard)
    default_bindings = get_default_bindings(keyboard, user_bindings)
    bindings = default_bindings + user_bindings
    bindings = consolidate_bindings(bindings)
    bindings = remove_xf86(bindings)
    menu = ET.Element("openbox_pipe_menu")
    for key, name, attributes in bindings:
        description = describe_action(name, attributes)
        if not description:
            continue
        ET.SubElement(menu, "item", {"label": f"{key.replace('_', '__').ljust(12)}{description}"})
    ET.indent(menu, space="  ")
    return ET.tostring(menu, encoding="unicode")

def main():
    parser = argparse.ArgumentParser(description="generate pipemenu")

    parser.add_argument(
        "filename",
        nargs="?",
        default="~/.config/labwc/rc.xml",
        help="labwc rc.xml file (default: ~/.config/labwc/rc.xml)"
    )

    args = parser.parse_args()
    try:
        print(generate_menu(os.path.expanduser(args.filename)))
    except (ET.ParseError, OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
