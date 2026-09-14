# Guia para realizar o checkpoint sozinho

## Resultado possível

O trabalho individual consegue comprovar a criação do projeto, o ambiente virtual, a execução do Flask, o versionamento, os commits Conventional Commits, as branches, os Pull Requests próprios, os testes e a resolução técnica de um conflito. O único requisito que não pode ser reproduzido honestamente com uma conta é a revisão e aprovação feita por uma segunda identidade.

## Sequência recomendada

### 1. Preparar e testar o projeto

```bash
cd checkpoint-cicd
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m flask --app app.app run --debug
```

Em outro terminal, valide:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/health
```

### 2. Criar o histórico inicial

```bash
git init
git add .
git commit -m "chore: inicializa projeto Flask"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/checkpoint-cicd.git
git push -u origin main
```

### 3. Fazer melhorias em commits separados

```bash
git checkout -b feat/melhorias-iniciais
# Edite uma melhoria e salve
git add .
git commit -m "feat: adiciona rota de saúde"
# Faça outra melhoria, por exemplo um teste novo
git add .
git commit -m "test: amplia cobertura das rotas"
git push -u origin feat/melhorias-iniciais
```

Antes do segundo commit, pratique a inspeção pedida:

```bash
git diff
```

O sinal `-` representa a linha removida e o sinal `+` representa a linha adicionada. Os cabeçalhos `@@` indicam o trecho do arquivo que mudou.

### 4. Pull Request próprio

Abra um PR de `feat/melhorias-iniciais` para `main`. Escreva uma descrição objetiva, confira os arquivos alterados e, se o GitHub permitir, faça o merge. Registre no relatório que a revisão externa não ocorreu por falta de segunda conta.

### 5. Branches paralelas

```bash
git checkout main
git pull origin main
git checkout -b feat/perfil-status
# Faça uma alteração
git add .
git commit -m "feat: adiciona metadados de status"
git push -u origin feat/perfil-status
```

Abra o PR, faça a verificação técnica sozinho e registre-a como **autorrevisão**, sem afirmar que foi revisão de colega. Depois do merge:

```bash
git checkout main
git pull origin main
git branch -d feat/perfil-status
git fetch --prune
git branch -r
```

### 6. Conflito proposital

Crie duas branches a partir do mesmo ponto e altere a mesma linha em cada uma:

```bash
git checkout main
git pull origin main
git checkout -b conflict/versao-a
# Altere a mensagem da rota / para: "Versão A"
git add app/app.py
git commit -m "feat: altera mensagem principal A"
git push -u origin conflict/versao-a

# Mesma base da main, antes do merge da branch A
git checkout main
git checkout -b conflict/versao-b
# Altere a mesma linha para: "Versão B"
git add app/app.py
git commit -m "feat: altera mensagem principal B"
git push -u origin conflict/versao-b
```

Mescle `conflict/versao-a` primeiro. Em seguida, tente mesclar `conflict/versao-b`. Resolva o conflito em `app/app.py`, remova totalmente `<<<<<<<`, `=======` e `>>>>>>>`, teste e finalize:

```bash
git add app/app.py
pytest -q
git commit -m "fix: resolve conflito na mensagem principal"
git push origin conflict/versao-b
```

## O que registrar

Guarde capturas de tela da execução local, `git log --oneline --graph`, `git diff`, dos PRs e da resolução final sem marcadores. Não crie uma captura falsa de aprovação por colega. Se a atividade exigir esse requisito, solicite ao professor uma alternativa, como uma revisão presencial ou a inclusão temporária de um colaborador.
