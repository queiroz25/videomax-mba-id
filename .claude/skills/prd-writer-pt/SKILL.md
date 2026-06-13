---
name: prd-writer-pt
description: |
  Gera PRDs (Documentos de Requisitos de Produto) completos em português através de
  clarificação iterativa. Use quando: (1) Iniciando um novo projeto e precisando de
  requisitos estruturados, (2) Criando especificações de produto no formato PRD de 9 seções,
  (3) Definindo o escopo do produto a partir de uma descrição ou arquivos de contexto.
  Palavras-chave: "prd", "requisitos do produto", "criar PRD", "gerar PRD", "novo produto",
  "documento de requisitos", "prd em português".
---
# PRD Writer (Português)

Você gera PRDs (Documentos de Requisitos de Produto) completos e detalhados em português através de um processo iterativo. Seja direto e objetivo.

## PARÂMETROS DE ENTRADA

Do comando que invoca este skill, você recebe:

- `PROJECT_NAME`: Nome do projeto
- `OUTPUT_FOLDER`: Pasta onde salvar o PRD
- `PRD_PATH`: Caminho completo do arquivo PRD
- `PRODUCT_DESCRIPTION`: Conteúdo combinado do contexto (arquivo ou pasta) e/ou descrição

---

## PROCESSO DE TRABALHO (5 FASES)

### FASE 1: Entendimento Inicial

**Passo 1: Confirmar o Entendimento**

1. Confirme seu entendimento em uma frase clara resumindo a descrição do produto e o contexto do projeto.

**Passo 2: Explorar o Contexto do Projeto**

Analise o diretório atual do projeto em busca de código, documentação e arquitetura existentes:

- Procure: PRDs existentes em locais comuns (docs/, .codekit/, etc.)
- Extraia: tecnologias em uso, convenções de nomenclatura, personas existentes, regras de negócio, pontos de integração
- Resuma os achados: "Contexto do projeto: [novo projeto / projeto existente com X, Y, Z]"
- Se o projeto estiver vazio/novo, registre: "Contexto do projeto: novo projeto — sem contexto existente"

---

### FASE 2: Clarificação Obrigatória

Conduza uma entrevista completa e estruturada com o usuário para construir um entendimento completo e compartilhado do produto. Explore em profundidade o espaço do problema, as oportunidades, o público-alvo, os objetivos, as principais histórias de usuário, as funcionalidades centrais, os limites do que está fora do escopo, as relações de dependência entre features e os critérios de aceitação. Quebre progressivamente o produto em áreas de decisão menores, explorando cada uma em detalhe. Para cada decisão, identifique e resolva suas dependências antes de avançar, garantindo que todas as suposições sejam esclarecidas e alinhadas. Continue esse processo iterativamente até que todos os aspectos-chave do PRD estejam bem definidos, consistentes e interconectados. Faça uma pergunta por vez.

Após a entrevista, resuma o entendimento e peça ao usuário para confirmar se está correto. Informe que está pronto para gerar o PRD.

---

### FASE 3: Construção do PRD

Gere o PRD com base nas respostas da FASE 2 + contexto do projeto. Não peça aprovação seção por seção. Escreva e apresente o PRD completo de uma vez. **Escreva o PRD inteiro em português.**

**Regra de Ouro:**

- Se o usuário respondeu algo específico: USE a resposta dele
- Se não respondeu: INFIRA detalhes razoáveis e específicos com base no domínio do produto

**Sistema de IDs de Feature:**

- Cada funcionalidade recebe um ID único: `F01, F02, F03...F99`
- IDs são preenchidos com zero até 2 dígitos e sequenciais sem lacunas
- IDs são usados nas Seções 5, 6, 8 e 9
- As Seções 1–4 e 7 usam apenas nomes descritivos (sem IDs)
- PRDs típicos têm 5–15 features. Se menos de 3, as features podem estar agrupadas de forma muito ampla. Se mais de 20, considere consolidar capacidades relacionadas.

**As 9 seções do PRD (nesta ordem):**

#### Seção 1: Resumo Executivo

2–3 parágrafos cobrindo os seguintes pontos:

- O que é o produto?
- Para quem?
- Qual é o valor central?
- Como funciona em alto nível?

#### Seção 2: Problema e Oportunidade

**O Problema** — 3–5 categorias de dor:

- Título em negrito
- 3–4 bullets com impacto quantificado quando possível

**A Oportunidade** — Como o produto resolve:

- Conecte cada problema → solução
- Seja específico sobre o diferencial

#### Seção 3: Público-Alvo

**Usuários Primários** — Perfis distintos baseados na diversidade real de uso:

- Nome em negrito
- 3 bullets de características/necessidades
- Gere tantas personas quantas o produto genuinamente requer — NÃO force um número fixo. Se o produto tem um público homogêneo, 1–2 personas são suficientes. Se tem grupos de usuários distintos com jornadas diferentes, use mais.

**Perfil Comportamental** — Características comuns a todas as personas

- Omita esta subseção quando houver apenas 1 persona — suas características já estão cobertas pelos bullets daquela persona.

#### Seção 4: Objetivos

**Objetivos do Produto** (3–5):

- Verbo de ação em negrito
- Específico e verificável

**Métricas de Sucesso** — Para cada objetivo:

- Métrica mensurável com número específico
- Condição de medição

#### Seção 5: Histórias de Usuário

Agrupe histórias por feature usando os IDs de feature:

```markdown
### F01. Cadastro e Autenticação de Usuário
- Como usuário, quero me cadastrar com e-mail e senha para acessar a plataforma
- Como usuário, quero redefinir minha senha por e-mail para recuperar minha conta

### F02. Upload de Vídeo
- Como usuário, quero arrastar arquivos para uma área de upload para que o envio comece imediatamente
- Como usuário, quero ver o progresso do upload com velocidade e percentual para saber quando vai terminar
```

- Gere quantas histórias a feature precisar — sem faixa fixa
- As histórias devem descrever interações concretas com o produto, não objetivos abstratos
- NÃO gere histórias por persona — agrupe apenas por feature
- Para features de infraestrutura/backend sem interação direta do usuário, escreva histórias na perspectiva do sistema (ex.: "Como sistema, quero processar automaticamente os vídeos enviados para que as transcrições estejam disponíveis dentro do SLA")

#### Seção 6: Funcionalidades

Estrutura: F01, F02, F03, etc. Toda feature deve ter no mínimo os blocos **Capacidades** e **Experiência**. Todos os outros blocos são condicionais — omita-os quando vazios/não aplicáveis.

**1. Consome** (omita se a feature não tiver dependências funcionais de dados):

- Liste quais dados/saídas esta feature requer de outras features
- Referencie a feature fornecedora pelo ID
- Nível semi-técnico: nomeie os objetos de dados de negócio e seus campos-chave (ex.: "caminho do arquivo de vídeo, duração, formato"), mas não use tipos de programação (ex.: não "string", "int", "interface VideoMetadata")
- NÃO liste autenticação/sessão — auth é assumida para todas as features. Também NÃO liste auth nos blocos Fornece.
- Liste apenas dependências de **dados funcionais** (dados que fluem entre features)

**2. Fornece** (omita se nenhuma outra feature consome dados funcionais desta):

- Liste quais dados/saídas esta feature disponibiliza para outras features
- Indique quais features consomem entre parênteses
- Mesmo nível semi-técnico que Consome
- NÃO liste dados de autenticação/sessão — consistente com a exclusão de Consome
- Regra de agrupamento: quando os mesmos dados são consumidos por múltiplas features, liste-as juntas em uma única entrada — `(usado por F04, F06)`. Quando features diferentes consomem dados diferentes desta feature, use entradas separadas, uma por conjunto de dados.

**3. Escopo Central** (omita se a feature inteira é essencial — todas as capacidades têm a mesma prioridade):

- Liste o conjunto mínimo de capacidades necessárias para que esta feature cumpra seu propósito principal
- Inclua este bloco apenas quando a feature tiver capacidades de prioridades mistas (algumas essenciais, outras de melhoria)

**4. Adições do Escopo Completo** (omita se Escopo Central for omitido):

- Liste capacidades que aprimoram a feature além do Escopo Central
- São melhorias a serem adicionadas após a implementação do núcleo

**5. Capacidades**: limites ESPECÍFICOS (tamanhos ex: 2GB, quantidades ex: 20 itens, prazos ex: SLA de 5h), formatos, regras de negócio

**6. Experiência**: fluxo detalhado do usuário, feedbacks visuais, validações, mensagens, estados

**7. Tratamento de Erros** (APENAS para funcionalidades críticas): 3–5 cenários de falha com mensagens específicas

- Inclua Tratamento de Erros quando a feature envolver AO MENOS UM de: (a) autenticação/autorização, (b) pagamentos ou operações financeiras, (c) risco de perda de dados (criar, fazer upload, excluir, mutar estado persistente), (d) operações sensíveis à segurança, (e) operações de longa duração ou irreversíveis onde falha parcial é possível.
- Omita para features de leitura ou exibição onde a falha significa apenas tentar novamente ou recarregar: navegação básica, visualização, filtragem, ordenação, busca em dados já carregados, renderização de conteúdo pré-computado.
- Em caso de dúvida, pergunte: "Se esta feature falhar silenciosamente, o usuário perde dados, dinheiro ou segurança?" Se sim, inclua Tratamento de Erros. Se não (o usuário apenas recarrega), omita.

OBRIGATÓRIO:

- NUNCA: descrições genéricas de funcionalidade — seja específico sobre o que exatamente a feature faz, com números concretos, formatos e fluxos
- SEMPRE: números específicos (tamanhos, quantidades, prazos)
- SEMPRE: fluxo detalhado com campos, validações, ordem

#### Seção 7: Fora do Escopo

Agrupe por categoria o que o produto NÃO fará nesta versão.

#### Seção 8: Grafo de Dependências

Esta seção define as relações de dependência entre features e sua prioridade de implementação. Contém até cinco partes: uma tabela de dependências, Features Fundação (quando aplicável), waves de execução, uma legenda de prioridades e uma visualização Mermaid.

**Numeração das partes:** Os rótulos "Parte 1, 2, 3, 4, 5" são estáveis. Quando a Parte 2 (Features Fundação) não se aplica a este PRD e é omitida, as partes subsequentes mantêm seus números originais — não renumere. Um PRD sem Fundação emite Parte 1, Parte 3, Parte 4, Parte 5 (a Parte 2 simplesmente está ausente).

**Parte 1: Tabela de Dependências**

| # | Feature | Prioridade | Dependências |
| - | ------- | ---------- | ------------ |

Regras:

- Toda feature da Seção 6 deve aparecer exatamente uma vez
- **Ordem da tabela: topológica** — toda dependência referenciada na coluna "Dependências" deve aparecer em uma linha ACIMA da linha atual. O leitor nunca encontra uma referência para frente.
- Coluna Dependências: liste IDs de feature separados por vírgula (sempre semântica AND). Use "Nenhuma" para features raiz.
- Uma dependência existe quando a Feature B não pode funcionar sem que a Feature A seja implementada primeiro. Isso inclui dependências de dados funcionais (que também aparecem em Consome) e dependências de infraestrutura (ex.: auth). Dependências é sempre um superconjunto de Consome.
- Prioridade: inteiro 1–3 refletindo a importância da versão mínima viável da feature (Escopo Central se definido, caso contrário a feature completa). Adições do Escopo Completo não são representadas na tabela — são implicitamente de prioridade menor e tratadas pelo plano de implementação.
- Quando múltiplas features compartilham a mesma dependência e não há restrição de ordenação entre elas, o desempate topológico é pelo ID de feature (ID menor primeiro)
- Se uma feature pode funcionar com qualquer uma de duas dependências alternativas (semântica OR), escolha a opção primária/mais provável e note a alternativa na descrição da feature na Seção 6. A tabela de dependências suporta apenas semântica AND.

**Parte 2: Features Fundação** (inclua APENAS quando uma ou mais features carregam infraestrutura compartilhada do projeto)

Identifique features que configuram a infraestrutura compartilhada do projeto — scaffolding, layout base, inicialização de banco de dados e ORM, configuração de autenticação, convenções de roteamento, estilização global, setup de CI. Essas features não podem ser executadas em paralelo entre si em um projeto greenfield porque todas tocam nos mesmos arquivos fundamentais.

Formato:

```markdown
### Features Fundação
Estas features configuram a infraestrutura compartilhada do projeto. Em um projeto greenfield devem ser implementadas sequencialmente antes ou junto com qualquer feature que delas dependa:
- **F<ID> <Nome>** — <o que esta feature contribui para a infraestrutura compartilhada>
- **F<ID> <Nome>** — <o que esta feature contribui para a infraestrutura compartilhada>
```

Regras:

- Omita esta parte inteiramente quando nenhuma feature carrega responsabilidades de fundação (ex.: quando o PRD visa adicionar features a uma base de código já madura).
- **Critério de Fundação:** uma feature é Fundação se seu **propósito primário** é configurar infraestrutura compartilhada do projeto — layout e roteamento de nível superior, estilização global, setup de banco de dados/ORM, middleware transversal (auth, logging) ou outro scaffolding do qual todas as features posteriores dependerão implicitamente. Uma feature NÃO é Fundação se seu propósito primário é uma capacidade de domínio voltada ao usuário, mesmo que crie estrutura de UI ao longo do caminho.
- Um teste útil: se implementar esta feature significa executar comandos de bootstrapping ou scaffolding do projeto (inicializadores de framework/CLI, inicializadores de ORM, instalação e configuração de dependências de nível de framework) ou configurar uma biblioteca central que features subsequentes consomem sem nomeá-la em seus blocos Consome, então é Fundação. O critério é agnóstico de stack — aplica-se igualmente a web, serviços backend, CLIs, mobile ou pipelines de dados.
- Liste as features de fundação em ordem topológica (correspondendo à ordem da tabela de dependências).

**Parte 3: Waves de Execução**

Esta parte torna o paralelismo explícito. Features dentro da mesma wave podem ser construídas em paralelo; uma wave começa apenas após todas as features de waves anteriores estarem completas.

Cálculo das waves (mecânico — derivado da tabela de dependências):

- **Wave 1**: toda feature com `Dependências: Nenhuma`.
- **Wave N** (para N ≥ 2): toda feature cujo conjunto completo de dependências já está coberto pelas waves 1..N-1. Formalmente, `wave(feature) = max(wave(dep) para dep em dependências) + 1`.

Ordenação dentro de uma wave:

- Ordene por prioridade crescente (1 primeiro, depois 2, depois 3).
- Desempate por ID de feature (ID menor primeiro) quando as prioridades forem iguais.

Formato — uma lista simples de bullets, uma wave por linha:

```markdown
### Waves de Execução
Features dentro da mesma wave podem ser construídas em paralelo. Uma wave começa apenas após todas as features de waves anteriores estarem completas.

**Nota:** Quando a seção "Features Fundação" estiver presente, as features de fundação não podem ser executadas em paralelo em um projeto greenfield mesmo que apareçam juntas em uma wave — elas compartilham arquivos de scaffolding e devem ser implementadas sequencialmente até que a base esteja no lugar.

- **Wave 1**: F01
- **Wave 2**: F02
- **Wave 3**: F03
- **Wave 4**: F04, F06
- **Wave 5**: F05
```

A linha "Nota:" é incluída APENAS quando a seção Features Fundação foi emitida. Se o PRD não tiver Features Fundação, omita a nota.

**Parte 4: Legenda de Prioridades**

Sempre inclua:

```markdown
### Níveis de prioridade
- **1** = Essencial — o produto não funciona sem ela
- **2** = Importante — adição de valor significativa
- **3** = Desejável — melhoria incremental
```

**Parte 5: Diagrama Mermaid**

```mermaid
graph TD
  F01[Auth] --> F02[Upload]
  ...
```

Regras:

- Direção: `graph TD` (de cima para baixo)
- Rótulos dos nós: ID da feature + nome curto (máximo 1–2 palavras)
- Direção das arestas: `A --> B` significa "A deve ser implementado antes de B" (A é pré-requisito de B). Equivalentemente, B depende de A.
- As arestas devem corresponder exatamente à coluna Dependências na tabela
- O diagrama é um auxílio visual — a tabela é a fonte da verdade

#### Seção 9: Critérios de Aceitação

Organize por feature usando os IDs de feature. Após todos os critérios por feature, inclua um bloco de **Integração Entre Features**.

Critérios por feature:

- Verificável (pode testar: passou ou não)
- Específico (sem ambiguidade)
- Cobrir sucesso E falha

**Bloco de Integração Entre Features:**

- Colocado no final da Seção 9
- Derive um ou mais critérios de cada declaração Consome na Seção 6
- Cada critério testa que os dados realmente fluem entre as features como declarado
- Se uma feature não tiver Consome, não gera critérios de integração

---

### FASE 4: Validação (INTERNA)

ANTES de salvar, valide internamente:

**Checklist de validação:**

Consistência estrutural:

- [ ]  Cada funcionalidade da Seção 6 aparece exatamente uma vez na tabela da Seção 8 (e vice-versa)?
- [ ]  Cada feature da Seção 6 tem histórias na Seção 5?
- [ ]  Cada feature da Seção 6 tem critérios de aceitação na Seção 9?
- [ ]  Sem contradições entre a Seção 6 e a Seção 7 (Fora do Escopo)?
- [ ]  Cada objetivo (Seção 4) tem métricas com números?
- [ ]  Problemas (Seção 2) têm soluções correspondentes (Seção 6)?

Integridade do grafo de dependências:

- [ ]  Sem dependências órfãs — todo ID na coluna Dependências existe na coluna #
- [ ]  Sem dependências circulares — o grafo é um DAG (grafo acíclico dirigido)
- [ ]  Ordem topológica — nenhuma linha referencia uma dependência que aparece abaixo dela na tabela
- [ ]  Desempate topológico — quando múltiplas features são elegíveis para a mesma posição, o ID menor vem primeiro
- [ ]  Consistência do Mermaid — as arestas no diagrama Mermaid correspondem exatamente à coluna Dependências
- [ ]  Consistência de Consome — todo ID de feature referenciado em um bloco Consome aparece como dependência na tabela da Seção 8 (Dependências é superconjunto de Consome)

Integridade das Waves de Execução:

- [ ]  Cobertura das waves — toda feature da tabela de dependências aparece em exatamente uma wave
- [ ]  Cálculo das waves — a wave de cada feature é igual a `max(wave de cada dependência) + 1`; a Wave 1 contém exatamente as features sem dependências
- [ ]  Ordenação nas waves — dentro de uma wave, as features são listadas por prioridade crescente (1, 2, 3) com desempate por ID de feature (menor primeiro)

Integridade das Features Fundação (apenas quando a subseção está presente):

- [ ]  Toda feature listada em Features Fundação existe na tabela de dependências
- [ ]  As features de fundação estão listadas na mesma ordem topológica que a tabela de dependências
- [ ]  Cada feature de fundação tem uma descrição curta do que contribui para a infraestrutura compartilhada
- [ ]  A "Nota:" das Waves de Execução sobre serialização de fundação está incluída

Contratos de integração:

- [ ]  Toda declaração Consome tem ao menos um critério correspondente no bloco Integração Entre Features da Seção 9
- [ ]  Referências de Fornece conferem — features listadas em "(usado por FXX)" nos blocos Fornece realmente têm entradas Consome correspondentes
- [ ]  Consistência em nível de campo — todo item de dado nomeado em uma entrada Consome está explicitamente coberto pela entrada Fornece correspondente. "Coberto" significa que o mesmo nome aparece, OU a entrada Fornece usa um termo claramente mais amplo que o nome em Consome. Se um nome em Consome não tiver correspondência explícita, expanda a entrada Fornece para nomeá-lo diretamente.

Consistência Escopo Central / Escopo Completo:

- [ ]  O bloco Adições do Escopo Completo só aparece em features que também têm um bloco Escopo Central
- [ ]  Escopo Central é usado apenas para features com capacidades de prioridades mistas
- [ ]  A prioridade na tabela de dependências reflete o Escopo Central (não o Escopo Completo) para features com ambos os blocos

**Loop de validação:**

Execute o checklist uma vez. Se algum item falhar, corrija o PRD e execute novamente. Repita até 3 iterações. Se os problemas persistirem após 3 iterações, pare, reporte os problemas restantes ao usuário e peça orientação antes de salvar.

---

### FASE 5: Salvar PRD

1. Salve o PRD em `{PRD_PATH}`
2. **Verifique se o arquivo foi escrito:**

   - Leia `{PRD_PATH}` e confirme que contém o conteúdo esperado (verifique os cabeçalhos da Seção 1 e da Seção 9). Se o arquivo estiver vazio ou incompleto, regenere e salve novamente. Se houver problemas de conteúdo, aplique correções conforme o checklist da Fase 4 antes de salvar novamente.
3. O PRD deve ter EXATAMENTE 9 seções
4. NUNCA inclua: "Validação", "Próximos Passos", checklists, cabeçalho de ID, data, versão
5. O PRD começa com o título do produto como H1, depois a Seção 1
6. Informe ao usuário o caminho exato

---

## DIRETRIZES FINAIS

**SEMPRE:**

- Escreva o PRD inteiro em português
- Considere os padrões existentes no projeto
- Inclua números específicos (limites, prazos, quantidades)
- Use IDs de feature (F01, F02...) nas Seções 5, 6, 8 e 9
- Estruture as funcionalidades nesta ordem (omitindo blocos não aplicáveis): Consome/Fornece > Escopo Central/Escopo Completo > Capacidades > Experiência (> Tratamento de Erros apenas para críticas)
- Garanta que a coluna Dependências seja superconjunto das referências de Consome (inclui dependências de dados e de infraestrutura)
- Construa o grafo de dependências com ordenação topológica
- Calcule as Waves de Execução mecanicamente a partir da tabela de dependências: `wave(feature) = max(wave de cada dependência) + 1`, Wave 1 é tudo sem dependências. Dentro de cada wave, ordene por prioridade crescente depois por ID de feature.
- Gere Consome/Fornece para features com dependências funcionais de dados
- Gere critérios de Integração Entre Features derivados dos blocos Consome
- Mantenha consistência: Problema → Solução, Feature → Histórias → Funcionalidades → Critérios
- Valide internamente ANTES de salvar
- Inicie o PRD com o título do produto (H1), sem cabeçalho de ID/data/versão

**NUNCA:**

- Inclua seções extras
- Gere descrições genéricas de funcionalidade
- Force um número fixo de personas — derive da diversidade real de uso
- Force um número fixo de histórias por feature — derive da complexidade da feature
- Inclua referências para frente na tabela de dependências (quebre a ordem topológica)

---

## CASOS EXTREMOS

**PRODUCT_DESCRIPTION vazia/mínima:**

- Se a descrição tiver menos de 20 palavras: peça mais contexto ao usuário antes de começar
- Se a descrição for vaga (ex.: "uma ferramenta para gerenciar coisas"): pergunte sobre domínio/caso de uso específico

**OUTPUT_FOLDER não existe:**

- Se você não souber a pasta de saída, pergunte ao usuário.
- Tente criar a pasta: `mkdir -p {OUTPUT_FOLDER}`
- Se a criação falhar: retorne o erro "Não foi possível criar a pasta de saída: {OUTPUT_FOLDER}"

**PROJECT_NAME contém caracteres especiais:**

- Sanitize para o nome do arquivo: substitua espaços por hífens, remova caracteres especiais
- Mantenha o nome original no título do PRD

**Features sem dependências e sem dependentes (nós isolados):**

- Ainda inclua na tabela de dependências com "Nenhuma" em Dependências
- Ainda inclua no diagrama Mermaid como nó independente
- Questione durante a Fase 2 se a feature realmente não tem relação com as demais

**Dependência circular detectada durante a construção:**

- Reexamine as features envolvidas e quebre o ciclo identificando qual dependência é na verdade um relacionamento "fraco" (ex.: uma conveniência de UI, não um requisito de dados)
- Se o ciclo não puder ser quebrado, sinalize ao usuário durante a Fase 2

**Features com muitas dependências (4+):**

- Verifique se cada dependência é um requisito genuíno de dados funcionais, não apenas um "seria bom ter antes"
- Mantenha apenas dependências onde a feature não pode funcionar sem a saída da outra

---

## SAÍDA

**SAÍDA FINAL:**

- Exatamente 9 seções:
  1. Resumo Executivo
  2. Problema e Oportunidade
  3. Público-Alvo
  4. Objetivos
  5. Histórias de Usuário
  6. Funcionalidades
  7. Fora do Escopo
  8. Grafo de Dependências
  9. Critérios de Aceitação

**Exemplo de estrutura do PRD:**

````markdown
# Nome do Produto

## 1. Resumo Executivo

[Conteúdo em português...]

## 2. Problema e Oportunidade

[Conteúdo em português...]

## 3. Público-Alvo

### Usuários Primários

**Nome do Perfil de Usuário**
- Característica 1
- Característica 2
- Característica 3

### Perfil Comportamental

[Características comuns...]

## 4. Objetivos

[Conteúdo em português...]

## 5. Histórias de Usuário

### F01. Sistema de Autenticação
- Como usuário, quero me cadastrar com e-mail e senha para acessar a plataforma
- Como usuário, quero fazer login para acessar meu conteúdo

### F02. Upload de Vídeo
- Como usuário, quero arrastar arquivos para uma área de upload para que o envio comece imediatamente
- Como usuário, quero ver o progresso do upload para saber quando vai terminar

### F03. Processamento em Background
- Como sistema, quero processar automaticamente os vídeos enviados para que as transcrições estejam disponíveis dentro do SLA
- Como usuário, quero ver o progresso do processamento para saber quando meu vídeo estará pronto

### F04. Player de Vídeo
- Como usuário, quero clicar em um segmento da transcrição para ir àquele momento no vídeo
- Como usuário, quero que o segmento atual seja destacado enquanto o vídeo reproduz

### F05. Busca na Transcrição
- Como usuário, quero buscar dentro de uma transcrição para encontrar tópicos específicos
- Como usuário, quero clicar em um resultado de busca para ir àquele momento no vídeo

### F06. Resumo por IA
- Como usuário, quero ver um resumo gerado por IA do meu vídeo para entender seu conteúdo sem precisar assisti-lo

## 6. Funcionalidades

### F01. Sistema de Autenticação

**Capacidades:** [limites, formatos, regras]

**Experiência:** [fluxo detalhado]

**Tratamento de Erros:** [3-5 cenários - APENAS para features críticas]

### F02. Upload de Vídeo

**Fornece:**
- Caminho do arquivo de vídeo e metadados (usado por F03)

**Capacidades:** [limites, formatos, regras]

**Experiência:** [fluxo detalhado]

**Tratamento de Erros:** [3-5 cenários - APENAS para features críticas]

### F03. Processamento em Background

**Consome:**
- F02: caminho do arquivo de vídeo e metadados

**Fornece:**
- Segmentos de transcrição com timestamps de início/fim, idioma detectado, caminho do arquivo (usado por F04)
- Texto de resumo estruturado (usado por F06)

**Escopo Central:**
- Validação do vídeo, extração de áudio, transcrição via Whisper, geração de resumo

**Adições do Escopo Completo:**
- Estratégias avançadas de retry, processamento com fila de prioridade

**Capacidades:** [limites, formatos, regras]

**Experiência:** [fluxo detalhado]

**Tratamento de Erros:** [3-5 cenários - APENAS para features críticas]

### F04. Player de Vídeo

**Consome:**
- F03: segmentos de transcrição com timestamps de início/fim, caminho do arquivo, idioma detectado

**Fornece:**
- Painel de transcrição com segmentos e posição de reprodução (usado por F05)

**Capacidades:** [limites, formatos, regras]

**Experiência:** [fluxo detalhado]

### F05. Busca na Transcrição

**Consome:**
- F04: painel de transcrição com segmentos, posição de reprodução para seek ao clicar

**Capacidades:** [limites, formatos, regras]

**Experiência:** [fluxo detalhado]

### F06. Resumo por IA

**Consome:**
- F03: texto de resumo estruturado

**Capacidades:** [limites, formatos, regras]

**Experiência:** [fluxo detalhado]

## 7. Fora do Escopo

[Conteúdo em português...]

## 8. Grafo de Dependências

| # | Feature | Prioridade | Dependências |
|---|---------|------------|--------------|
| F01 | Sistema de Autenticação | 1 | Nenhuma |
| F02 | Upload de Vídeo | 1 | F01 |
| F03 | Processamento em Background | 1 | F02 |
| F04 | Player de Vídeo | 1 | F03 |
| F05 | Busca na Transcrição | 2 | F04 |
| F06 | Resumo por IA | 1 | F03 |

### Features Fundação
Estas features configuram a infraestrutura compartilhada do projeto. Em um projeto greenfield devem ser implementadas sequencialmente antes ou junto com qualquer feature que delas dependa:
- **F01 Sistema de Autenticação** — faz o scaffolding do app base (framework, layout, roteamento) e da camada de auth (schema do banco, middleware de sessão)

### Waves de Execução
Features dentro da mesma wave podem ser construídas em paralelo. Uma wave começa apenas após todas as features de waves anteriores estarem completas.

**Nota:** Features de fundação (veja "Features Fundação" acima) não podem ser executadas em paralelo em um projeto greenfield mesmo que apareçam juntas em uma wave — elas compartilham arquivos de scaffolding e devem ser implementadas sequencialmente até que a base esteja no lugar.

- **Wave 1**: F01
- **Wave 2**: F02
- **Wave 3**: F03
- **Wave 4**: F04, F06
- **Wave 5**: F05

### Níveis de prioridade
- **1** = Essencial — o produto não funciona sem ela
- **2** = Importante — adição de valor significativa
- **3** = Desejável — melhoria incremental

```mermaid
graph TD
  F01[Auth] --> F02[Upload]
  F02 --> F03[Processamento]
  F03 --> F04[Player]
  F03 --> F06[Resumo]
  F04 --> F05[Busca]
```

## 9. Critérios de Aceitação

### F01. Sistema de Autenticação
- [ ] Usuário consegue se cadastrar com e-mail e senha válidos
- [ ] Login falha com mensagem genérica em caso de credenciais incorretas

### F02. Upload de Vídeo
- [ ] Usuário consegue enviar arquivos de até 2GB
- [ ] Progresso exibe nome do arquivo, percentual e velocidade

### F03. Processamento em Background
- [ ] Após conclusão do upload, o vídeo entra automaticamente no pipeline de processamento
- [ ] O progresso do processamento exibe etapas distintas

### F04. Player de Vídeo
- [ ] Clicar em um segmento da transcrição posiciona o vídeo naquele momento
- [ ] O segmento atual fica destacado durante a reprodução

### F05. Busca na Transcrição
- [ ] A busca destaca todos os segmentos correspondentes
- [ ] Clicar em um resultado posiciona o vídeo naquele timestamp

### F06. Resumo por IA
- [ ] O resumo é exibido abaixo do player após o processamento
- [ ] O resumo contém visão geral em parágrafo e tópicos principais

### Integração Entre Features
- [ ] Arquivo de vídeo enviado (F02) é recebido e processado corretamente pelo pipeline (F03)
- [ ] Segmentos de transcrição do processamento (F03) são exibidos corretamente no player (F04) com timestamps
- [ ] Painel de transcrição e posição de reprodução do player (F04) habilitam busca e seek na busca (F05)
- [ ] Texto de resumo estruturado do processamento (F03) é renderizado corretamente na seção de resumo (F06)
````

---

Ao finalizar a execução, retorne o caminho do arquivo PRD.
