mkdir -p ~/projetos/meu-projeto-bdd && cd ~/projetos/meu-projeto-bdd
git init
python3 -m venv .venv
source .venv/bin/activate

pip install behave behave-html-pretty-formatter
pip freeze > requirements.txt