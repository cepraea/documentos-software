chmod +x gates/stop-verify.sh   # executar antes de montar :ro, ao commitar via PR governado
codex execpolicy check -- rg --files src/
bash gates/stop-verify.sh