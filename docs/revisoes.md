# Revisões editoriais

Registro da skill `revisar-edicao` (notas de 0 a 10 por checagem).

## 2026-11-09 (segunda)
Edição: 70 itens, 47,5 min, Gemini (1 falha de IA), seção Checagem vazia.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 7 | 6 fiéis à fonte. "Apple reduziu o preço do MacBook Air" (a fonte fala de desconto no varejo, não da Apple). Clima: "colapso iminente" e "relatórios da ONU" sem respaldo direto nas fontes (Nature e Folha falam em ultrapassagem iminente de 1,5 °C). |
| Equilíbrio | 7 | Brasil 36%, EUA 24%, Ásia 20%, Europa 11%; América Latina e global 4% cada. Seção Checagem vazia (2º dia seguido); Saúde só 4 itens, um deles fora do tema (PM atira em van em Brasília). |
| Fontes oficiais/multilaterais | 4 | cerca de 15% dos itens identificados (meta 25%). Agência Gov, IBGE, FMI e STF seguem pausadas. |
| Locução | 9 | Números por extenso, sem URLs nem markdown. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 3 frases por item. |

Diagnóstico da Checagem: os 4 checadores com RSS (Lupa, G1 Fato ou Fake, Aos Fatos, Estadão Verifica) não publicaram
nada desde sexta 06/11; com janela de 26 h o fim de semana e a segunda ficam sem checagem.

Mudanças: janela própria de 72 h para fontes de checagem (`janela_horas` em `config/fontes.yaml`), sem repetir links
já lidos nas 3 edições anteriores (`coletor.links_publicados`); Aos Fatos e Estadão Verifica adicionados (validados no
Actions em 09/11). Precisão e fontes oficiais: acompanhar na próxima revisão antes de mexer em prompts/pesos.

## 2026-11-16 (segunda)
Edição: 77 itens, 37,8 min, Gemini (0 falhas de IA), publicada às 06:00. Checagem com só 2 itens.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 7 | 5 fiéis à fonte (Unicamp/chorume, Alibaba Qwen4-Max, Inmet, Nvidia/Bessent, Leão XIV na Amazônia). Pet Genoma: o faturamento de uma empresa virou "empresas do setor faturam centenas de milhares". Seguros: a IA expandiu a sigla CQCS como "Centro de Qualificação em Serviços" (inventado). Apple/OpenEvidence com link digitado errado. |
| Equilíbrio | 7 | Brasil 37%, Europa 19%, EUA 16%, Ásia 16%, América Latina 10%, global 3%. A Europa está inflada: notícias do Iêmen de BBC World e France 24 saem marcadas "europa" (região da fonte, não do fato). Checagem com 1 checagem real (Lupa) + 1 item de outro tema. |
| Fontes oficiais/multilaterais | 3 | 10% dos itens de notícia (17% contando os números do dia do BCB/Câmara/Senado). Mesmas 4 fontes pausadas. |
| Locução | 9 | Números por extenso, sem URLs nem markdown. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 4 frases por item. |

Achado sistemático: de 10 a 16/11 a IA copiou com erro de 4 a 12 links por edição ("theverge.com" virou
"verge.com", "lula-em-2018" virou "lula-in-2018", URLs encurtadas). O link do texto/site quebrava e o item perdia o
cartão de citação com QR code.

Mudanças: `ilustracoes.citacoes` agora troca cada link da IA pelo link coletado mais parecido (mesmo domínio,
semelhança ≥ 0,9, ou prefixo único quando a IA encurta a URL); links de outras origens (BCB, agendas) ficam como
estão. Nas edições de 10 a 16/11 isso recuperaria 54 de 58 links quebrados, sem nenhuma troca errada nos casos
conferidos. Teste `test_citacao_corrige_link_digitado_errado_pela_ia`.

A acompanhar: região pelo fato e não pela fonte (Iêmen como "europa"); Checagem fraca às segundas, porque os
checadores quase não publicam no fim de semana e os itens de sexta já foram ao ar no sábado e no domingo.

## 2026-11-23 (segunda)
Edição: 81 itens (70 de notícia), 37,5 min, Gemini (0 falhas de IA), publicada às 06:00 com MP3 e MP4.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 7 | 6 fiéis à fonte (Meta/Índia, Chalmers/Austrália, Polônia/Rússia, biogás China–Argentina, streaming do Brics, Índia–Singapura). Bolsas asiáticas: "Hong Kong no nível mais baixo em dezenas de meses" não está na Euronews, que só diz que as bolsas "lutaram para se recuperar" ("despencam" exagera). Bessent/Huang: a frase "após ele próprio sugerir a contradição" deturpa a fonte (Bessent tinha pedido um CEO de fora da empresa). |
| Equilíbrio | 4 | Brasil 20% (14 de 70), abaixo da meta de 30% pela 1ª vez (16 a 22/11: 30% a 41%); Europa 27%, Ásia 24%, EUA 20%, América Latina 7%, global 1%. Política sem nenhum item do Brasil; Checagem com 7 de 8 itens da Espanha (Maldita.es/Newtral, checadores BR sem nada novo no fim de semana); Seguros com 7 de 9 dos EUA. |
| Fontes oficiais/multilaterais | 2 | 4 de 70 itens de notícia (6%), 15% contando os números do dia. Agência Gov, IBGE, FMI e STF seguem pausadas. |
| Locução | 9 | Sem URLs nem markdown; dígitos só no bloco de números (sem IA). |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 4 frases por item. |

Achado: a deduplicação somava relevância também para quase-duplicatas da mesma fonte. As 4 previsões do tempo do
G1 (Brasília, Porto Alegre, Caxias do Sul, Joinville) viraram um item com relevância 4 (nota 7,0) e ganharam a 1ª vaga
Brasil em Política, à frente de notícias reais; a IA descartou o item e a seção ficou sem Brasil. Isso ocorre quase
todo dia (1 a 6 previsões por edição de 16 a 22/11).

Mudança: `coletor.deduplicar` só soma relevância quando a duplicata vem de outra fonte (teste
`test_deduplicacao_da_mesma_fonte_nao_aumenta_relevancia`).

A acompanhar: participação do Brasil às segundas (fim de semana com pouca política nacional) e Checagem dominada por
checadores espanhóis às segundas; se o Brasil ficar abaixo de 30% de novo, reforçar fontes BR de política (Poder360,
Agência Câmara/Senado) antes de mexer em `PESO_REGIAO`.

## 2026-11-30 (segunda)
Edição: 73 itens (65 de notícia), 37,0 min, Gemini (0 falhas de IA), publicada às 06:00 com MP3 e MP4.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (6 itens sorteados) | 8 | Fiéis à fonte: foguete sul-coreano em Alcântara (Agência Brasil), Banco da Coreia e chips (Korea Herald), força internacional em Gaza (SCMP), notebooks gamer (The Verge), Jensen Huang no Congresso (Guardian). Hong Kong: "a medida encerra o modelo de subsídios" transforma uma declaração da secretária em medida. No item de Huang o texto escrito saiu com "acessos de芯片 da China" (chinês no meio do português); a locução da seção estava limpa. |
| Equilíbrio | 6 | Brasil 28% (18 de 65), perto da meta de 30% (20% na segunda passada); Europa 26%, Ásia 22%, EUA 18%, América Latina 5%. Seguros com 2 itens e Saúde com 3: as fontes do setor de seguros (todas) e Fiocruz, OMS e STAT tiveram 0 itens nas 26 h até 03:16 de segunda. |
| Fontes oficiais/multilaterais | 2 | 7 de 65 itens de notícia (11%). Agência Gov, IBGE, FMI e STF seguem pausadas. |
| Locução | 9 | Sem URLs nem markdown. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 4 frases por item. |

Mudanças: janela de 72 h (com o filtro de links já lidos nas 3 edições anteriores, como na Checagem) para as 8 fontes
de seguros e para Agência Fiocruz, OMS e STAT News; `idioma.sem_cjk` remove chinês/japonês/coreano do texto e do
roteiro que a IA devolve (teste `test_normalizar_remove_caracteres_chineses_da_ia`).

A acompanhar: Seguros e Saúde na edição de amanhã; Brasil às segundas (reforçar Poder360 se cair abaixo de 30% de novo).

## 2026-12-07 (segunda)
Edição: 70 itens de notícia, 36,7 min, Gemini (0 falhas de IA), publicada às 06:00 com MP3 e MP4.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 8 | Fiéis à fonte: Lei da Dosimetria no STF (Agência Brasil), YouTube e música feita por IA (The Verge), LG e TVs com IA agente (Korea Herald), lojistas do Etsy (Guardian), pregão "23/5" nos EUA (NPR), psicodélicos e a FDA (STAT), prêmio de jornalismo em seguros (CQCS). CQCS: "uma das principais vitrines" é opinião da IA, não está na fonte. ONU (El País): texto vago ("uma candidatura específica") omite os nomes que a fonte dá (Nusseibeh, apoiada pelos EUA, e Grynspan). |
| Equilíbrio | 7 | Brasil 32% (23 de 70), acima da meta (28% e 20% nas segundas anteriores); Europa 23%, EUA 19%, Ásia 13%, América Latina 10%, global 3%. Política com só 1 item do Brasil; Checagem com 6 de 8 itens da Espanha (padrão das segundas). |
| Fontes oficiais/multilaterais | 2 | 7 de 70 itens (10%). Agência Gov, IBGE, FMI e STF seguem pausadas. |
| Locução | 9 | Sem URLs nem markdown; números por extenso. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 3 frases por item. |

Mudanças: nenhuma (sem falha grave de precisão; Brasil dentro da meta).

A acompanhar: Política com pouco Brasil e Checagem espanhola às segundas; fontes oficiais abaixo de 25% (depende de
substitutos para as 4 fontes pausadas).

## 2026-12-14 (segunda)
Edição: 72 itens de notícia, 40,2 min, Gemini (1 falha de IA), publicada às 06:00 com MP3 e MP4.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 8 | Fiéis à fonte: Zeekr na Coreia do Sul (SCMP), Lula e o G20 (InfoMoney), hospital em Zaporíjia (Euronews), desinformação russa na França (Newtral/NewsGuard), Lee Majors e o Pé Grande (NYT). Woolworths (Guardian): "outros órgãos federais" generaliza a fonte, que cita Australia Post e 1Bill. Covid (Fiocruz): "busca conter novas ondas" é acréscimo da IA. Naufrágio no RS saiu em modo extrativo (frase copiada da Agência Brasil). |
| Equilíbrio | 7 | Brasil 37% (27 de 72), melhor segunda até agora; Ásia 18%, EUA 18%, Europa 15%, América Latina 7%, global 4%. Política com 2 itens do Brasil; Checagem com 8 de 8 itens da Espanha (padrão das segundas: checadores brasileiros sem novidade no fim de semana e Aos Fatos falhando). Saúde com naufrágio e bombardeio, que não são pauta de saúde. |
| Fontes oficiais/multilaterais | 2 | 7 de 72 itens (10%). Agência Gov, IBGE, FMI e STF seguem pausadas. |
| Locução | 9 | Sem URLs, markdown nem caracteres asiáticos; números por extenso. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 3 frases por item. |

Mudanças: nenhuma (sem falha grave de precisão; Brasil dentro da meta).

A acompanhar: Checagem só espanhola às segundas (3ª semana seguida) e Saúde completada com itens fora do tema.

## 2026-12-21 (segunda)
Edição: 93 itens de notícia, 39,0 min, Gemini (0 falhas de IA), publicada às 06:00 com MP3 e MP4.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 8 | Fiéis à fonte: Coreia do Sul e tropas dos EUA (CNA), OpenAI suspende modelo EIM1 (DW/Euronews), Orgulho LGBTI+ na Hungria (Newtral), Po Pin Chau (SCMP), controle de exportação de chips (Euronews/TechCrunch), compras de Natal (Agência Brasil). CQCS (roubo de cargas): as duas últimas frases são comentário da IA, não estão na fonte. Anthropic no FT (InfoMoney): "papel de liderança na definição dos rumos éticos" é acréscimo da IA. Euronews chamada de "agência". |
| Equilíbrio | 7 | Brasil 34% (32 de 93); Europa 23%, EUA 20%, Ásia 13%, América Latina 9%, global 1%. Política recebeu esqui (Braathen) e chuva no Rio, notícias sem palavra-chave que caíam em Política por padrão. Saúde com lesão de jogador e julgamento de Maradona. Checagem 9 de 9 da Espanha (4ª segunda seguida). |
| Fontes oficiais/multilaterais | 4 | 17 de 93 itens (18%), melhor marca desde novembro, ainda abaixo de 25%. |
| Locução | 9 | Sem URLs nem markdown; números por extenso. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 4 frases por item. |

Mudanças: palavras de esporte (Cultura) e de tempo severo (Clima) no classificador, para tirar essas notícias de
Política; Climate Home News (403 desde 27/11, pausada) trocada por InfoAmazonia.

A acompanhar: Checagem só espanhola às segundas; frases de comentário da IA no fim dos itens (CQCS, Anthropic).

## 2026-12-28 (segunda)
Edição: 71 itens de notícia, 38,2 min, Gemini (0 falhas de IA), publicada às 06:00 com MP3 e MP4.

| Checagem | Nota | Observação |
|---|---|---|
| Precisão (8 itens sorteados) | 8 | Fiéis à fonte: Charter x Lakers e glifosato (Insurance Journal), onda de calor na Bolívia (BBC), vídeo de sirenes em Havana (Newtral), show punk em Kuala Lumpur (SCMP), ciência indígena (Agência Brasil), mercados em 2027 (Euronews). Pasta de dente (El País): "casos específicos de salivação humana" é paráfrase vaga da fonte (uma mulher que protegia das cáries com os beijos). SCMP: "mais de uma tonelada" correto (1,2 t). |
| Equilíbrio | 5 | Brasil só 23% (16 de 71), abaixo da meta pela 3ª edição desde o Natal (25/12: 26%, 27/12: 17%); EUA 24%, Europa 25%, Ásia 18%, América Latina 8%. Seguros recebeu itens sem relação com seguros vindos do Insurance Journal (glifosato, Lakers). Checagem 8 de 8 da Espanha (5ª segunda seguida). |
| Fontes oficiais/multilaterais | 3 | 12 de 71 itens (17%). |
| Locução | 9 | Sem URLs nem markdown; números por extenso. |
| Resumo escrito | 8 | Conclusão primeiro, 2 a 4 frases por item. |

Mudanças: a intercalação regional em `classificador.agrupar` passa a pôr o Brasil duas vezes por rodada
(`ORDEM_RODADA`); simulado nas edições de 21 a 28/12, o material enviado à IA sobe de 20–26% para 27–39% de Brasil.
Nature News (503 em todas as URLs desde 26/12) trocada pela Science News (AAAS).

A acompanhar: Brasil na edição de 29/12; itens fora do tema em Seguros vindos do Insurance Journal.
