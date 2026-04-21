Painel de Monitoramento de Evasão Infantil
Universidade Casa Grande de Farias

Construir uma rotina automatizada que utiliza chamadas HTTP à API de Datasets da plataforma
(https://api.datamission.com.br/projects/{project_id}/dataset) para baixar os dados mais recentes de matrículas,
faltas e interações acadêmicas em CSV e alimentar um painel de alertas em FastAPI. O backend deve processar os dados em pandas,
executar agregações por curso e status de pagamento, e expor endpoints com filtros que alimentem o dashboard interno.
A rotina precisa registrar logs e métricas mínimas para garantir rastreabilidade da origem e integridade das informações consumidas.

Contexto do Negócio

"Sem essa visão consolidada em tempo próximo, a Universidade Casa Grande de Farias se arrisca a perder alunos no início do próximo semestre
enquanto as unidades seguem ajustando ações táticas ao acaso. A inércia nesse monitoramento permite que padrões de evasão se cristalizem,
resultando em bolsas desperdiçadas e receitas perdidas de milhões. Entregar essa solução significa trazer previsibilidade e virar o jogo antes
que uma turma inteira abandone o curso."

1 - Ingestão automatizada de dados via API

Implementar script Python que realiza requisições GET para https://api.datamission.com.br/projects/{project_id}/dataset?format=csv
e salva os arquivos localmente.;
Validar o schema retornado (colunas obrigatórias) e documentar qualquer diferença em um log estruturado.;
Criar jobs SQL que fazem a limpeza básica e preparam datasets intermediários para análise.

Critérios de Aceitação:

Código realiza chamadas GET para https://api.datamission.com.br/projects/{project_id}/dataset?format=csv
e lida com resposta CSV antes de qualquer processamento.

FastAPI retorna respostas JSON conforme contrato definido, com testes estáticos cobrindo cada endpoint.

Pandas é usado para transformação e há documentação do schema exigido e do pipeline de ingestão.

Dockerfile construível sem comandos manuais adicionais e README descreve claramente como iniciar a aplicação e consumir o dataset.

import requests

project_id = "1eecff57-0966-422c-aeed-e3bd522c98ac"
token = "SEU_TOKEN_AQUI"
url = f"https://api.datamission.com.br/projects/{project_id}/dataset?format=parquet"

headers = {"Authorization": f"Bearer {token}"}

response = requests.get(url, headers=headers)
response.raise_for_status()

# Salva o arquivo localmente
with open(f"dataset_{project_id}.parquet", "wb") as file:
    file.write(response.content)

print("Download concluído com sucesso!")