dpkg -s obsidian
dpkg -L obsidian
grep -i "obsidian" /var/log/dpkg.log*
strings /opt/Obsidian/resources/app.asar | grep -m 1 '"version":'
cat ~/.config/obsidian/obsidian.json
du -sh ~/.config/obsidian/*
ps aux | grep -i obsidian
readlink -f $(which obsidian)