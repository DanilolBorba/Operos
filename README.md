
<h1 align="center">Operos</h1>

## Descrição do Projeto

O Operos é um projeto voltando a educar empresas sobre a importância de coletar dados operacionais por meio de IoT para melhorar a gestão e a tomada de decisão.

**Nosso site: https://operos-a7kn.onrender.com**
**Demonstração site: https://youtu.be/gpISEAeMZEA**
## Índice

+ [Entrega 01](https://github.com/DanilolBorba/Operos#entrega-01)
+ [Entrega 02](https://github.com/DanilolBorba/Operos#entrega-02)
+ [Entrega 03](https://github.com/DanilolBorba/Operos#entrega-03)
+ [Entrega 04](https://github.com/DanilolBorba/Operos#entrega-04) 


## Tecnologias Usadas

- Python
- Django

---
---
## Entrega 01

### [Análise de competidores](entrega-01/analisedecompetidores.md)

---
---

## Entrega 02

### Quadro da Segunda Sprint
![board 2](imagens/boardsprint2.jpg)

### [Screen Cast](https://youtu.be/S3bN48h3mFk)


---
---
## Entrega 03

### Histórias de Usuário

1. **HU01** - Como futuro cliente, gostaria de saber mais sobre IoT, para compreender como essa tecnologia funciona, benefícios e suas aplicações.
    - **Descrição:**  O site deve apresentar uma interface organizada, intuitiva e visualmente clara. As informações, textos e elementos gráficos devem ser dispostos de maneira que facilite a compreensão do conteúdo pelo usuário. 
    - **Caso I:** futuro cliente consegue visualizar o conceito de IoT e seus impactos
        - **Dado que** o futuro cliente acessou o site
        - **Quando** ele entrar na página home e for lendo ela
        - **Então** o site deve mostrar de maneira clara sobre o conceito de IoT
            - **E** deve destacar os benefícios e importância de seu uso em diversas métricas, especialmente para a parte de coleta de dados

2. **HU02** - Como futuro cliente, gostaria de visualizar as soluções de IoT disponíveis, para conhecer suas funcionalidades e benefícios.
    - **Descrição:** sistema deve apresentar as soluções de IoT disponíveis, descrevendo suas funcionalidades, aplicações e benefícios de maneira organizada e compreensível, permitindo que futuros clientes identifiquem quais alternativas podem atender às necessidades de suas empresas.
    - **Caso I:** soluções são apresentadas com sucesso
        - **Dado que** um futurro cliente acessa o site
        - **Quando** ele chega na parte de soluções existentes
        - **Então** o site deve mostrar as soluções disponíveis
            - **E** cada solução deve mostrar sua descrição de sua finalidade
            - **E** deve apresentar funcionalidades e benefícios da adoção dela para o cliente
            - **E** precisa usar uma linguagem amiga ao público geral

3. **HU03** - Como **usuário logado**, gostaria de informar as necessidades da minha empresa, para receber soluções de IoT adequadas.
    - **Descrição:** O sistema deve permitir que um cliente autenticado informe as características de sua empresa e suas principais necessidades operacionais, validando os dados fornecidos e registrando as informações necessárias para identificar soluções de IoT compatíveis com seu contexto empresarial. 
    - **Caso I:** O preenchimento e envio dos requisitos é feito pelo cliente com sucesso
        - **Dado que** m cliente está logado no sistema e informa suas necessidades a serem atendidas
        - **Quando** informar os dados necessários, como setor de atuação da empresa, porte e problemas a serem resolvidos, e envia todas suas respostas preenchidas corretamente
        - **Então** o sistema deve avaliar os dados informados e retornar a solução mais adequada ao cliente

4. **HU04** - Como **usuário logado**, gostaria de solicitar um serviço de IoT, para iniciar o processo de contratação.
    - **Descrição:** Permitir que o usuário solicite um serviço de IoT após ver as soluções recomendadas para iniciar o processo da contratação 
    - **Caso I:**  A solicitação do serviço para a empresa é feita com sucesso
        - **Dado que** o cliente está logado e visualiza detalhes de uma solução de IoT recomendada ou disponível
        - **Quando** ele selecionar a opção de solicitação de serviço, preenchendo corretamente os campos e confirmando o envio
        - **Então** o sistema deve receber os dados fornecidos
            - **E** E registrar a solicitação ligada ao cliente e à solução escolhida
            - **E** deve armazenar os dados necessários para que a equipe responsável possa prosseguir com o atendimento 
            - **E** retornar um feedback visual de que seu pedido foi feito, juntamente com um protocolo




5. **HU05** - Como **futuro cliente**, gostaria de realizar meu cadastro preenchendo todos os dados necessários para ter acesso aos recursos do site
    - **Descrição:** sistema deve disponibilizar um formulário de cadastro estruturado que colete as informações essenciais do usuário, validando regras cruciais como o limite de caracteres para o nome de exibição e a verificação do formato do CPF ou CNPJ. Caso o preenchimento esteja correto, a conta deve ser criada e o usuário redirecionado; caso contrário, o sistema deve apontar os erros de validação correspondentes.
    - **Caso I:** cadastro feito com sucesso
        - **Dado que** cliente está na pagina de cadastro
        - **Quando** ele preenche todos os dados obrigatórios de modo válido e clica no botão de concluir cadastro,
        - **Então** sua conta é criada
            - **E** ele é redirecionado para a página home
    - **Caso II:** nome de exibição excede o limite de caracteres
        - **Dado** que o usuário preencheu o formulário de cadastro,
        - **Quando** ele insere um "Nome de Exibição" com mais de 16 caracteres e tenta enviar o formulário
        - **Então** o sistema impede a conclusão do registro
            - **E** exibe uma mensagem de erro informando que o nome de exibição deve ter no máximo 16 caracteres.
    - **Caso III:** CPF ou CNPJ em formato inválido ou ausente
        - **Dado** que o usuário está preenchendo o formulário de cadastro
        - **Quando** ele deixa o campo de CPF/CNPJ em branco ou insere um formato incorreto e submete os dados
        - **Então** o sistema rejeita o envio do formulário
            - **E** destaca o campo com uma mensagem de erro indicando que o CPF/CNPJ é obrigatório ou inválido.
    - **Caso IV:** cadastro de e-mail já existente
        - **Dado** que já existe um usuário cadastrado com determinado e-mail
        - **Quando** um novo usuário tenta se registrar utilizando exatamente esses mesmo endereço
        - **Então** o processo de registro é interrompido pelo Django,
            - **E** o sistema exibe uma mensagem de erro informando que o e-mail já está em uso.


6. **HU06** - Como **admin**, gostaria de visualizar a quantidade de solicitações de serviços divididas pelo porte das empresas (pequeno, médio e grande), para identificar quais segmentos possuem maior demanda.
    - **Descrição:** O sistema deve disponibilizar aos administradores um painel de monitoramento que apresente a quantidade de solicitações de serviços de IoT agrupadas pelo porte das empresas (pequeno, médio e grande), permitindo identificar a distribuição da demanda entre os segmentos empresariais e apoiando a tomada de decisões.
    - **Caso I:** Funcionário consegue ver as solicitações com sucesso
        - **Dado que** o funcionário está logado e tem permissão para acessar o painel administrativo
        - **Quando** for acessar a parte de solicitações recebidas e houver pelo menos uma existente
        - **Então** o sistema deve mostrar os pedidos feitos pelos clientes
            - **E** identificar claramente cada categoria
            - **E** permitir que quem visualize possa entender a distribuição da demanda entre os portes
    - **Caso II:** Funcionário não consegue ver as solicitações pela ausência de pedidos
        - **Dado** que o funcionário está logado  e tem permissão para acessar o painel administrativo
        - **Quando** for acessar a parte de solicitações recebidas e não houver nenhuma
        - **Então** uma mensagem dizendo que não existem pedidos será mostrada


7. **HU07** - Como **admin**, gostaria de visualizar a quantidade de reproduções dos vídeos, separando usuários logados e não logados, para acompanhar o engajamento dos usuários com os conteúdos da plataforma.
    - **Descrição:** O sistema deve registrar as reproduções dos vídeos realizadas pelos usuários e disponibilizar no painel administrativo a quantidade total de visualizações, diferenciando aquelas feitas por usuários autenticados e visitantes não autenticados.
    - **Caso I:** Usuário logado reproduz um vídeo
        - **Dado que** o usuário está autenticado na plataforma e existe um vídeo disponível
        - **Quando** clicar no botão "Reproduzir vídeo"
        - **Então** o sistema deverá iniciar a reprodução do vídeo
            - **E** registrar uma visualização como usuário autenticado
            - **E** associar a visualização ao vídeo correspondente
    - **Caso II:** Usuário não logado reproduz um vídeo
        - **Dado que** o usuário não está autenticado na plataforma e existe um vídeo disponível
        - **Quando** clicar no botão "Reproduzir vídeo"
        - **Então** o sistema deverá iniciar a reprodução do vídeo
            - **E** registrar uma visualização como visitante não autenticado
            - **E** associar a visualização ao vídeo correspondente
    - **Caso III:** Administrador visualiza as estatísticas dos vídeos
        - **Dado que** o administrador está logado e tem permissão para acessar o painel administrativo
        - **Quando** acessar a seção de estatísticas dos vídeos
        - **Então** o sistema deverá mostrar a quantidade total de reproduções registradas
            - **E** mostrar quantas reproduções foram realizadas por usuários logados
            - **E** mostrar quantas reproduções foram realizadas por usuários não logados
            - **E** permitir identificar a quantidade de reproduções de cada vídeo
    - **Caso IV:** Administrador acessa as estatísticas sem reproduções registradas
        - **Dado que** o administrador está logado e tem permissão para acessar o painel administrativo
        - **Quando** acessar a seção de estatísticas dos vídeos e não houver nenhuma reprodução registrada
        - **Então** o sistema deverá mostrar zero reproduções
            - **E** exibir zero visualizações para usuários logados e não logados
            - **E** não apresentar erros no painel administrativo
            - 
8. **HU08** - Como **usuário**, gostaria de utilizar um chatbot para esclarecer dúvidas frequentes sobre a plataforma e os serviços de IoT, a fim de obter informações de maneira rápida e facilitar a utilização do sistema.
    - **Descrição:** O sistema deve disponibilizar um chatbot que permita aos usuários enviar perguntas e receber respostas automáticas sobre dúvidas frequentes relacionadas à plataforma, suas funcionalidades e serviços de IoT. O chatbot deve fornecer respostas claras e objetivas, auxiliando os usuários na obtenção de informações sem a necessidade de entrar em contato diretamente com um funcionário.
    - **Caso I:** Usuário consegue esclarecer uma dúvida com sucesso
        - **Dado que** o usuário está acessando a plataforma e o chatbot está disponível
        - **Quando** enviar uma pergunta relacionada às funcionalidades da plataforma ou aos serviços de IoT
        - **Então** o sistema deverá processar a pergunta enviada
            - **E** apresentar uma resposta relacionada à dúvida do usuário
            - **E** permitir que o usuário continue enviando perguntas pelo chatbot
    - **Caso II:** Chatbot não consegue responder à dúvida
        - **Dado que** o usuário está acessando a plataforma e o chatbot está disponível
        - **Quando** enviar uma pergunta que não esteja relacionada ao conteúdo conhecido pelo chatbot ou que ele não consiga responder
        - **Então** o sistema deverá informar que não conseguiu compreender ou responder à pergunta
            - **E** orientar o usuário a reformular sua dúvida
            - **E** sugerir que procure um funcionário caso a dúvida persista
    - **Caso III:** Usuário envia uma mensagem vazia
        - **Dado que** o usuário está com o chatbot aberto
        - **Quando** tentar enviar uma mensagem sem nenhum conteúdo
        - **Então** o sistema não deverá processar a mensagem
            - **E** solicitar que o usuário digite uma pergunta válida

---
## Histórias Escolhidas

- **HU04** - Como **usuário logado**, gostaria de solicitar um serviço de IoT, para iniciar o processo de contratação.
    - **Descrição:** Permitir que o usuário solicite um serviço de IoT após ver as soluções recomendadas para iniciar o processo da contratação 
    - **Caso I:**  A solicitação do serviço para a empresa é feita com sucesso
        - **Dado que** o cliente está logado e visualiza detalhes de uma solução de IoT recomendada ou disponível
        - **Quando** ele selecionar a opção de solicitação de serviço, preenchendo corretamente os campos e confirmando o envio
        - **Então** o sistema deve receber os dados fornecidos
            - **E** E registrar a solicitação ligada ao cliente e à solução escolhida
            - **E** deve armazenar os dados necessários para que a equipe responsável possa prosseguir com o atendimento 
            - **E** retornar um feedback visual de que seu pedido foi feito, juntamente com um protocolo

- **HU05** - Como **futuro cliente**, gostaria de realizar meu cadastro preenchendo todos os dados necessários para ter acesso aos recursos do site.                             
    - **Descrição:** sistema deve disponibilizar um formulário de cadastro estruturado que colete as informações essenciais do usuário, validando regras cruciais como o limite de caracteres para o nome de exibição e a verificação do formato do CPF ou CNPJ. Caso o preenchimento esteja correto, a conta deve ser criada e o usuário redirecionado; caso contrário, o sistema deve apontar os erros de validação correspondentes.
    - **Caso I:** cadastro feito com sucesso
        - **Dado que** cliente está na pagina de cadastro
        - **Quando** ele preenche todos os dados obrigatórios de modo válido e clica no botão de concluir cadastro,
        - **Então** Sua conta é criada
            - **E** é redirecionado para a página home
    - **Caso II:** nome de exibição excede o limite de caracteres
        - **Dado** que o usuário preencheu o formulário de cadastro,
        - **Quando** ele insere um "Nome de Exibição" com mais de 16 caracteres e tenta enviar o formulário
        - **Então** o sistema impede a conclusão do registro
            - **E** exibe uma mensagem de erro informando que o nome de exibição deve ter no máximo 16 caracteres.
    - **Caso III:** CPF ou CNPJ em formato inválido ou ausente
        - **Dado** que o usuário está preenchendo o formulário de cadastro
        - **Quando** ele deixa o campo de CPF/CNPJ em branco ou insere um formato incorreto e submete os dados
        - **Então** o sistema rejeita o envio do formulário
            - **E** destaca o campo com uma mensagem de erro indicando que o CPF/CNPJ é obrigatório ou inválido.
    - **Caso IV:** cadastro de e-mail já existente
        - **Dado** que já existe um usuário cadastrado com determinado e-mail
        - **Quando** um novo usuário tenta se registrar utilizando exatamente esses mesmo endereço
        - **Então** o processo de registro é interrompido pelo Django,
            - **E** o sistema exibe uma mensagem de erro informando que o e-mail já está em uso.

- **HU06** - Como **admin**, gostaria de visualizar a quantidade de solicitações de serviços divididas pelo porte das empresas (pequeno, médio e grande), para identificar quais segmentos possuem maior demanda.
    - **Descrição:** O sistema deve disponibilizar aos administradores um painel de monitoramento que apresente a quantidade de solicitações de serviços de IoT agrupadas pelo porte das empresas (pequeno, médio e grande), permitindo identificar a distribuição da demanda entre os segmentos empresariais e apoiando a tomada de decisões.
    - **Caso I:** Funcionário consegue ver as solicitações com sucesso
        - **Dado que** o funcionário está logado e tem permissão para acessar o painel administrativo
        - **Quando** for acessar a parte de solicitações recebidas e houver pelo menos uma existente
        - **Então** o sistema deve mostrar os pedidos feitos pelos clientes
            - **E** identificar claramente cada categoria
            - **E** permitir que quem visualize possa entender a distribuição da demanda entre os portes
    - **Caso II:** Funcionário não consegue ver as solicitações pela ausência de pedidos
        - **Dado** que o funcionário está logado  e tem permissão para acessar o painel administrativo
        - **Quando** for acessar a parte de solicitações recebidas e não houver nenhuma
        - **Então** uma mensagem dizendo que não existem pedidos será mostrada
---

### Foto Quadro da Sprint
![foto quadro spt3](imagens/imagem_2026-10-23_221402020.png)
---
### Foto Backlog da Sprint
![foto backlog spt3](imagens/imagem_2026-10-23_220824405.png)

---
### (placeholder screencast)

---
---
## Entrega 04

### Histórias escolhidas:

1. **HU01** - Como futuro cliente, gostaria de saber mais sobre IoT, para compreender como essa tecnologia funciona, benefícios e suas aplicações.
    - **Descrição:**  O site deve apresentar uma interface organizada, intuitiva e visualmente clara. As informações, textos e elementos gráficos devem ser dispostos de maneira que facilite a compreensão do conteúdo pelo usuário. 
    - **Caso I:** futuro cliente consegue visualizar o conceito de IoT e seus impactos
        - **Dado que** o futuro cliente acessou o site
        - **Quando** ele entrar na página home e for lendo ela
        - **Então** o site deve mostrar de maneira clara sobre o conceito de IoT
            - **E** deve destacar os benefícios e importância de seu uso em diversas métricas, especialmente para a parte de coleta de dados

2. **HU02** - Como futuro cliente, gostaria de visualizar as soluções de IoT disponíveis, para conhecer suas funcionalidades e benefícios.
    - **Descrição:** sistema deve apresentar as soluções de IoT disponíveis, descrevendo suas funcionalidades, aplicações e benefícios de maneira organizada e compreensível, permitindo que futuros clientes identifiquem quais alternativas podem atender às necessidades de suas empresas.
    - **Caso I:** soluções são apresentadas com sucesso
        - **Dado que** um futurro cliente acessa o site
        - **Quando** ele chega na parte de soluções existentes
        - **Então** o site deve mostrar as soluções disponíveis
            - **E** cada solução deve mostrar sua descrição de sua finalidade
            - **E** deve apresentar funcionalidades e benefícios da adoção dela para o cliente
            - **E** precisa usar uma linguagem amiga ao público geral

3. **HU03** - Como **usuário logado**, gostaria de informar as necessidades da minha empresa, para receber soluções de IoT adequadas.
    - **Descrição:** O sistema deve permitir que um cliente autenticado informe as características de sua empresa e suas principais necessidades operacionais, validando os dados fornecidos e registrando as informações necessárias para identificar soluções de IoT compatíveis com seu contexto empresarial. 
    - **Caso I:** O preenchimento e envio dos requisitos é feito pelo cliente com sucesso
        - **Dado que** m cliente está logado no sistema e informa suas necessidades a serem atendidas
        - **Quando** informar os dados necessários, como setor de atuação da empresa, porte e problemas a serem resolvidos, e envia todas suas respostas preenchidas corretamente
        - **Então** o sistema deve avaliar os dados informados e retornar a solução mais adequada ao cliente

---
### Quadro da Sprint 4
![quadro sprint 4](imagens/imagem_2026-11-13_093203964.png)
---
### Screencasts

- [Screencast Código Django](https://youtu.be/CAzoLGVMbuQ)
- [Screencast Testes de Sistema E2E](https://youtu.be/WZT38cHAFzk)
- [Screencast Processo de Build](https://youtu.be/vLkLPJ-VoYg)

### Integração e Deploy Contínuos (CI/CD)

O projeto Operos utiliza GitHub Actions para automatizar a execução dos testes e o processo de deploy.

A cada push na branch `main`, o workflow executa as seguintes etapas:

1. Configuração do ambiente Python 3.12 e PostgreSQL.
2. Instalação das dependências do projeto.
3. Execução das migrações do banco de dados.
4. Coleta dos arquivos estáticos.
5. Execução dos testes automatizados do Django.
6. Acionamento do deploy no Render, caso os testes sejam aprovados.

O workflow está localizado em `.github/workflows/deploy.yml`.


---
---
## Membros da Equipe

| Nome Completo | E-mail CESAR School |
|---|---|
| [Antonino Romero Bertino de Vasconcelos Neto] | [arbvn@cesar.school] |
| [Danilo César Miranda Borba Rodrigues] | [dcmbr@cesar.school] |
| [Davi da Fonte Cajueiro] | [dfc@cesar.school] |
| [Enzo Borges Barbosa de Andrade] | [ebba@cesar.school] |
| [Oto Gonçalves frias] | [ogf@cesar.school] |
| [Felipe Assis Ferreira dos Santos](Projeto 2) | [fafs@cesar.school] |
| [José Artur Ferreira Viana] | [jafv@cesar.school] |
## Membros Anteriores/Novos

| Nome Completo | E-mail CESAR School | Data |
|---|---|---|
| [Antonino Romero Bertino de Vasconcelos Neto] | [arbvn@cesar.school] | [Entrada: 20/08]  |
| [Davi da Fonte Cajueiro] | [dfc@cesar.school] | [Entrada: 20/08] |
| [Enzo Borges Barbosa de Andrade] | [ebba@cesar.school] | [Entrada: 20/08] |
| [João Guilherme Vanderley Vasconcelos] | [jgvv@cesar.school] | [Entrada: 20/08] [Saida: 31/08] |
| [Oto Gonçalves frias] | [ogf@cesar.school] | [Entrada: 31/08] |

# Saiba como contribuir com o projeto

Gostou do nosso projeto e quer nos ajudar com algo, quer fazer uma sugestão ou relatar um bug? Acesse [este link](https://github.com/DanilolBorba/Operos/blob/main/CONTRIBUTING.md) para mais informações de como transmitir sua ideia até nós!

# Uso de IA

A utilização de ferramentas de IA vem sendo usado para revisão de código e para propósitos pedagógicos. 
