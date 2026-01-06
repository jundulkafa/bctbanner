#!/bin/bash

echo "[+] Updating Termux..."
pkg update -y

echo "[+] Installing packages..."
pkg install python zsh git mpv termux-api -y

echo "[+] Installing zsh autosuggestions..."
git clone https://github.com/zsh-users/zsh-autosuggestions ~/.zsh/zsh-autosuggestions

echo "[+] Setting zsh..."
chsh -s zsh

echo "[+] Configuring zshrc..."
cat <<EOF >> ~/.zshrc

source ~/.zsh/zsh-autosuggestions/zsh-autosuggestions.zsh
ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE='fg=green'
python \$HOME/termux-banner/start.py

EOF

echo "[✓] Done! Restart Termux."
