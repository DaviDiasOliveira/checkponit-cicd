# checkpoint-cicd

Projeto descartável para praticar o fluxo completo **do repositório ao Pull Request**, conforme o checkpoint de Integração e Entrega Contínua.

## Aplicação

Microserviço Flask com duas rotas:

- `GET /`: retorna uma mensagem de funcionamento.
- `GET /health`: retorna o estado de saúde da aplicação.

## Execução local

```bash
python3 -m venv .venv
source .venv/bin/activate       # Linux/macOS
# .venv\\Scripts\\activate    # Windows PowerShell
pip install -r requirements.txt
python -m flask --app app.app run --debug
```

Acesse `http://127.0.0.1:5000/` e `http://127.0.0.1:5000/health`.

## Testes

```bash
pytest -q
```

## Commits sugeridos

Os commits devem seguir Conventional Commits. Exemplos:

```text
chore: inicializa projeto Flask
feat: adiciona rota de saúde
test: adiciona testes das rotas
feat: adiciona resposta informativa na rota principal
```

## Publicação no GitHub

Crie um repositório vazio no GitHub, sem README, `.gitignore` ou licença, e execute:

```bash
git remote add origin https://github.com/SEU-USUARIO/checkpoint-cicd.git
git branch -M main
git push -u origin main
```

Depois, ative a proteção da branch `main` em **Settings > Branches > Add branch ruleset**. Exija Pull Request antes do merge, mas não ative a exigência de aprovação se estiver trabalhando sozinho.

## Limitação do trabalho individual

Com uma única conta, é possível executar e demonstrar localmente os Blocos 1, 2 e grande parte do Bloco 4. Também é possível abrir e mesclar seus próprios Pull Requests, se a regra do GitHub permitir. Não é possível cumprir de forma autêntica a revisão/aprovação por outra pessoa nem a aprovação do próprio PR quando o GitHub bloquear essa ação. O relatório inclui uma seção transparente para registrar essa limitação.
