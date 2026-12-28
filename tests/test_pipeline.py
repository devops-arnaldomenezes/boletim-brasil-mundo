from pathlib import Path

from boletim import classificador, coletor, publicador
from boletim.redator import Redator, _extrair_json, _normalizar
from boletim.util import carregar_yaml

FIX = Path(__file__).parent / "fixtures" / "noticias.json"


def test_classificacao_cobre_todas_as_secoes():
    cfg = carregar_yaml("config.yaml")
    grupos = classificador.agrupar(coletor.carregar(FIX), [s["id"] for s in cfg["secoes"]], 18)
    for s in ("destaques", "politica", "economia", "tecnologia", "ia", "saude", "cultura", "seguros", "clima", "checagem"):
        assert grupos[s], f"seção {s} vazia"


def test_seguro_adjetivo_nao_vai_para_seguros():
    n = coletor.Noticia(titulo="Governo promete ambiente seguro para investimento", resumo="", link="", fonte="X",
                        regiao="brasil", idioma="pt", tipo="imprensa", publicado="")
    assert "seguros" not in classificador.classificar(n).categorias
    n2 = coletor.Noticia(titulo="Seguradora e corretora de seguros fecham parceria", resumo="Apólice cobre sinistro",
                         link="", fonte="X", regiao="brasil", idioma="pt", tipo="imprensa", publicado="")
    assert classificador.classificar(n2).categorias[0] == "seguros"


def test_deduplicacao():
    ns = coletor.carregar(FIX)
    copia = coletor.Noticia(**{**ns[0].__dict__, "fonte": "Outra", "id": "x"})
    assert len(coletor.deduplicar(ns + [copia])) == len(ns)


def test_deduplicacao_da_mesma_fonte_nao_aumenta_relevancia():
    # 23/11/2026: 4 previsões do tempo do G1 (uma por cidade) somaram relevância e ocuparam a 1ª vaga Brasil em Política
    base = dict(resumo="", link="", regiao="brasil", idioma="pt", tipo="imprensa", publicado="")
    cidades = ["Brasília (DF)", "Porto Alegre (RS)", "Joinville (SC)"]
    ns = [coletor.Noticia(titulo=f"Previsão do tempo hoje para {c}: sol com algumas nuvens durante o dia",
                          fonte="G1", **base) for c in cidades]
    unicas = coletor.deduplicar(ns)
    assert len(unicas) == 1 and unicas[0].relevancia == 0
    outra = coletor.Noticia(titulo=ns[0].titulo, fonte="Folha", **base)
    assert coletor.deduplicar([ns[0], outra])[0].relevancia == 1


def test_extrair_json_tolera_texto_extra():
    assert _extrair_json('Aqui está:\n{"itens": [], "roteiro": "ok"}\nFim')["roteiro"] == "ok"


def test_normalizar_tolera_campos_ausentes_da_ia():
    c = _normalizar({"itens": [{"titulo": "Só título"}, {"texto": "Só texto"}, {}, "lixo"], "roteiro": " ok "})
    assert [i["titulo"] for i in c["itens"]] == ["Só título", "Só texto"]
    assert all(set(i) >= {"titulo", "texto", "regiao", "fontes", "links"} for i in c["itens"])
    assert c["roteiro"] == "ok"
    assert _normalizar({"itens": None})["roteiro"] == ""


def test_modo_extrativo_e_markdown(monkeypatch):
    for k in ("ANTHROPIC_API_KEY", "GITHUB_TOKEN", "GEMINI_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    cfg = carregar_yaml("config.yaml")
    grupos = classificador.agrupar(coletor.carregar(FIX), [s["id"] for s in cfg["secoes"]], 18)
    segs = Redator(cfg).escrever("terça-feira, 3 de novembro de 2026", grupos)
    assert segs[0]["id"] == "destaques" and segs[-1]["id"] == "encerramento"
    md = publicador.markdown(cfg, "terça-feira", "2026-11-03", segs, 38)
    assert "## Política" in md and "releases/download/edicao-2026-11-03" in md


def test_estado_pausa_e_calibra():
    from datetime import date

    from boletim import estado as m
    est = {"fontes": {}, "ppm_medido": None}
    for _ in range(7):
        m.registrar_fonte(est, "X", False, 0, date(2026, 11, 3))
    assert m.pausadas(est) == ["X"]
    m.registrar_fonte(est, "X", True, 5, date(2026, 11, 4))
    assert not m.pausadas(est)
    assert m.registrar_ritmo(est, 1500, 600) == 150


def test_vinheta_manim_renderiza(tmp_path):
    import pytest

    from boletim import vinhetas
    if not vinhetas.disponivel():
        pytest.skip("manim não instalado")
    p = vinhetas.render("Transicao", {"duracao": 1, "cor": "#0B3D91", "cor2": "#1E88E5", "titulo": "Saúde"},
                        tmp_path / "v.mp4", "640x360")
    assert p and p.stat().st_size > 1000


def test_extrativo_usa_orcamento_de_palavras():
    cfg = carregar_yaml("config.yaml")
    itens = [n for n in coletor.carregar(FIX)] * 5  # repete a fixture para simular uma seção cheia
    r = Redator.__new__(Redator)
    r.cfg = cfg
    secao = {"id": "politica", "titulo": "Política"}
    curto = r._extrativo(secao, itens, "hoje", 0)
    longo = r._extrativo(secao, itens, "hoje", 700)
    assert len(curto["itens"]) == min(8, len(itens))
    assert len(longo["itens"]) > len(curto["itens"]) and len(longo["roteiro"].split()) >= 700


def test_fator_extensao_aprende():
    from boletim import estado as m
    est = {"fontes": {}}
    f = m.registrar_extensao(est, 2500, 5000)  # IA escreveu metade do pedido
    assert 1.3 < f <= 2.5


def test_completa_secao_curta(monkeypatch):
    for k in ("ANTHROPIC_API_KEY", "GITHUB_TOKEN", "GEMINI_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    cfg = carregar_yaml("config.yaml")
    itens = coletor.carregar(FIX)
    r = Redator(cfg)
    curto = {"itens": [{"titulo": itens[0].titulo, "texto": "x", "links": [itens[0].link]}], "roteiro": "Curto."}
    out = r._completar({"id": "politica", "titulo": "Política"}, curto, itens, 400)
    assert len(out["roteiro"].split()) > 100 and len(out["itens"]) > 1


def test_blocos_respeitam_paragrafos_e_limite():
    from boletim.audio import blocos
    assert blocos("Primeira notícia. Detalhe.\n\nSegunda notícia.") == ["Primeira notícia. Detalhe.", "Segunda notícia."]
    longo = " ".join(f"Frase número {i} com algumas palavras a mais." for i in range(40))
    partes = blocos(longo, max_palavras=90)
    assert len(partes) > 1 and all(len(p.split()) <= 100 for p in partes)
    assert " ".join(partes) == longo


def test_sintetizar_com_pausas_e_tratamento(tmp_path, monkeypatch):
    import shutil

    import pytest

    from boletim import audio
    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg ausente")
    usadas = []

    async def falso_edge(texto, voz, mp3, rate):
        usadas.append(voz)
        if voz == "voz-quebrada":
            raise RuntimeError("voz inexistente")
        audio._ff("-f", "lavfi", "-i", "sine=f=440:d=1", "-ar", "24000", "-ac", "1", "-b:a", "48k", str(mp3))
        return [(0.0, 1.0, texto)]

    monkeypatch.setattr(audio, "_edge", falso_edge)
    monkeypatch.setattr(audio.time, "sleep", lambda s: None)
    mp3 = tmp_path / "fala.mp3"
    cues = audio.sintetizar("Um.\n\nDois.\n\nTrês.", "voz-quebrada", mp3, pausa=0.5, voz_reserva="reserva")
    assert usadas.count("voz-quebrada") == 3 and usadas.count("reserva") == 3
    assert 3.6 < audio.duracao(mp3) < 4.6          # 3 blocos de 1 s + 2 pausas de 0,5 s
    assert cues[1][0] == pytest.approx(1.5, abs=0.15)   # 2º bloco começa depois da pausa
    assert [p.name for p in tmp_path.iterdir()] == ["fala.mp3"]   # temporários removidos
    vin = tmp_path / "vin.mp3"
    audio.vinheta(vin)
    assert 2.8 < audio.duracao(vin) < 3.3


def test_vozes_configuradas_existem():
    """No GitHub Actions (com internet) confere se as vozes do config.yaml existem no edge-tts."""
    import asyncio

    import pytest
    try:
        import edge_tts
        vozes = {v["ShortName"] for v in asyncio.run(asyncio.wait_for(edge_tts.list_voices(), 20))}
    except Exception as e:  # noqa: BLE001  (sem rede no ambiente local)
        pytest.skip(f"edge-tts inacessível: {e}")
    cfg = carregar_yaml("config.yaml")
    for chave in ("voz_tts", "voz_tts_secundaria", "voz_tts_reserva"):
        assert cfg[chave] in vozes, f"{chave}={cfg[chave]} não existe no edge-tts"


def test_marca_svg_valido_e_site_com_capa(tmp_path, monkeypatch):
    import xml.dom.minidom

    from boletim import marca, site
    for svg in (marca.simbolo_svg(), marca.logo_svg(), marca.logo_svg(claro=True)):
        xml.dom.minidom.parseString(svg)
    assert marca.fonte("ExtraBold").endswith((".otf", ".ttf"))
    monkeypatch.setenv("GITHUB_REPOSITORY", "dono/boletim-brasil-mundo")
    site.main(str(tmp_path / "_site"))
    feed = (tmp_path / "_site" / "feed.xml").read_text(encoding="utf-8")
    xml.dom.minidom.parseString(feed)
    assert "marca/capa-podcast.png" in feed
    assert (tmp_path / "_site" / "marca" / "capa-podcast.png").exists()
    assert marca.AMBAR in (tmp_path / "_site" / "index.html").read_text(encoding="utf-8")


def test_numeros_do_dia_sem_rede(tmp_path):
    from datetime import date

    from boletim import dados
    ind = {"dolar": [(date(2026, 10, d), 5.30 + d / 100) for d in range(1, 31)],
           "selic": [(date(2026, 9, 18), 15.0)], "ipca12": [(date(2026, 9, 1), 4.68)]}
    seg = dados.segmento({}, date(2026, 11, 6), tmp_path, ind, ["Senado: sessão deliberativa às 14h00"])
    assert seg["id"] == "numeros" and "5,60 reais" in seg["roteiro"] and "no Senado" in seg["roteiro"]
    assert "15,00 por cento" in seg["roteiro"] and "4,68 por cento" in seg["roteiro"]
    segs = dados.inserir([{"id": "destaques"}, {"id": "politica"}], seg)
    assert [s["id"] for s in segs] == ["destaques", "numeros", "politica"]
    assert dados.segmento({}, date(2026, 11, 6), tmp_path, {}, []) is None


def test_citacao_e_camada_de_ilustracoes(tmp_path):
    from boletim import ilustracoes
    ns = coletor.carregar(FIX)
    ns[0].resumo = "Primeira frase curta. Segunda frase também curta. " + "Terceira frase longa " * 20
    seg = {"id": "politica", "itens": [{"titulo": "x", "regiao": "brasil", "links": [ns[0].link]},
                                       {"titulo": "y", "regiao": "latam", "links": ["sem-correspondencia"]}]}
    ilustracoes.citacoes([seg], ns)
    cit = seg["itens"][0]["citacao"]
    assert cit["trecho"] == "Primeira frase curta. Segunda frase também curta." and cit["veiculo"] == ns[0].fonte
    assert "citacao" not in seg["itens"][1]
    lista = ilustracoes.camada(seg, [(3.0, 8.0), (8.0, 12.0)], 12.0, tmp_path)
    linhas = lista.read_text().splitlines()
    duracoes = [float(l.split()[1]) for l in linhas if l.startswith("duration")]
    assert abs(sum(duracoes) - 12.0) < 0.01 and len(duracoes) == 3


def test_classificador_novas_secoes():
    def cats(titulo):
        n = coletor.Noticia(titulo=titulo, resumo="", link="", fonte="X", regiao="brasil", idioma="pt",
                            tipo="imprensa", publicado="")
        return classificador.classificar(n).categorias
    assert "clima" in cats("Desmatamento na Amazônia cai e governo leva metas à COP31")
    assert "checagem" in cats("É falso que vacina altere o DNA, mostra checagem")
    assert "clima" not in cats("Google amplia demissões para investir em IA")
    assert "checagem" not in cats("Trump ataca a imprensa e fala em the fake news")
    # notícias sem palavra-chave caem em Política por padrão: esporte e tempo severo têm seção própria
    assert cats("Lucas Pinheiro Braathen é campeão no slalom gigante em Alta Badia") == ["cultura"]
    assert cats("Após estragos de sábado, Rio tem previsão de mais pancadas de chuvas") == ["clima"]


def test_janela_por_fonte_e_links_publicados(tmp_path, monkeypatch):
    """Checagem usa janela própria (72 h) e não repete links que já foram ao ar."""
    import json
    from datetime import date
    from boletim import coletor

    janelas = {}
    monkeypatch.setattr(coletor, "coletar_fonte",
                        lambda f, desde, limite: (janelas.__setitem__(f["nome"], desde) or ([], True)))
    coletor.coletar([{"nome": "a"}, {"nome": "b", "janela_horas": 72}], 26, 10)
    assert round((janelas["a"] - janelas["b"]).total_seconds() / 3600) == 46

    ontem = tmp_path / "2026/11/08"
    ontem.mkdir(parents=True)
    (ontem / "roteiro.json").write_text(json.dumps([{"itens": [{"links": ["https://x/1"]}]}, {"id": "fim"}]))
    assert coletor.links_publicados(tmp_path, date(2026, 11, 9)) == {"https://x/1"}


def test_citacao_corrige_link_digitado_errado_pela_ia():
    """16/11/2026: a IA trocou "theverge.com" por "verge.com" e encurtou URLs; o link e o QR code quebravam."""
    from boletim import ilustracoes
    ns = coletor.carregar(FIX)
    real = ns[0].link = "https://www.theverge.com/tech/1033355/apples-new-study-looks-to-improve-ai-health-tools"
    ns[1].link = "https://www.theverge.com/tech/1033356/outra-materia-sobre-outro-assunto-qualquer"
    errado = real.replace("theverge", "verge")
    curto = real.rsplit("-", 2)[0]
    seg = {"id": "ia", "itens": [{"titulo": "a", "regiao": "eua", "links": [errado]},
                                 {"titulo": "b", "regiao": "eua", "links": [curto]},
                                 {"titulo": "c", "regiao": "brasil", "links": ["https://www.camara.leg.br/agenda"]}]}
    ilustracoes.citacoes([seg], ns)
    assert seg["itens"][0]["links"] == [real] and seg["itens"][0]["citacao"]["link"] == real
    assert seg["itens"][1]["links"] == [real]
    assert seg["itens"][2]["links"] == ["https://www.camara.leg.br/agenda"] and "citacao" not in seg["itens"][2]


def test_normalizar_remove_caracteres_chineses_da_ia():
    c = _normalizar({"itens": [{"titulo": "Nvidia", "texto": "possíveis acessos de芯片 da China."}],
                     "roteiro": "Huang fala de 芯片 hoje."})
    assert c["itens"][0]["texto"] == "possíveis acessos de da China."
    assert c["roteiro"] == "Huang fala de hoje."


def test_intercalacao_da_peso_dobrado_ao_brasil():
    # 28/12/2026: com pouco noticiário brasileiro no feriado, a rodada simples deixava o Brasil em 23% (meta 30%).
    ns = [coletor.Noticia(titulo=f"Inflação e juros {r} {i}", resumo="economia", link=f"{r}{i}", fonte=r, regiao=r,
                          idioma="pt", tipo="imprensa", publicado="", id=f"{r}{i}")
          for r in ("brasil", "europa", "eua", "asia", "latam", "global") for i in range(10)]
    grupos = classificador.agrupar(ns, ["economia"], 14)
    assert sum(n.regiao == "brasil" for n in grupos["economia"]) == 4
