(function () {
    function iniciarOperos() {
        iniciarAssistenteOperos();
        if (window.__operosInicializado) return;
        window.__operosInicializado = true;

        iniciarDiagnostico();

        const menuToggle = document.querySelector("[data-menu-toggle]");
        const menu = document.querySelector("[data-menu]");

        if (menuToggle && menu) {
            const definirMenu = function (aberto) {
                menu.classList.toggle("is-open", aberto);
                menuToggle.setAttribute("aria-expanded", String(aberto));
                menuToggle.setAttribute("aria-label", aberto ? "Fechar menu" : "Abrir menu");
            };

            menuToggle.addEventListener("click", function () {
                definirMenu(!menu.classList.contains("is-open"));
            });

            menu.querySelectorAll("a").forEach(function (link) {
                link.addEventListener("click", function () {
                    definirMenu(false);
                });
            });
        }

        document.querySelectorAll("[data-toggle-password]").forEach(function (button) {
            const input = document.getElementById(
                button.getAttribute("data-toggle-password")
            );

            if (!input) return;

            button.addEventListener("click", function () {
                const mostrar = input.type === "password";

                input.type = mostrar ? "text" : "password";

                button.innerHTML = mostrar
                    ? '<i data-lucide="eye-off"></i>'
                    : '<i data-lucide="eye"></i>';

                button.setAttribute(
                    "aria-label",
                    mostrar ? "Ocultar senha" : "Mostrar senha"
                );

                if (window.lucide) {
                    window.lucide.createIcons({ root: button });
                }
            });
        });

        const prefereMovimentoReduzido = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        iniciarTransicaoDePagina(prefereMovimentoReduzido);

        if (prefereMovimentoReduzido) return;

        const seletores = [
            ".page-section .section-heading",
            ".intro-visual",
            ".intro-text",
            ".segment-card",
            ".innovation-card",
            ".step-card",
            ".recommendation-card",
            ".account-cta-card",
            ".about-copy",
            ".about-visual",
            ".team-member",
            ".team-card",
            ".team-section-heading",
            ".community-channel",
            ".community-card",
            ".community-toolbar",
            ".community-filters",
            ".community-empty",
            ".community-panel",
            ".community-answers-heading",
            ".community-answer",
            ".community-back"
        ];

        const elementos = document.querySelectorAll(seletores.join(","));

        if (!elementos.length) return;
        if (!("IntersectionObserver" in window)) return;

        elementos.forEach(function (elemento) {
            const grupo = Array.from(elemento.parentElement.children).filter(
                function (irmao) {
                    return irmao.matches(seletores.join(","));
                }
            );

            const indice = Math.max(0, grupo.indexOf(elemento));

            const atraso = elemento.matches(".step-card, .segment-card")
                ? Math.min(indice, 3) * 130
                : Math.min(indice, 5) * 85;

            elemento.style.setProperty("--reveal-delay", atraso + "ms");
            elemento.classList.add("reveal-on-scroll");
        });

        const observador = new IntersectionObserver(
            function (entradas, observer) {
                entradas.forEach(function (entrada) {
                    if (entrada.isIntersecting) {
                        entrada.target.classList.add("is-visible");
                        observer.unobserve(entrada.target);
                    }
                });
            },
            {
                threshold: 0.12,
                rootMargin: "0px 0px -40px 0px"
            }
        );

        elementos.forEach(function (elemento) {
            observador.observe(elemento);
        });
    }

    // questionário do Diagnóstico IoT em etapas (sem JS, todas as perguntas aparecem juntas)
    function iniciarDiagnostico() {
        const form = document.querySelector("[data-diagnostico]");
        if (!form) return;

        const etapas = Array.from(form.querySelectorAll("[data-diag-step]"));
        const anterior = form.querySelector("[data-diag-prev]");
        const proxima = form.querySelector("[data-diag-next]");
        const enviar = form.querySelector("[data-diag-submit]");
        const atual = form.querySelector("[data-diag-atual]");
        const titulo = form.querySelector("[data-diag-titulo]");
        const barra = form.querySelector("[data-diag-barra]");

        // começa na primeira etapa com erro vindo do servidor
        let indice = Math.max(0, etapas.findIndex(function (etapa) {
            return etapa.classList.contains("has-error");
        }));

        form.classList.add("is-wizard");

        function respondida(etapa) {
            return etapa.querySelector("input:checked") !== null;
        }

        function mostrar(novoIndice, direcao) {
            indice = novoIndice;

            etapas.forEach(function (etapa, i) {
                const ativa = i === indice;
                etapa.hidden = !ativa;
                etapa.classList.toggle("is-active", ativa);
                etapa.classList.toggle("from-back", ativa && direcao === "voltar");
            });

            const ultima = indice === etapas.length - 1;
            anterior.hidden = indice === 0;
            proxima.hidden = ultima;
            enviar.hidden = !ultima;

            atual.textContent = indice + 1;
            titulo.textContent = etapas[indice].querySelector("legend").textContent.replace(/^\s*\d+\s*/, "").trim();
            barra.style.width = ((indice + 1) / etapas.length) * 100 + "%";
        }

        function validar(etapa) {
            const ok = respondida(etapa);
            const erro = etapa.querySelector("[data-diag-erro]");
            etapa.classList.toggle("has-error", !ok);
            if (erro) erro.hidden = ok;
            return ok;
        }

        proxima.addEventListener("click", function () {
            if (!validar(etapas[indice])) return;
            mostrar(indice + 1, "avancar");
            form.scrollIntoView({ behavior: "smooth", block: "start" });
        });

        anterior.addEventListener("click", function () {
            mostrar(indice - 1, "voltar");
        });

        etapas.forEach(function (etapa) {
            etapa.addEventListener("change", function () {
                if (respondida(etapa)) validar(etapa);
            });
        });

        form.addEventListener("submit", function (evento) {
            const pendente = etapas.findIndex(function (etapa) {
                return !respondida(etapa);
            });

            if (pendente !== -1) {
                evento.preventDefault();
                mostrar(pendente, "voltar");
                validar(etapas[pendente]);
            }
        });

        mostrar(indice, "avancar");
    }

    // fade de saída (body.page-leaving) em links e formulários com data-page-transition
    function iniciarTransicaoDePagina(semAnimacao) {
        const DURACAO = 280;

        document.querySelectorAll("a[data-page-transition]").forEach(function (link) {
            link.addEventListener("click", function (evento) {
                if (
                    semAnimacao ||
                    evento.defaultPrevented ||
                    evento.button !== 0 ||
                    evento.metaKey || evento.ctrlKey || evento.shiftKey || evento.altKey ||
                    link.target === "_blank"
                ) return;

                evento.preventDefault();
                document.body.classList.add("page-leaving");

                setTimeout(function () {
                    window.location.href = link.href;
                }, DURACAO);
            });
        });

        document.querySelectorAll("form[data-page-transition]").forEach(function (form) {
            form.addEventListener("submit", function (evento) {
                if (semAnimacao || evento.defaultPrevented) return;
                // o envio segue normalmente; a página some enquanto o servidor responde
                document.body.classList.add("page-leaving");
            });
        });

        // ao voltar pelo botão "voltar" o navegador pode restaurar a página já apagada
        window.addEventListener("pageshow", function (evento) {
            if (evento.persisted) document.body.classList.remove("page-leaving");
        });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", iniciarOperos, { once: true });
    } else {
        iniciarOperos();
    }

    function iniciarAssistenteOperos() {
    const container = document.querySelector(".operos-chat");

    if (!container) return;

    const toggle = container.querySelector("[data-chat-toggle]");
    const painel = container.querySelector("[data-chat-panel]");
    const fechar = container.querySelector("[data-chat-close]");
    const limpar = container.querySelector("[data-chat-clear]");
    const formulario = container.querySelector("[data-chat-form]");
    const campo = container.querySelector("[data-chat-input]");
    const mensagens = container.querySelector("[data-chat-messages]");
    const sugestoes = container.querySelector("[data-chat-suggestions]");
    const botaoEnviar = container.querySelector("[data-chat-send]");

    const url = container.dataset.chatUrl;
    const chaveHistorico = "operos_chat_history_v1";

    const mensagemInicial =
        "Olá! Sou o assistente virtual do Operos. Como posso te ajudar?";

    let historico = carregarHistorico();
    let enviando = false;

    function carregarHistorico() {
        try {
            const salvo = sessionStorage.getItem(chaveHistorico);
            const dados = salvo ? JSON.parse(salvo) : [];

            if (!Array.isArray(dados)) return [];

            return dados.filter(function (item) {
                return item &&
                    (item.role === "user" || item.role === "assistant") &&
                    typeof item.content === "string";
            }).slice(-10);

        } catch (erro) {
            return [];
        }
    }

    function salvarHistorico() {
        try {
            sessionStorage.setItem(
                chaveHistorico,
                JSON.stringify(historico.slice(-10))
            );
        } catch (erro) {
        }
    }

function escaparHTML(texto) {
    return texto.replace(/[&<>"']/g, function (caractere) {
        const entidades = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        };

        return entidades[caractere];
    });
}

function formatarMarkdown(texto) {
    const linhas = escaparHTML(texto).split(/\r?\n/);

    let html = "";
    let listaAberta = false;

    linhas.forEach(function (linha) {
        const item = linha.match(/^\s*[-*]\s+(.+)$/);

        if (item) {
            if (!listaAberta) {
                html += "<ul>";
                listaAberta = true;
            }

            html += "<li>" + formatarTexto(item[1]) + "</li>";
            return;
        }

        if (listaAberta) {
            html += "</ul>";
            listaAberta = false;
        }

        if (!linha.trim()) {
            return;
        }

        let conteudo = linha.trim();

        conteudo = conteudo.replace(
            /^\#{1,3}\s+/,
            ""
        );

        html += "<p>" + formatarTexto(conteudo) + "</p>";
    });

    if (listaAberta) {
        html += "</ul>";
    }

    return html;
}

function formatarTexto(texto) {
    return texto
        .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
        .replace(/\*([^*]+)\*/g, "<em>$1</em>");
}

function criarMensagem(texto, papel) {
    const mensagem = document.createElement("div");

    mensagem.className =
        "operos-chat-message operos-chat-message-" + papel;

    if (
        papel === "assistant" &&
        window.marked &&
        window.DOMPurify
    ) {
        const html = window.marked.parse(texto, {
            gfm: true,
            breaks: true
        });

        mensagem.innerHTML = window.DOMPurify.sanitize(html, {
            USE_PROFILES: {
                html: true
            }
        });

    } else {
        mensagem.textContent = texto;
    }

    mensagens.appendChild(mensagem);

    mensagens.scrollTop = mensagens.scrollHeight;

    return mensagem;
}

    function mostrarMensagemInicial() {
        mensagens.innerHTML = "";

        criarMensagem(mensagemInicial, "assistant");

        sugestoes.hidden = false;
    }

    function renderizarHistorico() {
        mensagens.innerHTML = "";

        if (!historico.length) {
            mostrarMensagemInicial();
            return;
        }

        historico.forEach(function (item) {
            criarMensagem(item.content, item.role);
        });

        sugestoes.hidden = true;
    }

    let timerFechamento = null;

    function painelAberto() {
        return !painel.hidden && !painel.classList.contains("is-closing");
    }

    function abrirPainel() {
        clearTimeout(timerFechamento);
        painel.classList.remove("is-closing");
        painel.hidden = false;
        painel.setAttribute("aria-hidden", "false");

        toggle.setAttribute("aria-expanded", "true");

        container.classList.add("is-open");

        campo.focus();

        mensagens.scrollTop = mensagens.scrollHeight;
    }

    function fecharPainel() {
        if (!painelAberto()) return;

        // roda a animação de saída e só depois esconde o painel
        painel.classList.add("is-closing");
        painel.setAttribute("aria-hidden", "true");

        const reduzirMovimento = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        timerFechamento = setTimeout(function () {
            painel.hidden = true;
            painel.classList.remove("is-closing");
        }, reduzirMovimento ? 0 : 200);

        toggle.setAttribute("aria-expanded", "false");

        container.classList.remove("is-open");

        toggle.focus();
    }

    function obterTokenCSRF() {
        const token = formulario.querySelector(
            "[name=csrfmiddlewaretoken]"
        );

        return token ? token.value : "";
    }

    function ajustarCampo() {
        campo.style.height = "auto";

        campo.style.height =
            Math.min(campo.scrollHeight, 110) + "px";
    }

    function definirEnvioAtivo(ativo) {
        enviando = ativo;

        campo.disabled = ativo;
        botaoEnviar.disabled = ativo;
        limpar.disabled = ativo;

        formulario.classList.toggle("is-sending", ativo);
    }

    async function enviarMensagem(texto) {
        if (enviando || !texto.trim()) return;

        const pergunta = texto.trim();

        historico.push({
            role: "user",
            content: pergunta
        });

        historico = historico.slice(-10);

        salvarHistorico();

        criarMensagem(pergunta, "user");

        sugestoes.hidden = true;

        campo.value = "";

        ajustarCampo();

        definirEnvioAtivo(true);

        const digitando = document.createElement("div");

        digitando.className = "operos-chat-typing";

        digitando.setAttribute(
            "aria-label",
            "Assistente está digitando"
        );

        digitando.innerHTML =
            "<span></span><span></span><span></span>";

        mensagens.appendChild(digitando);

        mensagens.scrollTop = mensagens.scrollHeight;

        try {
            const resposta = await fetch(url, {
                method: "POST",

                credentials: "same-origin",

                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": obterTokenCSRF()
                },

                body: JSON.stringify({
                    messages: historico
                })
            });

            const dados = await resposta.json();

            digitando.remove();

            if (!resposta.ok) {
                throw new Error(
                    dados.erro || "Não foi possível enviar a mensagem."
                );
            }

            historico.push({
                role: "assistant",
                content: dados.reply
            });

            historico = historico.slice(-10);

            salvarHistorico();

            criarMensagem(dados.reply, "assistant");

        } catch (erro) {
            digitando.remove();

            if (
                historico.length &&
                historico[historico.length - 1].role === "user" &&
                historico[historico.length - 1].content === pergunta
            ) {
                historico.pop();
                salvarHistorico();
            }

            criarMensagem(
                erro.message || "Não consegui responder agora. Tente novamente.",
                "error"
            );

        } finally {
            definirEnvioAtivo(false);
            campo.focus();
        }
    }

    toggle.addEventListener("click", function () {
        if (!painelAberto()) {
            abrirPainel();
        } else {
            fecharPainel();
        }
    });

    fechar.addEventListener("click", fecharPainel);

    // botões fora do chat (ex.: páginas da Comunidade) que abrem o assistente
    document.querySelectorAll("[data-open-chat]").forEach(function (botao) {
        botao.addEventListener("click", function () {
            if (!painelAberto()) abrirPainel();
        });
    });

    limpar.addEventListener("click", function () {
        historico = [];

        salvarHistorico();

        mostrarMensagemInicial();

        campo.focus();
    });

    formulario.addEventListener("submit", function (evento) {
        evento.preventDefault();

        enviarMensagem(campo.value);
    });

    campo.addEventListener("input", ajustarCampo);

    campo.addEventListener("keydown", function (evento) {
        if (evento.key === "Enter" && !evento.shiftKey) {
            evento.preventDefault();

            formulario.requestSubmit();
        }
    });

    container.querySelectorAll("[data-chat-suggestion]").forEach(
        function (botao) {
            botao.addEventListener("click", function () {
                enviarMensagem(botao.dataset.chatSuggestion);
            });
        }
    );

    document.addEventListener("keydown", function (evento) {
        if (evento.key === "Escape" && painelAberto()) {
            fecharPainel();
        }
    });

    renderizarHistorico();

    if (window.lucide) {
        window.lucide.createIcons({ root: container });
    }
}


})();