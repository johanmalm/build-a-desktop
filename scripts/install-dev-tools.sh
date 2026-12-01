#!/usr/bin/env bash

packages=(
##! [0]
  git
  man
  gcc
  pkg-config
  gnome-keyring
  bash-completion
  mc
  pandoc
##! [0]
)

sudo pacman -S "${packages[@]}"
