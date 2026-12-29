#!/bin/bash
# Renders with the static Cairo files in ../fonts (not the installed variable ones)
W=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d)
echo "<?xml version=\"1.0\"?><!DOCTYPE fontconfig SYSTEM \"fonts.dtd\"><fontconfig><dir>$W/../fonts</dir><dir>/usr/share/fonts/truetype</dir><cachedir>$T/c</cachedir></fontconfig>" > $T/f.conf
N=ahmed-emaar-holding_presentation_partners-success_ar_v02
FONTCONFIG_FILE=$T/f.conf soffice -env:UserInstallation=file://$T/p --headless --convert-to pdf --outdir "$W/.." "$W/../$N.pptx"
