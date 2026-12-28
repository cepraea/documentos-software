# Tentativa inicial (com erro de URL)
ls -lt ~/Downloads/obsidian*.deb
curl -s [https://github.com](https://github.com) \
  | grep "browser_download_url.*amd64\.deb" \
  | cut -d '"' -f 4 \
  | wget -i - -O /tmp/obsidian_latest.deb
pkill -f /opt/Obsidian/obsidian
sudo apt install /tmp/obsidian_latest.deb

# Limpeza, inspeção das pastas de Downloads e download corrigido
rm -f /tmp/obsidian_latest.deb
ls -lt ~/Downloads /mnt/c/Users/davis/Downloads 2>/dev/null | grep -i obsidian

DEB_URL=$(curl -fsSL [https://api.github.com/repos/obsidianmd/obsidian-releases/releases/latest](https://api.github.com/repos/obsidianmd/obsidian-releases/releases/latest) \
  | grep -oE 'https://[^"]+amd64\.deb' | head -n 1)
echo "URL: $DEB_URL"
curl -fL "$DEB_URL" -o /tmp/obsidian_latest.deb
file /tmp/obsidian_latest.deb
ls -lh /tmp/obsidian_latest.deb