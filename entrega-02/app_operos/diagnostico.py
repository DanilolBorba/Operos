"""
Diagnóstico IoT: questionário que pontua as soluções do catálogo
(SOLUCOES_IOT) de acordo com o contexto informado pela empresa.

Cada solução tem um perfil de pesos por resposta. A pontuação de uma
solução é a soma dos pesos das respostas dadas; a aderência (%) é essa
soma dividida pelo máximo que a solução poderia alcançar.
"""

# ------------------------------------------------------------------
# Perguntas
# ------------------------------------------------------------------
# tipo "unica": uma opção | tipo "multipla": uma ou mais opções
# "motivo": prefixo usado para explicar por que uma solução foi indicada

PERGUNTAS = [
    {
        'chave': 'segmento',
        'titulo': 'Em qual segmento sua empresa atua?',
        'ajuda': 'O segmento ajuda a contextualizar, mas não define sozinho a recomendação.',
        'tipo': 'unica',
        'motivo': 'Indicada para o segmento',
        'opcoes': [
            ('cadeia_fria', 'Cadeia fria', 'snowflake'),
            ('industria', 'Indústria 4.0', 'factory'),
            ('utilities', 'Utilities', 'zap'),
            ('cidades_inteligentes', 'Cidades inteligentes', 'building-2'),
            ('edificios_inteligentes', 'Edifícios inteligentes', 'building'),
            ('agronegocio', 'Agronegócio', 'sprout'),
            ('outro', 'Outro segmento', 'radio-tower'),
        ],
    },
    {
        'chave': 'monitorar',
        'titulo': 'O que sua operação precisa monitorar?',
        'ajuda': 'Selecione todas as opções aplicáveis.',
        'tipo': 'multipla',
        'motivo': 'Cobre o monitoramento de',
        'opcoes': [
            ('temp_umidade', 'Temperatura e umidade', 'thermometer'),
            ('maquinas', 'Máquinas e equipamentos', 'cog'),
            ('processo', 'Processos e indicadores de produção', 'chart-line'),
            ('consumo', 'Consumo de água, gás ou energia', 'gauge'),
            ('ambiente_externo', 'Qualidade do ar e condições climáticas', 'wind'),
            ('mobilidade', 'Fluxo de veículos e pessoas', 'car'),
            ('cultivo', 'Solo e áreas de cultivo', 'leaf'),
            ('predial', 'Climatização, elétrica e hidráulica', 'building'),
            ('nao_sei', 'Ainda não está definido', 'circle-help'),
        ],
    },
    {
        'chave': 'ambiente',
        'titulo': 'Onde o monitoramento será aplicado?',
        'ajuda': 'Indique o ambiente principal.',
        'tipo': 'unica',
        'motivo': 'Adequada a',
        'opcoes': [
            ('armazenamento', 'Armazéns e câmaras frias', 'warehouse'),
            ('transporte', 'Transporte e logística', 'truck'),
            ('fabrica', 'Fábrica ou linha de produção', 'factory'),
            ('edificio', 'Edifícios, escritórios ou hospitais', 'building'),
            ('urbano', 'Vias e espaços públicos', 'map'),
            ('rural', 'Propriedade rural ou estufa', 'tractor'),
            ('redes', 'Redes de distribuição', 'network'),
            ('outro', 'Outro ambiente', 'map-pin'),
        ],
    },
    {
        'chave': 'objetivo',
        'titulo': 'Qual é o principal objetivo?',
        'ajuda': 'Escolha o resultado mais importante para a empresa.',
        'tipo': 'unica',
        'motivo': 'Contribui para',
        'opcoes': [
            ('perdas', 'Evitar perdas de produtos', 'package-x'),
            ('paradas', 'Reduzir falhas e paradas de equipamentos', 'wrench'),
            ('custos', 'Reduzir consumo e desperdício de recursos', 'trending-down'),
            ('eficiencia', 'Aumentar a eficiência operacional', 'trending-up'),
            ('conforto', 'Garantir conforto e segurança dos ambientes', 'shield-check'),
            ('conformidade', 'Comprovar condições para normas e auditorias', 'file-check'),
            ('visibilidade', 'Obter dados para apoiar decisões', 'chart-column'),
        ],
    },
    {
        'chave': 'resposta',
        'titulo': 'Com que rapidez a equipe precisa agir?',
        'ajuda': 'Considere o impacto de uma ocorrência não identificada.',
        'tipo': 'unica',
        'motivo': 'Compatível com a necessidade de',
        'opcoes': [
            ('imediata', 'Alertas imediatos ao ultrapassar limites', 'bell-ring'),
            ('diaria', 'Acompanhamento diário', 'calendar-check'),
            ('historico', 'Análises periódicas e histórico', 'history'),
        ],
    },
    {
        'chave': 'situacao',
        'titulo': 'Como esse acompanhamento é feito hoje?',
        'ajuda': 'Isso define o ponto de partida da implantação.',
        'tipo': 'unica',
        'motivo': 'Aproveita o cenário atual:',
        'opcoes': [
            ('nada', 'Ainda não é acompanhado', 'circle-dashed'),
            ('manual', 'Registros manuais ou planilhas', 'clipboard-list'),
            ('parcial', 'Sistemas isolados, sem integração', 'unplug'),
            ('sensores', 'Há sensores, mas os dados não são analisados', 'cpu'),
        ],
    },
    {
        'chave': 'porte',
        'titulo': 'Qual é o porte da empresa?',
        'ajuda': 'Utilizado para dimensionar a proposta.',
        'tipo': 'unica',
        'motivo': None,
        'opcoes': [
            ('pequeno', 'Pequeno', 'store'),
            ('medio', 'Médio', 'building-2'),
            ('grande', 'Grande', 'landmark'),
        ],
    },
]

PERGUNTAS_POR_CHAVE = {p['chave']: p for p in PERGUNTAS}


# ------------------------------------------------------------------
# Perfis das soluções (nome igual ao de SOLUCOES_IOT)
# ------------------------------------------------------------------

PERFIS = {
    'Monitoramento de temperatura e umidade': {
        'segmento': {'cadeia_fria': 3},
        'monitorar': {'temp_umidade': 4},
        'ambiente': {'armazenamento': 3, 'transporte': 2},
        'objetivo': {'perdas': 3, 'conformidade': 3},
        'resposta': {'diaria': 2, 'historico': 2},
    },
    'Alertas de conservação': {
        'segmento': {'cadeia_fria': 3},
        'monitorar': {'temp_umidade': 3},
        'ambiente': {'transporte': 3, 'armazenamento': 2},
        'objetivo': {'perdas': 4},
        'resposta': {'imediata': 4},
    },
    'Monitoramento de máquinas': {
        'segmento': {'industria': 3},
        'monitorar': {'maquinas': 4},
        'ambiente': {'fabrica': 3},
        'objetivo': {'paradas': 4},
        'resposta': {'imediata': 2, 'diaria': 1},
        'situacao': {'sensores': 1},
    },
    'Monitoramento da produção': {
        'segmento': {'industria': 3},
        'monitorar': {'processo': 4, 'maquinas': 1},
        'ambiente': {'fabrica': 3},
        'objetivo': {'eficiencia': 4, 'visibilidade': 2},
        'resposta': {'diaria': 2, 'historico': 1},
    },
    'Monitoramento de consumo': {
        'segmento': {'utilities': 3, 'edificios_inteligentes': 1},
        'monitorar': {'consumo': 4},
        'ambiente': {'edificio': 2, 'redes': 2, 'fabrica': 1},
        'objetivo': {'custos': 4, 'visibilidade': 1},
        'resposta': {'historico': 2, 'diaria': 2},
    },
    'Detecção de anomalias': {
        'segmento': {'utilities': 3},
        'monitorar': {'consumo': 3},
        'ambiente': {'redes': 3},
        'objetivo': {'custos': 2, 'paradas': 2},
        'resposta': {'imediata': 3},
        'situacao': {'sensores': 2},
    },
    'Monitoramento ambiental urbano': {
        'segmento': {'cidades_inteligentes': 3},
        'monitorar': {'ambiente_externo': 4},
        'ambiente': {'urbano': 3},
        'objetivo': {'conforto': 2, 'visibilidade': 2, 'conformidade': 1},
        'resposta': {'diaria': 1, 'historico': 1},
    },
    'Monitoramento de mobilidade': {
        'segmento': {'cidades_inteligentes': 3},
        'monitorar': {'mobilidade': 4},
        'ambiente': {'urbano': 3},
        'objetivo': {'visibilidade': 3, 'eficiencia': 2},
        'resposta': {'diaria': 1, 'imediata': 1},
    },
    'Monitoramento de ambientes': {
        'segmento': {'edificios_inteligentes': 3},
        'monitorar': {'temp_umidade': 3, 'ambiente_externo': 1},
        'ambiente': {'edificio': 3},
        'objetivo': {'conforto': 4, 'conformidade': 2},
        'resposta': {'diaria': 1, 'imediata': 1},
    },
    'Monitoramento de sistemas prediais': {
        'segmento': {'edificios_inteligentes': 3},
        'monitorar': {'predial': 4, 'maquinas': 1, 'consumo': 1},
        'ambiente': {'edificio': 3},
        'objetivo': {'paradas': 3, 'conforto': 1, 'custos': 1},
        'resposta': {'imediata': 2, 'diaria': 1},
    },
    'Monitoramento agrícola': {
        'segmento': {'agronegocio': 3},
        'monitorar': {'cultivo': 4, 'temp_umidade': 1, 'ambiente_externo': 2},
        'ambiente': {'rural': 3},
        'objetivo': {'eficiencia': 2, 'perdas': 2, 'visibilidade': 1},
        'resposta': {'diaria': 2, 'historico': 1},
    },
    'Monitoramento operacional': {
        'segmento': {'agronegocio': 3},
        'monitorar': {'maquinas': 3, 'processo': 2},
        'ambiente': {'rural': 3},
        'objetivo': {'paradas': 3, 'eficiencia': 2},
        'resposta': {'imediata': 1, 'diaria': 1},
    },
    'Monitoramento inteligente com sensores IoT': {
        'segmento': {'outro': 3},
        'monitorar': {'nao_sei': 4},
        'ambiente': {'outro': 2},
        'objetivo': {'visibilidade': 2},
        'resposta': {'diaria': 1},
        'situacao': {'nada': 3, 'manual': 2},
    },
    'Coleta e acompanhamento de dados IoT': {
        'segmento': {'outro': 2},
        'monitorar': {'processo': 1, 'nao_sei': 1},
        'ambiente': {'outro': 1},
        'objetivo': {'visibilidade': 4},
        'resposta': {'historico': 3},
        'situacao': {'sensores': 4, 'parcial': 4},
    },
}


PROXIMOS_PASSOS = {
    'nada': (
        'Começar com um projeto piloto em um ponto crítico da operação, '
        'definindo os limites aceitáveis antes de expandir.'
    ),
    'manual': (
        'Substituir os registros manuais pela coleta automática, mantendo '
        'os mesmos indicadores já acompanhados pela equipe.'
    ),
    'parcial': (
        'Integrar os sistemas existentes em um único fluxo de dados antes '
        'de instalar novos dispositivos.'
    ),
    'sensores': (
        'Aproveitar os sensores já instalados e priorizar a análise e a '
        'emissão de alertas a partir desses dados.'
    ),
}

ESCOPO_POR_PORTE = {
    'pequeno': 'Implantação enxuta, concentrada nos pontos de maior impacto.',
    'medio': 'Implantação por etapas, começando pela área mais crítica.',
    'grande': 'Implantação em larga escala, com padronização entre unidades.',
}


# ------------------------------------------------------------------
# Funções
# ------------------------------------------------------------------

def rotulo(chave, valor):
    for opcao in PERGUNTAS_POR_CHAVE[chave]['opcoes']:
        if opcao[0] == valor:
            return opcao[1]
    return ''


def ler_respostas(post):
    """Extrai e valida as respostas de um QueryDict. Retorna (respostas, erros)."""
    respostas = {}
    erros = {}

    for pergunta in PERGUNTAS:
        chave = pergunta['chave']
        validos = {opcao[0] for opcao in pergunta['opcoes']}

        if pergunta['tipo'] == 'multipla':
            valores = [v for v in post.getlist(chave) if v in validos]
            if not valores:
                erros[chave] = 'Selecione ao menos uma opção.'
            respostas[chave] = valores
        else:
            valor = (post.get(chave) or '').strip()
            if valor not in validos:
                erros[chave] = 'Selecione uma opção.'
                valor = ''
            respostas[chave] = valor

    respostas['observacoes'] = (post.get('observacoes') or '').strip()[:1000]
    return respostas, erros


def _maximo(perfil):
    return sum(max(pesos.values()) for pesos in perfil.values()) or 1


def _pontuar(perfil, respostas):
    pontos = 0
    motivos = []

    for chave, pesos in perfil.items():
        resposta = respostas.get(chave)
        pergunta = PERGUNTAS_POR_CHAVE[chave]

        if pergunta['tipo'] == 'multipla':
            # a opção mais forte conta, para não inflar quem marca tudo
            acertos = [(pesos[v], v) for v in resposta or [] if v in pesos]
            if not acertos:
                continue
            peso, valor = max(acertos)
        else:
            if resposta not in pesos:
                continue
            peso, valor = pesos[resposta], resposta

        pontos += peso

        if peso >= 2 and pergunta['motivo']:
            motivos.append(
                f"{pergunta['motivo']} {rotulo(chave, valor).lower()}"
            )

    return pontos, motivos


def analisar(respostas, catalogo):
    """Retorna as soluções do catálogo ordenadas por aderência."""
    solucoes = {
        solucao['nome']: solucao
        for lista in catalogo.values()
        for solucao in lista
    }

    resultado = []

    for nome, perfil in PERFIS.items():
        solucao = solucoes.get(nome)
        if not solucao:
            continue

        pontos, motivos = _pontuar(perfil, respostas)
        aderencia = round(100 * pontos / _maximo(perfil))

        if aderencia >= 70:
            nivel = 'Alta aderência'
        elif aderencia >= 45:
            nivel = 'Aderência moderada'
        else:
            nivel = 'Aderência complementar'

        resultado.append({
            'solucao': solucao,
            'aderencia': min(aderencia, 100),
            'nivel': nivel,
            'motivos': motivos,
        })

    resultado.sort(key=lambda item: item['aderencia'], reverse=True)
    return resultado


def resumo_texto(respostas):
    """Resumo legível do diagnóstico, usado na descrição da solicitação."""
    monitorar = ', '.join(
        rotulo('monitorar', v).lower() for v in respostas.get('monitorar', [])
    )
    linhas = [
        'Diagnóstico IoT Operos',
        f"Segmento: {rotulo('segmento', respostas.get('segmento'))}",
        f"Monitoramento: {monitorar}",
        f"Ambiente: {rotulo('ambiente', respostas.get('ambiente'))}",
        f"Objetivo: {rotulo('objetivo', respostas.get('objetivo'))}",
        f"Tempo de resposta: {rotulo('resposta', respostas.get('resposta'))}",
        f"Situação atual: {rotulo('situacao', respostas.get('situacao'))}",
    ]
    if respostas.get('observacoes'):
        linhas.append(f"Observações: {respostas['observacoes']}")
    return '\n'.join(linhas)
