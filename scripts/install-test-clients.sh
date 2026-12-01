#!/usr/bin/env bash

packages=(
##! [0]
  gnome-text-editor     # To check Gtk4 theme
  mousepad              # To check Gtk3 theme
  thunar                # To check Gtk3 icons
##! [0]
)

sudo pacman -S "${packages[@]}"
