# Video Max

## 1. Resumo Executivo

O Video Max é uma plataforma privada de gerenciamento de vídeos aberta ao público geral, onde qualquer usuário pode se registrar, fazer upload e organizar sua biblioteca pessoal de vídeos. A plataforma gera automaticamente transcrições sincronizadas para cada vídeo enviado usando o OpenAI Whisper, permitindo uma experiência de visualização interativa onde os usuários podem ler o conteúdo ao lado do vídeo e pular para qualquer momento clicando em um segmento da transcrição. Cada vídeo e sua transcrição pertencem exclusivamente ao usuário que fez o upload, garantindo privacidade total.

A plataforma foca em organização pessoal flexível por meio de um sistema de categorias e tags definido pelo usuário. Os usuários criam categorias e tags livremente para estruturar sua biblioteca da forma que fizer mais sentido para eles, e podem filtrar e pesquisar seu conteúdo por título, categoria ou tag. Essa combinação de transcrição inteligente, navegação intuitiva e organização flexível torna o Video Max uma ferramenta completa para qualquer pessoa que trabalha regularmente com conteúdo em vídeo.

O Video Max é construído com um frontend React, um backend Python e um banco de dados PostgreSQL. Os vídeos são armazenados localmente no servidor, e as transcrições são geradas de forma assíncrona para que a experiência de upload permaneça rápida e responsiva.

---

## 2. Problema e Oportunidade

**O Problema**

**Encontrar momentos específicos em vídeos longos é frustrante**
- Usuários precisam avançar na linha do tempo às cegas para localizar um tópico ou citação específica
- Nenhuma camada de texto pesquisável existe sobre o conteúdo de vídeo por padrão
- Rever gravações inteiras para encontrar um único segmento desperdiça tempo significativo

**Gerenciar uma biblioteca pessoal crescente de vídeos é caótico**
- Arquivos espalhados em diferentes pastas com convenções de nomenclatura inconsistentes
- Nenhuma interface unificada para navegar, filtrar ou pesquisar vídeos pessoais em um só lugar
- Nenhuma forma estruturada de agrupar vídeos por projeto, tema ou assunto

**Ferramentas de transcrição são fragmentadas e desconectadas da reprodução**
- Serviços de transcrição produzem arquivos estáticos sem interatividade
- Transcrições geradas são desconectadas do player de vídeo
- Copiar timestamps manualmente para navegar em um vídeo é tedioso e propenso a erros

**A Oportunidade**

O Video Max resolve esses problemas incorporando transcrição automatizada diretamente na experiência de visualização. Cada vídeo enviado recebe uma transcrição sincronizada e interativa — clicar em qualquer segmento avança o vídeo para aquele momento exato. A plataforma oferece uma biblioteca pessoal centralizada com categorias e tags personalizadas, para que os usuários possam organizar o conteúdo exatamente como preferem. O resultado é uma única ferramenta que substitui um fluxo de trabalho fragmentado de armazenamento, transcrição e reprodução separados.

---

## 3. Público-Alvo

### Usuários Primários

**Organizador Casual de Conteúdo**
- Faz upload de vídeos pessoais ou profissionais para mantê-los centralizados e pesquisáveis
- Cria categorias personalizadas (ex: "Trabalho", "Família", "Tutoriais") para estruturar sua biblioteca
- Usa transcrições principalmente para localizar rapidamente momentos específicos sem rever o vídeo

**Pesquisador ou Estudante**
- Faz upload de gravações de aulas, entrevistas ou vídeos educacionais para revisão posterior
- Usa intensamente o visualizador de transcrições para percorrer o conteúdo e pular para seções relevantes
- Etiqueta vídeos por tema ou assunto para construir uma base de conhecimento pessoal pesquisável

**Profissional ou Líder de Equipe**
- Faz upload de gravações de reuniões, apresentações ou materiais de treinamento interno
- Depende da precisão da transcrição e da navegação por timestamp para revisitar decisões ou discussões específicas
- Organiza conteúdo por projeto ou equipe usando categorias e tags

### Perfil Comportamental
- Confortável com aplicações web; sem necessidade de expertise técnica
- Faz upload de vídeos periodicamente, mas retorna regularmente para revisar, pesquisar e navegar no conteúdo
- Valoriza privacidade: espera que seu conteúdo seja acessível apenas por ele mesmo

---

## 4. Objetivos

**Oferecer upload de vídeo fluido e transcrição automatizada**
- 90% dos vídeos enviados (MP4/MOV, ≤ 2 GB) completam a transcrição em até 10 minutos após a conclusão do upload
- O pipeline de processamento inicia automaticamente em até 30 segundos após um upload bem-sucedido

**Permitir navegação intuitiva por meio de transcrições interativas**
- 100% dos segmentos de transcrição são clicáveis e avançam o vídeo dentro de ±1 segundo do timestamp alvo
- O segmento ativo da transcrição é destacado em até 500ms após a posição de reprodução entrar em seu intervalo de tempo

**Fornecer uma biblioteca pessoal de vídeos bem organizada**
- Usuários podem filtrar sua biblioteca por título, categoria e tag com resultados aparecendo em até 1 segundo para bibliotecas de até 10.000 vídeos
- Usuários podem atribuir ou atualizar a categoria e tags de um vídeo em até 3 cliques a partir da visualização da biblioteca

**Garantir confiabilidade da plataforma e privacidade dos dados**
- Zero vazamento de dados entre usuários — nenhum usuário pode acessar vídeos, metadados ou transcrições de outro usuário
- Taxa de sucesso de upload de vídeo de 99% para arquivos dentro dos limites de tamanho e formato declarados

---

## 5. Histórias de Usuário

### F01. Página Inicial
- Como visitante, quero ver uma página inicial pública para entender o que o Video Max oferece antes de me registrar
- Como visitante, quero ver os botões "Cadastrar" e "Entrar" na página inicial para acessar rapidamente o registro ou o login

### F02. Sistema de Autenticação
- Como visitante, quero me registrar com meu email e senha para criar minha conta no Video Max
- Como usuário registrado, quero fazer login com meu email e senha para acessar minha biblioteca privada
- Como usuário autenticado, quero fazer logout para encerrar minha sessão com segurança
- Como usuário que esqueceu a senha, quero receber um link de redefinição de senha por email para recuperar minha conta

### F03. Upload de Vídeo
- Como usuário, quero selecionar ou arrastar um arquivo de vídeo (MP4 ou MOV) para uma área de upload para adicioná-lo à minha biblioteca
- Como usuário, quero ver o progresso do upload com o nome do arquivo e a porcentagem para saber quando o upload será concluído
- Como usuário, quero adicionar um título e opcionalmente atribuir uma categoria e tags durante o upload para que meu vídeo já fique organizado desde o início
- Como usuário, quero ser notificado quando meu upload for concluído e o processamento tiver iniciado para saber o que esperar a seguir

### F04. Processamento em Segundo Plano
- Como sistema, quero extrair automaticamente o áudio dos vídeos enviados para enviá-lo ao OpenAI Whisper para transcrição
- Como sistema, quero gerar segmentos de transcrição com timestamps para cada vídeo para que os usuários possam navegar interativamente pelo conteúdo
- Como usuário, quero ver o status de processamento do meu vídeo (Pendente, Processando, Pronto, Falha) para saber quando o vídeo está disponível para assistir

### F05. Gerenciamento de Categorias
- Como usuário, quero criar uma nova categoria com um nome personalizado para agrupar vídeos relacionados
- Como usuário, quero listar todas as minhas categorias para ver como minha biblioteca está organizada
- Como usuário, quero renomear uma categoria existente para atualizar minha estrutura organizacional
- Como usuário, quero excluir uma categoria para remover agrupamentos que não preciso mais

### F06. Gerenciamento de Tags
- Como usuário, quero criar uma nova tag com um nome personalizado para rotular vídeos com palavras-chave
- Como usuário, quero listar todas as minhas tags para revisar meu vocabulário de etiquetagem
- Como usuário, quero renomear uma tag para corrigir ou atualizar um rótulo em todos os vídeos associados
- Como usuário, quero excluir uma tag para limpar rótulos não utilizados

### F07. Biblioteca de Vídeos
- Como usuário, quero ver todos os meus vídeos enviados em uma visualização navegável para explorar minha biblioteca
- Como usuário, quero pesquisar minha biblioteca pelo título do vídeo para encontrar rapidamente um vídeo específico
- Como usuário, quero filtrar minha biblioteca por categoria e por tag para navegar em subconjuntos organizados do meu conteúdo
- Como usuário, quero editar o título, a categoria e as tags de um vídeo após o upload para atualizar seus metadados a qualquer momento
- Como usuário, quero excluir um vídeo da minha biblioteca para remover conteúdo que não preciso mais
- Como usuário, quero ver o status de processamento, a duração e a data de upload de cada vídeo na biblioteca para ter contexto útil de relance

### F08. Player de Vídeo
- Como usuário, quero reproduzir meu vídeo em um player incorporado na plataforma para não precisar baixá-lo para assistir
- Como usuário, quero controlar a velocidade de reprodução para consumir conteúdo no meu ritmo preferido
- Como usuário, quero baixar meu arquivo de vídeo para salvar uma cópia local
- Como usuário, quero controles padrão do player (play/pause, barra de progresso, volume, tela cheia) para ter uma experiência de visualização familiar

### F09. Visualizador de Transcrição
- Como usuário, quero ver a transcrição completa do meu vídeo ao lado do player para ler enquanto assisto
- Como usuário, quero clicar em qualquer segmento de transcrição para pular o vídeo para aquele timestamp exato e navegar pelo vídeo através de seu conteúdo
- Como usuário, quero que o segmento em reprodução seja destacado no painel de transcrição para acompanhar sem perder meu lugar

---

## 6. Funcionalidades

### F01. Página Inicial

**Capacidades:**
- Página pública única, sem autenticação necessária
- Contém: nome da plataforma e slogan, destaques de funcionalidades (upload, transcrição, organização) e dois botões de chamada para ação: "Cadastrar" e "Entrar"
- Layout responsivo com suporte a viewports desktop e mobile

**Experiência:**
- Usuário acessa a URL raiz (`/`) e vê a página inicial do Video Max
- A página apresenta a marca da plataforma, uma breve descrição do seu valor e destaques visuais das funcionalidades principais
- "Cadastrar" navega para `/register`; "Entrar" navega para `/login`
- Se o usuário já tiver uma sessão válida, acessar `/` redireciona para `/library`

---

### F02. Sistema de Autenticação

**Capacidades:**
- Email: formato válido obrigatório (RFC 5321), máx. 255 caracteres, deve ser único no sistema
- Senha: mínimo 8 caracteres, pelo menos 1 letra maiúscula, 1 letra minúscula e 1 número
- Sessão: token JWT com expiração de 7 dias, armazenado em cookie HTTP-only
- Redefinição de senha: link por email válido por 1 hora; token de uso único invalidado após o uso

**Experiência:**
- **Registro:** Usuário preenche os campos de email e senha e clica em "Criar Conta". Em caso de sucesso, redirecionado para `/library`. Confirmação de email não é necessária.
- **Login:** Usuário preenche email e senha e clica em "Entrar". Em caso de sucesso, redirecionado para `/library`. Um link "Esqueceu a senha?" é visível abaixo do formulário.
- **Redefinição de Senha:** Usuário insere seu email na página de esqueceu a senha, recebe um link de redefinição, clica nele, insere uma nova senha e é redirecionado para a página de login com uma mensagem de sucesso.
- **Logout:** Clicar em "Sair" limpa o cookie de sessão e redireciona para `/login`.

**Tratamento de Erros:**
- Formato de email inválido no registro: "Insira um endereço de email válido."
- Email já registrado: "Este email já está em uso."
- Credenciais erradas no login: "Email ou senha incorretos."
- Senha não atende aos requisitos: "A senha deve ter pelo menos 8 caracteres e incluir maiúscula, minúscula e um número."
- Link de redefinição expirado: "Este link expirou. Solicite uma nova redefinição de senha."

---

### F03. Upload de Vídeo

**Fornece:**
- Caminho do arquivo de vídeo em disco, título, formato (MP4/MOV), tamanho em bytes, duração em segundos, data de upload (consumido por F04)
- Metadados do vídeo: título, tamanho do arquivo, duração, data de upload (consumido por F07)

**Escopo Principal:**
- Seleção de arquivo ou arrastar e soltar, upload com progresso em tempo real, campo de título, acionamento automático do processamento ao concluir

**Adições do Escopo Completo:**
- Atribuição de categoria e tag durante o formulário de upload

**Capacidades:**
- Formatos aceitos: MP4 (.mp4), MOV (.mov)
- Tamanho máximo do arquivo: 2 GB por vídeo
- Título: obrigatório, 1–200 caracteres; pré-preenchido com o nome original do arquivo
- Upload via formulário multipart com transferência em chunks
- Armazenamento: sistema de arquivos local organizado por subdiretório de ID do usuário
- Atribuição de categoria: zero ou uma categoria por vídeo
- Atribuição de tags: zero ou mais tags por vídeo

**Experiência:**
- Usuário navega para a página de Upload (`/upload`) via botão no cabeçalho da biblioteca
- Usuário seleciona um arquivo via seletor de arquivos ou o arrasta para a zona de drop; formatos não suportados e arquivos muito grandes são rejeitados imediatamente com um erro inline
- Campo de título é pré-preenchido com o nome original do arquivo e é editável antes do envio
- Usuário pode opcionalmente selecionar uma categoria existente de um dropdown e adicionar tags (opções existentes são exibidas; digitar cria uma nova tag inline)
- Usuário clica em "Enviar"; uma barra de progresso mostra o nome do arquivo e a porcentagem em tempo real
- Ao concluir, uma notificação toast exibe: "Upload concluído. Seu vídeo está sendo processado."
- Usuário é redirecionado para a biblioteca onde o novo vídeo aparece com status "Pendente" ou "Processando"

**Tratamento de Erros:**
- Formato não suportado: "Apenas arquivos MP4 e MOV são aceitos."
- Arquivo excede o limite de tamanho: "O arquivo excede o limite de 2 GB."
- Upload interrompido durante a transferência: "Falha no upload. Verifique sua conexão e tente novamente."
- Título vazio ao enviar: "O título do vídeo é obrigatório."
- Erro do servidor ao salvar o arquivo: "Não foi possível salvar seu vídeo. Tente novamente."

---

### F04. Processamento em Segundo Plano

**Consome:**
- F03: caminho do arquivo de vídeo em disco, formato (MP4/MOV)

**Fornece:**
- Segmentos de transcrição: texto do segmento, timestamp de início (segundos), timestamp de fim (segundos), código de idioma detectado ISO 639-1 (consumido por F09)
- Status de processamento do vídeo: Pendente / Processando / Pronto / Falha (consumido por F07, F08)

**Escopo Principal:**
- Extração de áudio do arquivo de vídeo, chamada à API OpenAI Whisper, análise e armazenamento dos segmentos no PostgreSQL, rastreamento de status ao longo do pipeline

**Adições do Escopo Completo:**
- Tentativa automática em erros transitórios da API Whisper: até 3 tentativas com backoff exponencial (atrasos de 2s, 4s, 8s)

**Capacidades:**
- Etapas do pipeline: extrair áudio → chamar API Whisper → analisar resposta com timestamps → inserir segmentos → definir status como Pronto
- SLA de transcrição: 90% dos vídeos concluem em até 10 minutos do upload
- Duração máxima de vídeo suportada: 120 minutos
- Segmentos armazenados por vídeo: índice do segmento, texto, start_time (float, segundos), end_time (float, segundos), código de idioma
- Valores de status: `pending` (recém enviado, aguardando início do pipeline), `processing` (pipeline em execução), `ready` (transcrição concluída e disponível), `failed` (erro irrecuperável após tentativas)
- Polling de status: frontend verifica o endpoint de status do vídeo a cada 10 segundos quando o status é pendente ou processando

**Experiência:**
- O processamento inicia automaticamente em até 30 segundos após a conclusão do upload sem nenhuma ação do usuário
- A biblioteca e a página de detalhes do vídeo refletem mudanças de status sem recarregar a página (via polling)
- Cada vídeo na biblioteca exibe um badge de status: "Pendente", "Processando", "Pronto" ou "Falha"
- Quando o status é Falha, o badge inclui um botão "Tentar Novamente" que reaciona o pipeline a partir da etapa de extração de áudio

**Tratamento de Erros:**
- Timeout ou limite de taxa da API Whisper após 3 tentativas: status definido como Falha; mensagem do badge: "Falha na transcrição. Clique em Tentar Novamente."
- Faixa de áudio corrompida ou ilegível: status definido como Falha: "Não foi possível extrair o áudio deste vídeo. Tente fazer o upload novamente."
- Arquivo de vídeo não encontrado no caminho esperado: status definido como Falha: "Arquivo de vídeo ausente. Por favor, faça o upload novamente."
- Falha na escrita no banco de dados durante a inserção de segmentos: todas as inserções de segmentos são revertidas, status definido como Falha: "A transcrição não pôde ser salva. Por favor, tente novamente."

---

### F05. Gerenciamento de Categorias

**Fornece:**
- Lista de categorias com ID e nome (consumido por F07)

**Capacidades:**
- Nome da categoria: 1–100 caracteres, deve ser único por usuário (sem distinção entre maiúsculas e minúsculas)
- Máximo de 200 categorias por usuário
- Categorias são escopadas por usuário: não visíveis ou compartilháveis com outros usuários
- Excluir uma categoria remove a associação de todos os vídeos, mas não exclui esses vídeos

**Experiência:**
- Acessível em `/categories` via menu lateral ou de configurações
- Página lista todas as categorias do usuário em ordem alfabética
- Botão "Nova Categoria" abre um formulário inline com um campo de nome; pressionar Enter ou clicar em "Salvar" cria a categoria
- Clicar no nome de uma categoria ativa a edição inline; pressionar Enter ou clicar fora salva a alteração
- Um ícone de lixeira ao lado de cada categoria aciona um diálogo de confirmação: "Excluir 'Nome da Categoria'? Isso a removerá de todos os seus vídeos." — "Excluir" confirma, "Manter" descarta

---

### F06. Gerenciamento de Tags

**Fornece:**
- Lista de tags com ID e nome (consumido por F07)

**Capacidades:**
- Nome da tag: 1–50 caracteres, deve ser único por usuário (sem distinção entre maiúsculas e minúsculas)
- Máximo de 500 tags por usuário
- Tags são escopadas por usuário: não visíveis ou compartilháveis com outros usuários
- Excluir uma tag remove a associação de todos os vídeos, mas não exclui esses vídeos

**Experiência:**
- Acessível em `/tags` via menu lateral ou de configurações
- Página exibe todas as tags do usuário em ordem alfabética como uma lista ordenável
- Botão "Nova Tag" abre um formulário inline; pressionar Enter ou clicar em "Salvar" cria a tag
- Clicar no nome de uma tag ativa a edição inline; pressionar Enter ou clicar fora salva a alteração
- Um ícone de lixeira aciona um diálogo de confirmação: "Excluir tag 'nome-da-tag'? Isso a removerá de todos os seus vídeos." — "Excluir" confirma, "Manter" descarta

---

### F07. Biblioteca de Vídeos

**Consome:**
- F03: metadados do vídeo (título, tamanho do arquivo, duração, data de upload)
- F04: status de processamento do vídeo (Pendente / Processando / Pronto / Falha)
- F05: lista de categorias com ID e nome
- F06: lista de tags com ID e nome

**Capacidades:**
- Modos de exibição: visualização em grade (cards com thumbnail) e em lista (linhas de tabela), alternáveis pelo usuário
- Pesquisa: correspondência de substring sem distinção entre maiúsculas e minúsculas no título; resultados atualizam em até 1 segundo para bibliotecas de até 10.000 vídeos
- Filtro por categoria: seleção única (uma categoria por vez, ou "Todas")
- Filtro por tags: seleção múltipla (vídeos devem ter todas as tags selecionadas)
- Filtros e pesquisa por título podem ser combinados simultaneamente
- Campos editáveis por vídeo: título (1–200 chars), categoria (uma ou nenhuma), tags (zero ou mais)
- Opções de ordenação: data de upload mais recente primeiro (padrão), título A–Z, duração crescente
- Exclusão: remove permanentemente o arquivo de vídeo do disco e todos os registros do banco de dados associados (metadados, segmentos de transcrição); a URL do vídeo torna-se inacessível

**Experiência:**
- Visualização padrão: grade de cards de vídeo ordenados pela data de upload mais recente
- Cada card exibe: thumbnail do vídeo (gerado automaticamente do frame no segundo 5), título, badge de status, duração, data de upload, categoria e tags atribuídas
- Barra de pesquisa no topo filtra os cards em tempo real conforme o usuário digita
- Dropdown de categoria e seleção múltipla de tags aparecem como controles de filtro ao lado da barra de pesquisa
- Botão "Editar" em um card abre um modal com título editável, dropdown de categoria e seleção múltipla de tags; "Salvar" aplica as alterações e o card reflete os valores atualizados imediatamente
- Botão "Excluir" abre um diálogo de confirmação: "Excluir permanentemente '[Título]'? Esta ação não pode ser desfeita." — "Excluir" confirma, "Cancelar" descarta
- Clicar no thumbnail ou no título do vídeo navega para a página de detalhes do vídeo em `/video/:id`
- Um botão "Upload" no cabeçalho navega para `/upload`

---

### F08. Player de Vídeo

**Consome:**
- F04: status de processamento do vídeo (Pendente / Processando / Pronto / Falha)

**Fornece:**
- Posição atual de reprodução em segundos e handler de seek (consumido por F09)

**Capacidades:**
- Formatos de reprodução: MP4, MOV servidos via URL direta do arquivo do armazenamento local
- Opções de velocidade: 0,5×, 0,75×, 1×, 1,25×, 1,5×, 2×
- Controles padrão: play/pause, barra de progresso com exibição do tempo atual e duração total, volume com toggle de mudo, tela cheia
- Download: download direto no browser do arquivo de vídeo original
- Controle de acesso: URL do arquivo de vídeo é protegida; requisições de não-proprietários retornam HTTP 403

**Experiência:**
- Página de detalhes do vídeo em `/video/:id` exibe o player na metade superior e o painel de transcrição abaixo (desktop: lado a lado; mobile: transcrição em uma aba abaixo do player)
- Se o status do vídeo for Pendente ou Processando, a área do player exibe um placeholder com o badge de status atual e a mensagem: "Seu vídeo está sendo processado. Isso pode levar alguns minutos." — status atualiza a cada 10 segundos via polling
- Se o status do vídeo for Falha, a área do player exibe: "Falha na transcrição deste vídeo." com um botão "Tentar Transcrição Novamente"
- Se o status do vídeo for Pronto, o player carrega e está pronto para reprodução (não faz autoplay)
- Seletor de velocidade é um dropdown na barra de controles do player rotulado com a velocidade atual (ex: "1×")
- Um botão de ícone "Download" na barra de controles aciona o download do arquivo de vídeo original

---

### F09. Visualizador de Transcrição

**Consome:**
- F04: segmentos de transcrição (texto, timestamp de início, timestamp de fim, código de idioma detectado)
- F08: posição atual de reprodução em segundos e handler de seek

**Capacidades:**
- Exibe todos os segmentos de transcrição em ordem sequencial
- Cada segmento mostra: rótulo de timestamp formatado como `HH:MM:SS` e texto do segmento
- Segmento ativo: o segmento cujo start_time ≤ posição atual de reprodução < end_time é destacado
- Destaque atualiza em até 500ms após a posição de reprodução entrar no intervalo de um novo segmento
- Clicar em qualquer segmento aciona um seek para o start_time desse segmento via handler de seek do F08
- Rolagem automática: o painel rola automaticamente para manter o segmento ativo visível durante a reprodução contínua
- Idioma detectado exibido como badge no topo do painel (ex: "Idioma: Português")
- Painel é totalmente rolável sem limite de segmentos

**Experiência:**
- Painel de transcrição aparece ao lado do player no desktop e em uma aba abaixo do player no mobile
- Segmento ativo é destacado com uma cor de fundo distinta e mantido no viewport automaticamente
- Clicar em um segmento não ativo avança imediatamente o vídeo e destaca o segmento clicado
- Enquanto o status do vídeo for Pendente ou Processando, o painel exibe: "A transcrição está sendo gerada. Isso pode levar alguns minutos."
- Se a transcrição falhou, o painel exibe: "A transcrição não está disponível para este vídeo."

---

## 7. Fora do Escopo

**Colaboração entre múltiplos usuários:**
- Compartilhamento de vídeos com outros usuários ou tornar vídeos públicos
- Notas ou comentários colaborativos em vídeos
- Páginas de vídeo públicas acessíveis sem login

**Edição avançada de vídeo:**
- Cortar, recortar ou mesclar vídeos dentro da plataforma
- Adicionar ou editar legendas ou capturas manualmente
- Aplicar marca d'água ou exportar arquivos de vídeo modificados

**Gerenciamento de conteúdo em escala:**
- Upload em massa de múltiplos vídeos simultaneamente
- Cotas de armazenamento, dashboards de uso ou cobrança
- Integração com CDN ou streaming adaptativo (HLS/DASH)

**Funcionalidades de organização estendidas:**
- Playlists ou coleções ordenadas de vídeos
- Categorias aninhadas (subcategorias ou hierarquia de pastas)
- Edição em massa de atribuições de categoria ou tag em múltiplos vídeos de uma vez

**Analytics e relatórios:**
- Rastreamento de contagem de visualizações ou analytics de tempo assistido
- Taxa de conclusão ou métricas de engajamento
- Exportação de dados de transcrição para formatos externos (SRT, VTT, PDF, DOCX)

**Integrações com terceiros:**
- Login OAuth (Google, GitHub, etc.)
- Integração com armazenamento em nuvem externo (AWS S3, Google Drive, Dropbox)
- Incorporação de vídeos em sites externos via iframe ou código de embed

---

## 8. Grafo de Dependências

| # | Feature | Prioridade | Dependências |
|---|---------|------------|--------------|
| F01 | Página Inicial | 2 | Nenhuma |
| F02 | Sistema de Autenticação | 1 | Nenhuma |
| F03 | Upload de Vídeo | 1 | F02 |
| F05 | Gerenciamento de Categorias | 2 | F02 |
| F06 | Gerenciamento de Tags | 2 | F02 |
| F04 | Processamento em Segundo Plano | 1 | F03 |
| F07 | Biblioteca de Vídeos | 1 | F03, F04, F05, F06 |
| F08 | Player de Vídeo | 1 | F04 |
| F09 | Visualizador de Transcrição | 1 | F04, F08 |

### Features Fundação
Estas features configuram a infraestrutura compartilhada do projeto. Em um projeto greenfield, devem ser implementadas sequencialmente antes ou junto com qualquer feature que dependa delas:
- **F02 Sistema de Autenticação** — scaffolda a API backend Python (configuração do framework, inicialização do ORM, schema PostgreSQL, middleware JWT), estabelece o roteamento protegido vs. público no frontend React e define a estrutura base da aplicação que todas as features subsequentes constroem sobre

### Waves de Execução
Features dentro da mesma wave podem ser construídas em paralelo. Uma wave só começa após todas as features das waves anteriores estarem completas.

**Nota:** Features Fundação (veja "Features Fundação" acima) não podem ser executadas em paralelo em um projeto greenfield mesmo que apareçam juntas em uma wave — elas compartilham arquivos de scaffolding e devem ser implementadas sequencialmente até que a base esteja estabelecida.

- **Wave 1**: F02, F01
- **Wave 2**: F03, F05, F06
- **Wave 3**: F04
- **Wave 4**: F07, F08
- **Wave 5**: F09

### Níveis de Prioridade
- **1** = Essencial — o produto não funciona sem ele
- **2** = Importante — adição de valor significativo
- **3** = Desejável — melhoria incremental

```mermaid
graph TD
  F02[Auth] --> F03[Upload]
  F02 --> F05[Categorias]
  F02 --> F06[Tags]
  F03 --> F04[Processamento]
  F03 --> F07[Biblioteca]
  F04 --> F07
  F05 --> F07
  F06 --> F07
  F04 --> F08[Player]
  F04 --> F09[Transcrição]
  F08 --> F09
```

---

## 9. Critérios de Aceite

### F01. Página Inicial
- [ ] Acessar `/` sem sessão renderiza a página inicial com o nome da plataforma, destaques de funcionalidades e os botões "Cadastrar" e "Entrar"
- [ ] "Cadastrar" navega para `/register`; "Entrar" navega para `/login`
- [ ] Acessar `/` com uma sessão válida redireciona o usuário para `/library`

### F02. Sistema de Autenticação
- [ ] Um novo usuário pode se registrar com um email válido e senha que atenda aos requisitos e é redirecionado para `/library` em caso de sucesso
- [ ] Tentar se registrar com um email já utilizado retorna: "Este email já está em uso."
- [ ] Tentar se registrar com uma senha que não atende aos requisitos retorna a mensagem de validação apropriada
- [ ] Um usuário registrado pode fazer login com credenciais corretas e é redirecionado para `/library`
- [ ] Fazer login com credenciais incorretas retorna: "Email ou senha incorretos."
- [ ] Um usuário autenticado pode fazer logout; acesso subsequente a uma rota protegida redireciona para `/login`
- [ ] Um link de redefinição de senha válido (dentro de 1 hora) permite ao usuário definir uma nova senha e fazer login com ela
- [ ] Um link de redefinição de senha expirado retorna: "Este link expirou. Solicite uma nova redefinição de senha."

### F03. Upload de Vídeo
- [ ] Um usuário pode fazer upload de um arquivo MP4 ou MOV de até 2 GB com uma barra de progresso em tempo real mostrando o nome do arquivo e a porcentagem
- [ ] Tentar fazer upload de um arquivo maior que 2 GB exibe imediatamente: "O arquivo excede o limite de 2 GB."
- [ ] Tentar fazer upload de um formato não suportado (ex: AVI, MKV) exibe imediatamente: "Apenas arquivos MP4 e MOV são aceitos."
- [ ] Enviar o formulário de upload sem título exibe: "O título do vídeo é obrigatório."
- [ ] Em caso de upload bem-sucedido, o usuário vê um toast de sucesso e o vídeo aparece na biblioteca com status "Pendente" ou "Processando"

### F04. Processamento em Segundo Plano
- [ ] Em até 30 segundos após um upload bem-sucedido, o status do vídeo muda de "Pendente" para "Processando" sem recarregar a página
- [ ] 90% dos vídeos ≤ 2 GB completam a transcrição e atingem o status "Pronto" em até 10 minutos do upload
- [ ] Após a conclusão do processamento, o badge de status atualiza para "Pronto" na biblioteca e na página de detalhes do vídeo sem recarregar completamente a página
- [ ] Um vídeo com falha exibe o badge de status "Falha" com um botão "Tentar Novamente"; clicar nele reativa o pipeline e transiciona o status de volta para "Processando"
- [ ] Após uma nova tentativa bem-sucedida, o vídeo transiciona por "Processando" até "Pronto" com um conjunto completo de segmentos de transcrição armazenados

### F05. Gerenciamento de Categorias
- [ ] Um usuário pode criar uma categoria com um nome único de 1–100 caracteres
- [ ] Tentar criar um nome de categoria duplicado (sem distinção entre maiúsculas e minúsculas) retorna um erro de validação
- [ ] Renomear uma categoria atualiza seu nome em todos os lugares onde aparece (cards da biblioteca, dropdown de filtro, modal de edição de vídeo)
- [ ] Excluir uma categoria a remove da lista de categorias e desassocia de todos os vídeos previamente marcados sem excluir esses vídeos
- [ ] Tentar criar mais de 200 categorias retorna um erro

### F06. Gerenciamento de Tags
- [ ] Um usuário pode criar uma tag com um nome único de 1–50 caracteres
- [ ] Tentar criar um nome de tag duplicado (sem distinção entre maiúsculas e minúsculas) retorna um erro de validação
- [ ] Renomear uma tag atualiza seu nome em todos os lugares onde aparece (cards da biblioteca, filtro de tags, modal de edição de vídeo)
- [ ] Excluir uma tag a remove da lista de tags e desassocia de todos os vídeos previamente marcados sem excluir esses vídeos
- [ ] Tentar criar mais de 500 tags retorna um erro

### F07. Biblioteca de Vídeos
- [ ] A biblioteca exibe todos os vídeos do usuário autenticado com título, badge de status, duração, data de upload, categoria e tags
- [ ] Pesquisar por título filtra a biblioteca em tempo real; resultados aparecem em até 1 segundo para até 10.000 vídeos
- [ ] Filtrar por categoria exibe apenas vídeos atribuídos àquela categoria
- [ ] Filtrar por uma ou mais tags exibe apenas vídeos que possuem todas as tags selecionadas
- [ ] Combinar pesquisa por título e filtros de categoria/tag retorna a intersecção correta de resultados
- [ ] Editar o título, categoria ou tags de um vídeo via modal de edição salva corretamente e o card da biblioteca reflete os valores atualizados imediatamente
- [ ] Excluir um vídeo o remove da biblioteca, exclui o arquivo do disco, remove todos os registros de transcrição e a URL do vídeo retorna 404
- [ ] Um usuário não pode ver, pesquisar ou acessar vídeos de outro usuário

### F08. Player de Vídeo
- [ ] Um vídeo com status "Pronto" é reproduzido no player incorporado com controles funcionais de play/pause, barra de progresso, volume e tela cheia
- [ ] O seletor de velocidade oferece 0,5×, 0,75×, 1×, 1,25×, 1,5×, 2× e muda a velocidade de reprodução imediatamente após a seleção
- [ ] O botão "Download" aciona o download do arquivo de vídeo original no browser
- [ ] Um vídeo com status "Pendente" ou "Processando" exibe um placeholder com o status atual e uma mensagem de espera estimada em vez do player
- [ ] Acessar diretamente a URL do vídeo ou do arquivo de vídeo de outro usuário retorna HTTP 403

### F09. Visualizador de Transcrição
- [ ] O painel de transcrição exibe todos os segmentos em ordem, cada um com um rótulo de timestamp formatado e o texto do segmento
- [ ] O badge de idioma detectado é visível no topo do painel
- [ ] Clicar em qualquer segmento avança o vídeo para o timestamp de início daquele segmento dentro de ±1 segundo
- [ ] O segmento em reprodução é destacado em até 500ms após a posição de reprodução entrar em seu intervalo de tempo
- [ ] O painel rola automaticamente para manter o segmento ativo em exibição durante a reprodução contínua
- [ ] Quando a transcrição ainda não está disponível (Pendente/Processando), o painel exibe: "A transcrição está sendo gerada. Isso pode levar alguns minutos."
- [ ] Quando a transcrição falhou, o painel exibe: "A transcrição não está disponível para este vídeo."

### Integração entre Features
- [ ] Após um upload bem-sucedido (F03), o processador em segundo plano (F04) recebe o caminho correto do arquivo de vídeo e o formato e inicia a transcrição automaticamente em até 30 segundos
- [ ] Após a conclusão do upload (F03), o novo vídeo aparece na Biblioteca de Vídeos (F07) com o título, tamanho do arquivo, duração e data de upload corretos
- [ ] O status de processamento atualizado pelo F04 (Processando → Pronto) é refletido na Biblioteca de Vídeos (F07) sem recarregar completamente a página
- [ ] Um vídeo marcado como "Pronto" pelo F04 carrega e reproduz corretamente no Player de Vídeo (F08)
- [ ] Categorias criadas no Gerenciamento de Categorias (F05) aparecem no dropdown de filtro da Biblioteca de Vídeos (F07) e no modal de edição de vídeo
- [ ] Tags criadas no Gerenciamento de Tags (F06) aparecem no filtro de tags da Biblioteca de Vídeos (F07) e no modal de edição de vídeo
- [ ] Segmentos de transcrição gerados pelo F04 são exibidos corretamente no Visualizador de Transcrição (F09) com timestamps que correspondem ao áudio real do vídeo
- [ ] Clicar em um segmento no Visualizador de Transcrição (F09) aciona um seek no Player de Vídeo (F08) e o vídeo retoma a partir do timestamp correto
