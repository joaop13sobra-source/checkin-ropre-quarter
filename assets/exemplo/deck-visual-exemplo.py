# Exemplo de deck livre com o kit visual (scripts/visual_kit.py). Cliente fictício, números ilustrativos.
# Mostra cada componente uma vez, na ordem de um deck de aprovação de estrutura de campanha.
# Rodar (pasta atual qualquer): python3 deck-visual-exemplo.py <pasta de saída>
import os, sys
SKILL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(SKILL, "scripts"))
from visual_kit import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.getcwd(), "deck-visual-exemplo-deploy")
LOGO = "assets/colli-red.png"  # num cliente real: assets/cliente-logo.png (logo transparente, 1024x1024)

capa("Cliente Exemplo", "Estrutura de campanha", "Do anúncio ao pedido: formulário, régua de tiers, planilha-CRM e automações · para aprovação do time", LOGO)
sumario("Cliente Exemplo · Estrutura de campanha", "O que vamos<br>aprovar hoje",
        [("A lógica", ["Hoje x com a estrutura", "O caminho do lead"]), ("Formulário e régua", ["As perguntas", "Como o valor nasce", "Tiers"]),
         ("Campanhas", ["Estrutura", "Públicos", "Palavras-chave"]), ("Planilha e automações", ["A planilha", "Etapas", "WhatsApp"]), ("Para aprovar", ["Linha do tempo"])])

divisor(1, "A lógica", "Por que essa estrutura, e o caminho que cada lead faz até virar pedido.", ["Hoje x com a estrutura", "O caminho do lead"], eyebrow="Cliente Exemplo · estrutura de campanha")
slide("Hoje x com a estrutura",
      head("01 · A lógica", "Hoje o lead some entre o anúncio e o pedido. Com a estrutura, cada passo fica registrado")
      + fill(trilha("Hoje", "#5f5a5a", "alert", chev([("database", "Anúncio", "sem objetivo claro"), ("message", "WhatsApp", "conversa solta"), ("alert", "?", "ninguém registra"), ("sale", "Pedido", "sem origem")],
                                                    ["#8f8a8a", "#7d7878", "#141414", "#5f5a5a"]), ["Mídia otimizada para quem só olha", "Atendimento no celular", "<b>A conversa não vira orçamento</b>", "Ninguém sabe o que vendeu"])
             + trilha("Com a estrutura", "var(--v4-red)", "check", chev([("database", "Anúncio", "cadastro"), ("page", "Formulário", "4 perguntas"), ("bolt", "Nota e tier", "na hora"), ("message", "WhatsApp", "em segundos"), ("sale", "Pedido", "com origem")],
                                                                      ["#7f1d1d", "#c8102e", "#e0301e", "#2f9a5c", "#13633a"]), ["Campanha de cadastro", "Dados que qualificam", "Prioridade", "Mensagem com o pedido", "Custo por pedido"])
             + callout("O título de todo slide é a conclusão. Trilha cinza = como é hoje; trilha do vermelho ao verde = como fica."), 30))

divisor(2, "Formulário<br>e régua", "Poucas perguntas e uma conta simples dizem quanto cada lead vale.", ["Perguntas", "Valor", "Tiers"], eyebrow="Cliente Exemplo · estrutura de campanha")
slide("As perguntas",
      head("02 · Formulário", "Quatro toques no celular contam quem é, o que quer, quanto e para quando")
      + row(phone(ig_form(LOGO, "Cliente Exemplo", "Título do formulário", "Para quem é?", ["Opção A", "Opção B", "Opção C", "Revenda"]))
            + '<div style="flex:1;display:flex;flex-direction:column;gap:12px">'
            + qscr(1, "Para quem é?", ["Opção A", "Opção B", "Opção C", "Revenda"], {"Opção B": "up", "Revenda": "x"})
            + qscr(2, "O que precisa?", ["Produto 1", "Produto 2", "Kit"], {"Kit": "up"})
            + qscr(3, "Quantas unidades?", ["Até 20", "21 a 50", "51 a 150", "Mais de 150"], {"Mais de 150": "up"})
            + qscr(4, "Para quando?", ["Até 15 dias", "15 a 30 dias", "Sem data"], {"Sem data": "x"}) + "</div>", 40))
slide("Como o valor nasce",
      head("02 · Régua", "Valor do lead = chance × ticket. Cada resposta empurra a conta para cima ou para baixo")
      + row('<div style="flex:1">' + escada_valor([("Referência", "chance 10% · ticket R$ 1.000", 100, "B"), ("+ kit", "chance 13%", 227, "B"), ("+ mais unidades", "chance 15%", 665, "S"), ("+ prazo curto", "chance 21%", 929, "S")]) + "</div>"
            + '<div style="flex:0 0 360px;display:flex;flex-direction:column;gap:12px">' + card("A conta", "10% × R$ 1.000 = R$ 100", "Perfil de referência.") + card("O exemplo", "De R$ 100 para R$ 929", "Mais unidades e prazo curto.", "hi") + "</div>", 34, "flex-end"))
slide("Pesos por resposta",
      head("02 · Régua", "Barras divergentes: verde aumenta a chance, vermelho diminui, o centro é a referência", 38)
      + barras_peso([("👥", "Para quem", [("Opção A", 1.0, 1), ("Opção B", 1.3, 1.3), ("Opção C", .6, .4), ("Revenda", None, None)]),
                     ("🔢", "Unidades", [("Até 20", .7, .35), ("21 a 50", 1.0, 1), ("51 a 150", 1.2, 2.5), ("Mais de 150", 1.2, 5)])]))
slide("Tiers",
      head("02 · Tiers", "Uma escada de quatro degraus diz quem atender primeiro e quanto cada lead vale")
      + row('<div style="flex:1">' + piramide([("S", "R$ 600 ou mais · nota 9 e 10", "chamar em até 15 min", "MQL_S"), ("A", "R$ 250 a 599 · nota 8", "em até 1 h", "MQL_A"),
                                              ("B", "R$ 100 a 249 · nota 6 e 7", "no mesmo dia", "MQL_B"), ("C", "abaixo de R$ 100 · nota 1 a 5", "até o dia seguinte", "MQL_C")]) + "</div>"
            + '<div style="flex:0 0 360px;display:flex;flex-direction:column;gap:12px">' + card("Gate", "S + A entre 15% e 45%", "Fora disso, revisar os cortes.", "hi") + "</div>", 34))
slide("Exemplos",
      head("02 · Exemplos", "Personagens com valor, barra e selo deixam a régua concreta")
      + fill(grid(persona("🏢", "Empresa", "Kit · mais de 150 · 15 a 30 dias", "R$ 2.956", "nota 10", "S", 100, "#13633a")
                  + persona("⚽", "Organizador", "Kit · 51 a 150 · 15 a 30 dias", "R$ 929", "nota 9", "S", 56, "#13633a")
                  + persona("🎁", "Pessoa física", "Até 20 · 15 a 30 dias", "R$ 12", "nota 2", "C", 6, "#e06b2c"), 3)))

divisor(3, "Campanhas", "Estrutura, públicos e palavras-chave.", ["Estrutura", "Públicos", "Palavras"], eyebrow="Cliente Exemplo · estrutura de campanha")
slide("Estrutura",
      head("03 · Campanhas", "Organograma: conta, campanhas, conjuntos e anúncio numa imagem só")
      + fill(arvore("Conta de anúncios · objetivo Cadastros", "segmentação comum a todas",
                    [("Campanha | Região 1", "R$ 10/dia", [("00", "Público A"), ("01", "Público B"), ("02", "Público C"), ("03", "Remarketing")], "Ad 01", "em todos os conjuntos", ""),
                     ("Campanha | Região 2", "R$ 7/dia", [("00", "Público A"), ("01", "Público B"), ("02", "Público C"), ("03", "Remarketing")], "Ad 01", "em todos os conjuntos", "")]), 10))
slide("Públicos",
      head("03 · Públicos", "Cards de público com barras de alcance por região")
      + fill(grid(publico("🎪", 0, "Público A", "Descrição curta dos interesses.", [("Região 1", 5.9), ("Região 2", 15.8)], cls="hi")
                  + publico("⚽", 1, "Público B", "Descrição.", [("Região 1", 9.2), ("Região 2", 26.7)])
                  + publico("🔁", 2, "Remarketing", "Engajou, abriu o formulário ou visitou o site."), 3)))
slide("Palavras-chave",
      head("03 · Google", "Temas em colunas, palavras em chips: bege ativa, amarelo condicional, riscado pausado")
      + fill(palavras([("G1", "Tema 1", "≈ 42%", [("Grupo", ["palavra um", "palavra dois"], ""), ("Pausado", ["palavra três"], "p")]),
                       ("G2", "Tema 2", "≈ 37%", [("Grupo", ["palavra quatro"], ""), ("Se der", ["palavra cinco"], "c")]),
                       ("G3", "Tema 3", "≈ 21%", [("Grupo", ["palavra seis", "palavra sete"], "")])])))
slide("Anúncio e negativas",
      head("03 · Google", "O anúncio repete a busca; as negativas tiram quem não compra")
      + row('<div style="flex:1">' + serp("busca de exemplo", "site.com.br › categoria", "Título do Anúncio | Benefício | Marca", "Descrição curta com o próximo passo.", ["Sitelink 1", "Sitelink 2", "Sitelink 3", "Sitelink 4"], ["Destaque 1", "Destaque 2"]) + "</div>"
            + '<div style="flex:0 0 480px" class="card vs"><div class="vs-k">Palavras negativas</div>' + negativas([("Em todas", ["revenda", "atacado", "emprego"]), ("Tema 1", ["termo fora"])]) + "</div>", 26, "stretch"))
slide("Dois canais juntos",
      head("03 · Canais", "Duas trilhas lado a lado mostram como os canais se completam")
      + fill(duas_trilhas(("📣", "Canal 1", [("Vê o anúncio", "#7f1d1d"), ("Responde", "#c8102e"), ("WhatsApp", "#2f9a5c")], card("Quem", "Ainda não procura", ""), "m"),
                          ("🔍", "Canal 2", [("Busca", "#141414"), ("Clica", "#4a0004"), ("WhatsApp", "#2f9a5c")], card("Quem", "Já procura", ""), "g"))))

divisor(4, "Planilha<br>e automações", "A planilha faz o papel de CRM; automações mantêm ela viva.", ["Planilha", "Etapas", "WhatsApp"], eyebrow="Cliente Exemplo · estrutura de campanha")
slide("A planilha",
      head("04 · Planilha-CRM", "Mockup da planilha com as colunas coloridas por quem preenche")
      + fill(planilha("Cliente Exemplo | Leads", "aba Leads", [("Formulário", 3, "r"), ("IA", 2, "g"), ("Comercial", 1, "m")],
                      [("Nome", "r"), ("Produto", "r"), ("Tier", "r"), ("Etapa", "g"), ("Próximos passos", "g"), ("Valor do pedido", "m")],
                      [["Ana (exemplo)", "Kit · 51 a 150", "S", '<span class="et">Qualificado</span>', "Enviar orçamento", ""],
                       ["Bruno (exemplo)", "Até 20", "C", '<span class="et l">Lead</span>', "Segunda mensagem", ""]])),
      fonte="Linhas ilustrativas: sempre avisar no rodapé quando o mockup não é dado real.")
slide("Etapas do funil",
      head("04 · Funil", "Funil em trapézios com as saídas embaixo")
      + row('<div style="flex:0 0 640px">' + funil_trapezios([("Lead", "não respondeu", "#a19c9c"), ("Conexão", "respondeu", "#8f8a8a"), ("Em qualificação", "falando do pedido", "#d9971a"),
                                                             ("Qualificado", "evento, quantidade e data", "#2f9a5c"), ("Proposta enviada", "orçamento", "#1e8a4c"), ("Venda", "pagou", "#0f5c31")],
                                                            [("Perdido", "desistiu", "#c8102e"), ("Desqualificado", "fora do perfil", "#8f8a8a")]) + "</div>"
            + '<div style="flex:0 0 400px">' + card("Corte", "Qualificado ou mais", "O indicador de previsibilidade.", "ok") + "</div>", 40))
slide("WhatsApp e leitura",
      head("04 · Automações", "Celular com a conversa real e a seta da IA levando ao resultado")
      + row(phone(whatsapp(LOGO, "Lead de teste", "hoje", [("auto", "Mensagem automática"), ("in", "Oi, é um campeonato"), ("audio", "“Quero fechar 50 medalhas”"), ("out", "Já te mando o orçamento!")]))
            + ia_seta()
            + '<div style="flex:1;display:flex;flex-direction:column;gap:10px">' + grid(card("Etapa", "Qualificado", "", "ok") + card("Atendimento", "4 de 5", "", "hi"), 2)
            + card("Próximos passos", "", "① Confirmar quantidade ② enviar orçamento ③ combinar a arte.") + "</div>", 26))

divisor(5, "Para aprovar", "A linha do tempo e o que vamos medir.", ["Linha do tempo"], eyebrow="Cliente Exemplo · estrutura de campanha")
slide("Linha do tempo",
      head("05 · Próximos passos", "Linha do tempo com bolinhas: agora em vermelho cheio, parada em cinza, futuro em verde")
      + fill(linha_do_tempo([("on", "hoje", "Aprovação", "Deck e verba"), ("", "semana 2", "No ar", "Campanhas"), ("", "semana 4", "Gate", "S + A"), ("st", "feriado", "Parada", "Quem atende?"), ("g", "mês 2", "CRM", "Migra"), ("g", "a cada 30 dias", "Recalibrar", "Com vendas")])))

n = montar(OUT, "Cliente Exemplo | Deck visual")
print("ok", n, "slides em", OUT)
