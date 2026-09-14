# Relatório — Checkpoint: do repositório ao Pull Request

**Disciplina:** Integração e Entrega Contínua (ISW-032)  
**Aluno:** _preencher_  
**Repositório:** _colar o link do GitHub_  
**Data:** _preencher_

## 1. Objetivo

Este relatório documenta a execução individual do fluxo de criação de um repositório, desenvolvimento de uma aplicação Flask, versionamento com Git, uso de Conventional Commits, trabalho com branches, abertura de Pull Requests e resolução de conflito de merge.

## 2. Repositório e aplicação

O projeto `checkpoint-cicd` é uma aplicação Flask mínima. A rota `/` retorna uma mensagem de funcionamento e a rota `/health` informa que o serviço está saudável. O projeto possui ambiente virtual, arquivo `.gitignore`, dependências declaradas e testes automatizados.

**Evidência da execução local:** _inserir print aqui._

## 3. Histórico de commits

O histórico foi construído com mensagens no padrão Conventional Commits. Os tipos utilizados foram `chore`, `feat`, `test` e `fix`.

**Evidência do comando `git log --oneline --graph`:** _inserir print aqui._

## 4. Branches e Pull Requests

Foram criadas branches de funcionalidade separadas da `main`. Cada alteração foi enviada ao GitHub por meio de um Pull Request, com descrição do objetivo e dos arquivos modificados.

**Links dos Pull Requests:**

| Pull Request | Objetivo | Situação |
|---|---|---|
| _link 1_ | _descrever_ | Mesclado |
| _link 2_ | _descrever_ | Mesclado |

Como o trabalho foi realizado com uma única conta, a revisão e a aprovação por uma segunda pessoa não puderam ser reproduzidas de forma autêntica. Foi feita autorrevisão técnica dos arquivos e dos testes. Essa limitação foi registrada para não apresentar como realizada uma etapa que depende de uma segunda identidade no GitHub.

## 5. Conflito de merge

O conflito foi provocado a partir de duas branches criadas no mesmo ponto da `main`. Ambas alteraram a mesma linha da mensagem retornada pela rota principal. Quando a primeira branch foi mesclada, o Git conseguiu aplicar sua alteração. Ao tentar mesclar a segunda, o Git identificou que não havia uma decisão automática segura entre as duas versões da mesma linha. A resolução foi feita manualmente, escolhendo uma mensagem única e removendo os marcadores `<<<<<<<`, `=======` e `>>>>>>>`. Depois disso, os testes foram executados e o merge foi concluído.

**Print do conflito resolvido no Pull Request:** _inserir print aqui._

## 6. Conclusão

A execução individual comprovou o domínio técnico do fluxo de criação do projeto, versionamento, branches, commits, Pull Requests e resolução de conflitos. A única parte não equivalente ao enunciado original foi a revisão por outra pessoa, pois o aluno possui apenas uma conta. Recomenda-se validar com o professor se uma revisão presencial ou a adição temporária de um colaborador pode substituir essa etapa.

## Referências

[1]: https://www.conventionalcommits.org/pt-br/v1.0.0/ "Conventional Commits 1.0.0"
[2]: https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests "Documentação do GitHub sobre Pull Requests"
[3]: https://flask.palletsprojects.com/en/stable/ "Documentação oficial do Flask"
