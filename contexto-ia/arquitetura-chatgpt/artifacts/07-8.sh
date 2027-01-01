# Persistência dos aliases
cat <<'EOF' >> ~/.bashrc

# Aliases Obsidian CLI
alias obs-ver='obsidian-cli version'
alias obs-vaults='obsidian-cli vaults verbose'
alias obs-todo='obsidian-cli daily:append content="- [ ] "'
alias obs-plugins='obsidian-cli plugins:enabled filter=community versions format=tsv'
alias obs-davis='obsidian-cli vault=davis'
EOF
source ~/.bashrc

# Habilitação do systemd no WSL
printf '\n[boot]\nsystemd=true\n' | sudo tee -a /etc/wsl.conf