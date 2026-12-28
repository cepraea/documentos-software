pkill -f /opt/Obsidian/obsidian
sudo apt install /tmp/obsidian_latest.deb
dpkg -l | grep -i obsidian
rm -f /tmp/obsidian_latest.deb

ls -lh ~/Downloads/Obsidian-1.15.0*.AppImage /mnt/c/Users/davis/Downloads/Obsidian-1.15.0.exe 2>/dev/null
rm -f ~/Downloads/Obsidian-1.15.0*.AppImage /mnt/c/Users/davis/Downloads/Obsidian-1.15.0.exe
ls -lh ~/Downloads /mnt/c/Users/davis/Downloads 2>/dev/null | grep -i obsidian