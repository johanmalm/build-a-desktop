#!/usr/bin/env bash

: ${BUILD_DIR=~/builds}
mkdir -p ${BUILD_DIR} && cd ${BUILD_DIR}
rm -rf ${BUILD_DIR}/${1}

##! [0]
git clone https://aur.archlinux.org/$1.git/ && cd $1 && makepkg -si
##! [0]

