#!/bin/bash
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"
source ".venv/bin/activate"

# Force Wayland and let Qt automatically handle the IME via Wayland protocols
export QT_QPA_PLATFORM=wayland
export XMODIFIERS=@im=fcitx
unset QT_IM_MODULE
unset GTK_IM_MODULE

python3 -m todo.main_window
