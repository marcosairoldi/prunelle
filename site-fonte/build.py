import json, os, sys, shutil
from html import escape as e
from urllib.parse import quote
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados import *
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")

def brl(v): return f"R$ {v:,.2f}".replace(",", "§").replace(".", ",").replace("§", ".")
def zap(msg): return f"https://wa.me/{WHATS}?text={quote(msg)}"
def preco(p): return brl(p[2]) if p[2] else "Preço pelo WhatsApp"
def parc(p): return f"até {p[3]}x de {brl(p[2]/p[3])} sem juros" if p[2] and p[3] else ""
def ic(n):
    d = {"menu":'<path d="M3 8h18M3 16h18"/>',"sacola":'<path d="M5 8h14l1 12.5H4L5 8Z"/><path d="M8.5 10V7a3.5 3.5 0 0 1 7 0v3"/>',"x":'<path d="m5 5 14 14M19 5 5 19"/>',"seta":'<path d="M4 12h16m-6-6 6 6-6 6"/>'}[n]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
def selo(t): return f'<p class="selo">{t}</p>'
def link(h, t): return f'<a class="link" href="{h}">{t}{ic("seta")}</a>'
TEMA = '<div class="tema" role="group" aria-label="Tema">' + "".join(f'<button type="button" data-set-theme="{k}">{v}</button>' for k, v in (("system","Sistema"),("light","Claro"),("dark","Escuro"))) + "</div>"

def card(s, r, h="h3", eager=False):
    p = P[s]; l = "" if eager else ' loading="lazy"'
    dois = f'<img class="b" src="{r}img/{s}-2.webp" alt="" width="900" height="1125" loading="lazy">' if p[6] > 1 else ""
    faixa = "v" if not p[2] else "1" if p[2] < 130 else "2" if p[2] < 200 else "3"
    return f'''<li class="card" data-cat="{p[1]}" data-faixa="{faixa}" data-acab="{p[4]}" data-linha="{'noble' if p[7] else 'fem'}" data-preco="{p[2] or 99999}">
<a href="{r}produto/{s}.html"><span class="foto"><img src="{r}img/{s}-1.webp" alt="{e(p[0])}" width="900" height="1125"{l}>{dois}</span>
<{h}>{e(p[0])}</{h}><span class="preco{'' if p[2] else ' semp'}">{preco(p)}</span></a></li>'''

def page(path, title, desc, body, cls="", hero=False):
    r = "../" * path.count("/")
    nav = [("colecao.html","Coleção"),("sobre.html","Sobre"),("journal/index.html","Journal"),("contato.html","Contato")]
    cur = lambda h: ' aria-current="page"' if h == path else ""
    feat = "".join(f'<li><a href="{r}produto/{s}.html"><img src="{r}img/{s}-1.webp" alt="" width="900" height="1125" loading="lazy"><span>{e(P[s][0])}</span></a></li>' for s in MENU)
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f4f1ed">
<script>document.documentElement.classList.add("js");try{{const t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}}catch{{}}</script>
<link rel="icon" href="{r}img/icone.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@300;400&family=DM+Sans:wght@300..600&family=Instrument+Serif:ital@0;1&display=swap">
<link rel="stylesheet" href="{r}estilo.css">
</head>
<body class="{cls}" data-raiz="{r}">
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo{' sobre-foto' if hero else ''}">
<button class="ico" type="button" data-abre="menu" aria-haspopup="dialog" aria-label="Abrir menu">{ic("menu")}</button>
<a class="logo" href="{r}index.html" aria-label="Prunelle, página inicial"></a>
<button class="ico" type="button" data-abre="sacola" aria-haspopup="dialog" aria-label="Abrir sacola">{ic("sacola")}<span class="conta" hidden></span></button>
</header>
<main id="conteudo">
{body.replace("{r}", r)}
</main>
<footer class="rodape">
<div class="rod-marca"><span class="logo" role="img" aria-label="Prunelle"></span><p>Refletindo beleza, iluminando olhares.</p></div>
<nav aria-label="Rodapé"><div><h2>Coleção</h2><ul>{"".join(f'<li><a href="{r}{k}.html">{v}</a></li>' for k,v in CATS.items())}<li><a href="{r}colecao.html">Ver tudo</a></li></ul></div>
<div><h2>Prunelle</h2><ul><li><a href="{r}sobre.html">Sobre</a></li><li><a href="{r}journal/index.html">Journal</a></li><li><a href="{r}contato.html">Contato</a></li><li><a href="{INSTA}">Instagram</a></li></ul></div>
<div><h2>Ajuda</h2><ul><li><a href="{r}ajuda/entrega-e-pagamento.html">Entrega e pagamento</a></li><li><a href="{r}ajuda/garantia.html">Garantia</a></li><li><a href="{r}journal/como-cuidar-das-suas-semijoias.html">Cuidados</a></li><li><a href="{r}ajuda/privacidade.html">Privacidade</a></li></ul></div></nav>
<div class="rod-fim"><p>© Prunelle Semijoias</p>{TEMA}</div>
</footer>
<dialog id="menu" class="gaveta esq" aria-label="Menu"><div class="gav-in">
<button class="ico fecha" type="button" data-fecha aria-label="Fechar menu">{ic("x")}</button>
<nav aria-label="Principal"><ul class="nav-g">{"".join(f'<li><a href="{r}{h}"{cur(h)}>{t}</a></li>' for h,t in nav)}</ul>
<ul class="nav-p">{"".join(f'<li><a href="{r}{k}.html"{cur(k+".html")}>{v}</a></li>' for k,v in CATS.items())}</ul></nav>
<div class="feat"><h2>Em destaque</h2><ul>{feat}</ul></div></div></dialog>
<dialog id="sacola" class="gaveta dir" aria-label="Sacola"><div class="gav-in">
<div class="sac-topo"><h2>Sua sacola</h2><button class="ico" type="button" data-fecha aria-label="Fechar sacola">{ic("x")}</button></div>
<div id="sac-corpo"></div></div></dialog>
<script src="{r}produtos.js"></script><script src="{r}site.js"></script>
</body></html>'''
    f = os.path.join(OUT, path); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8", newline="\n").write(html)

NEWS = '''<section class="news faixa"><div><h2>Fique por perto</h2><p>Receba lançamentos e condições da semana direto no seu WhatsApp.</p></div>
<form data-zap="Oi, Prunelle! Quero receber as novidades. Meu nome é {nome}."><label>Seu nome<input name="nome" autocomplete="given-name" required maxlength="60"></label><button class="btn" type="submit">Quero receber</button></form></section>'''
def artcard(k, h="h3"):
    a = ARTIGOS[k]; return f'<li class="art"><a href="{{r}}journal/{k}.html"><img src="{{r}}img/{a["img"]}.webp" alt="{e(a["alt"])}" loading="lazy"><{h}>{e(a["t"])}</{h}><p>{e(a["r"])}</p></a></li>'

# ---------- Home
dest = "".join(f'''<li class="peca"><img src="img/{s}-1.webp" alt="{e(P[s][0])}" width="900" height="1125"><div><h3>{e(P[s][0])}</h3><p>{e(P[s][5])}</p><p class="preco">{preco(P[s])}</p><p class="parc">{parc(P[s])}</p><a class="btn" href="produto/{s}.html">Ver a peça</a></div></li>''' for s in DESTAQUES)
home = f'''<section class="hero"><img src="img/ed-hero.webp" alt="Dois braceletes dourados atravessados por um feixe de luz" fetchpriority="high">
<div class="hero-t"><h1>Refletindo beleza, iluminando olhares.</h1></div>
<div class="hero-b"><p>Semijoias elegantes e atemporais, banhadas a ouro 18K e hipoalergênicas.</p>{link("colecao.html","Conhecer a coleção")}</div></section>
<section class="trilho" aria-labelledby="t-dest"><div class="trilho-fixo"><div class="cab"><h2 id="t-dest">Peças que protagonizam</h2><div class="barra" aria-hidden="true"><i></i></div></div><ul class="pista" tabindex="0" aria-label="Peças em destaque">{dest}</ul></div></section>
<section class="filo faixa-alt"><p class="revela">Prunelle é, em francês, a pupila dos olhos: o ponto de conexão entre o que se vê e o que se sente. O detalhe que transforma um acessório em algo especial.</p>
<ul class="pilares"><li><h3>Francesa no nome e no olhar</h3><p>Um estilo leve, elegante e cheio de significado.</p></li><li><h3>Atemporal</h3><p>Do look clean ao urbano, do trabalho ao evento favorito.</p></li><li><h3>Feita com calma</h3><p>Cada pedido é preparado com atenção e muito carinho.</p></li></ul>{link("sobre.html","A história do nome")}</section>
<section class="oficio"><div class="fixo"><h2>O que faz uma semijoia ser semijoia</h2><p>Bijuteria não leva banho de metal nobre. Folheado leva uma camada muito fina. Semijoia é outra conversa.</p>{link("journal/bijuteria-folheado-semijoia-ou-joia.html","Entenda a diferença")}</div>
<ul><li><img src="img/ed-pulseiras.webp" alt="Pulseiras douradas lado a lado em expositor" loading="lazy"><h3>Banho espesso de ouro 18K</h3><p>É o banho que dá cor, brilho e durabilidade à peça.</p></li>
<li><img src="img/ed-esferas.webp" alt="Anel dourado com duas esferas, uma lisa e uma cravejada" loading="lazy"><h3>Acabamento refinado</h3><p>Superfícies polidas, cravação delicada e formas esculturais.</p></li>
<li><img src="img/ed-retrato.webp" alt="Mulher de camisa branca com brinco, choker, anéis e pulseira dourados" loading="lazy"><h3>Proteção antialérgica</h3><p>Peças hipoalergênicas, para acompanhar a sua rotina com conforto.</p></li></ul></section>
<section class="grade-s"><div class="cab"><h2>A coleção</h2>{link("colecao.html",f"Ver as {len(P)} peças")}</div><ul class="grade">{"".join(card(s,"") for s in HOME)}</ul></section>
<section class="frase"><img src="img/ed-girassol.webp" alt="Brincos e colar em forma de girassol, com pedras" loading="lazy"><p>Nosso compromisso é oferecer semijoias que <em>realmente</em> brilhem os olhos.</p></section>
<section class="motivos"><h2>Por que escolher a Prunelle</h2><ul>
<li><b>10%</b><h3>na primeira compra</h3><p>Com o cupom PRIMEIRACOMPRA. Pelo WhatsApp, o desconto já entra no pedido.</p></li>
<li><b>R$ 199</b><h3>e o frete é grátis</h3><p>Acima desse valor, a entrega é por nossa conta.</p></li>
<li><b>1 ano</b><h3>de garantia</h3><p>Contra defeitos de fabricação, com reparo ou substituição.</p></li>
<li><b>5%</b><h3>de desconto no Pix</h3><p>Simples, rápido e automático.</p></li>
<li><b>Bianca</b><h3>atende você</h3><p>Ajuda a escolher e tira dúvidas pelo WhatsApp. Aqui, você não fala com robô.</p></li>
<li class="fala"><blockquote>“que lindo tudo que vem na sacolinha, muito caprichado”</blockquote><p>Mensagem de cliente, publicada no Instagram da Prunelle</p></li></ul></section>
<section class="grade-s"><div class="cab"><h2>Journal</h2>{link("journal/index.html","Ler tudo")}</div><ul class="arts dois">{"".join(artcard(k) for k in list(ARTIGOS)[:2])}</ul></section>{NEWS}'''
page("index.html","Prunelle Semijoias | Banhadas a ouro 18K","Semijoias elegantes e atemporais, banhadas a ouro 18K, hipoalergênicas e com 1 ano de garantia.",home,"home",True)

# ---------- Coleção e categorias
def grupo(n, t, ops): return f'<fieldset><legend>{t}</legend>' + "".join(f'<label><input type="checkbox" name="{n}" value="{v}"{" checked" if c else ""}>{l}</label>' for v,l,c in ops) + "</fieldset>"
def listagem(path, cat, title, sub):
    fs = grupo("cat","Tipo",[(k,v,k==cat) for k,v in CATS.items()]) + grupo("faixa","Preço",[("1","Até R$ 129",0),("2","De R$ 130 a R$ 199",0),("3","Acima de R$ 200",0),("v","Pelo WhatsApp",0)]) + grupo("acab","Acabamento",[("liso","Liso",0),("pedras","Com pedras",0)]) + grupo("linha","Linha",[("noble","Noble, masculina",0)])
    page(path, f"{title} | Prunelle Semijoias", sub, f'''<div class="pg-topo"><h1>{title}</h1><p>{sub}</p></div>
<div class="loja"><form class="filtros" aria-label="Filtros"><details open><summary>Filtrar</summary>{fs}</details></form>
<div><div class="loja-b"><p id="qtd" role="status"></p><button type="button" class="limpa" hidden>Limpar filtros</button><label class="ord">Ordenar<select id="ordem"><option value="">Destaques</option><option value="c">Menor preço</option><option value="d">Maior preço</option></select></label></div>
<ul class="grade" id="lista">{"".join(card(s,"","h2",i<3) for i,s in enumerate(P))}</ul>
<div class="vazio" hidden><p>Nenhuma peça com essa combinação.</p><button type="button" class="btn vaz limpa2">Limpar filtros</button></div></div></div>{NEWS}''')
listagem("colecao.html","","A coleção","Todas as peças são banhadas a ouro 18K, hipoalergênicas e têm 1 ano de garantia.")
for k, s in (("aneis","Dos aros finos para compor aos que seguram o look sozinhos."),("brincos","Argolas, gotas e flores para todos os momentos do dia."),("colares","Correntes e chokers, do delicado ao marcante."),("pulseiras","Para usar uma só ou misturar. Inclui a linha masculina Noble.")): listagem(f"{k}.html",k,CATS[k],s)

# ---------- Produto
nc = ", ".join(NAO_COBRE[:-1]) + " e " + NAO_COBRE[-1]
cuid = "<ul class='cuid'>" + "".join(f"<li><b>{a}.</b> {b}</li>" for a,b in CUIDADOS) + "</ul>"
for s, p in P.items():
    fotos = "".join(f'<li><img src="../img/{s}-{i}.webp" alt="{e(p[0])}, foto {i} de {p[6]}" width="900" height="1125"{"" if i==1 else " loading=lazy"}></li>' for i in range(1,p[6]+1))
    aro = '<label class="aro">Tamanho do aro <span>(opcional)</span><input name="aro" inputmode="numeric" maxlength="3" placeholder="Ex.: 16"></label>' if p[1]=="aneis" else ""
    rel = [x for x in P if P[x][1]==p[1] and x!=s and P[x][7]==p[7]][:4]
    if len(rel) < 4: rel += [x for x in P if P[x][1]==p[1] and x!=s and x not in rel][:4-len(rel)]
    frete = "Esta peça já garante frete grátis." if p[2] and p[2] > FRETE_GRATIS else "Frete grátis nas compras acima de R$ 199."
    page(f"produto/{s}.html", f"{p[0]} | Prunelle Semijoias", p[5], f'''<nav class="migalha" aria-label="Caminho"><a href="../colecao.html">Coleção</a> / <a href="../{p[1]}.html">{CATS[p[1]]}</a></nav>
<div class="prod"><ul class="gal n{p[6]}">{fotos}</ul><div class="ficha"><div class="ficha-f">
{selo("Linha Noble, masculina") if p[7] else ""}<h1>{e(p[0])}</h1><p class="desc">{e(p[5])}</p>
<p class="preco{'' if p[2] else ' semp'}">{preco(p)}</p><p class="parc">{parc(p)}{"<br>" if parc(p) else ""}{f"{brl(p[2]*.95)} no Pix, com 5% de desconto" if p[2] else "Consulte valor e disponibilidade com a Bianca."}</p>
<form class="compra" data-slug="{s}">{aro}<div class="qtd"><button type="button" data-q="-1" aria-label="Diminuir quantidade">−</button><input name="q" value="1" inputmode="numeric" aria-label="Quantidade" maxlength="2"><button type="button" data-q="1" aria-label="Aumentar quantidade">+</button></div>
<button class="btn" type="submit">Adicionar à sacola</button><button class="btn vaz" type="button" data-agora>Comprar pelo WhatsApp</button></form><p class="nota">{frete}</p>
<details open><summary>Material</summary><p>Semijoia com banho de ouro 18K, hipoalergênica.{" Com pedras." if p[4]=="pedras" else ""}</p></details>
<details><summary>Medidas</summary><p>Para saber as medidas desta peça, <a href="{zap(f'Oi, Bianca! Quais são as medidas da peça {p[0]}?')}">pergunte à Bianca no WhatsApp</a>.</p></details>
<details><summary>Cuidados</summary>{cuid}</details>
<details><summary>Entrega e garantia</summary><p>Peças a pronta entrega. Garantia de 1 ano contra defeitos de fabricação. <a href="../ajuda/garantia.html">O que a garantia cobre</a>.</p></details>
</div></div></div>
<section class="grade-s"><div class="cab"><h2>Combina com</h2></div><ul class="grade quatro">{"".join(card(x,"../") for x in rel)}</ul></section>''',"p-prod")

# ---------- Sobre
page("sobre.html","Sobre | Prunelle Semijoias","Por que Prunelle: a história de um nome francês.",f'''<div class="sobre-t"><div><h1>A pupila dos olhos, em ouro.</h1><p>Semijoias com nome francês, feitas para despertar encanto e iluminar o olhar.</p></div>
<img src="img/ed-retrato-2.webp" alt="Mulher com brinco Gala, colares e anéis dourados"></div>
<section class="texto"><h2>Afinal, por que Prunelle?</h2><div><p>Na hora de criar a marca, sabíamos o que queríamos transmitir: sofisticação, elegância e um brilho que se revela no olhar de quem escolhe nossas semijoias.</p><p><em>Prunelle</em> significa pupila dos olhos em francês. Escolhemos a palavra porque queríamos um nome forte, atemporal e com significado, que carregasse a essência do que buscamos: peças que despertam encanto, valorizam a beleza e iluminam o olhar.</p><p>A loja abriu em 26 de junho de 2025, com pedidos pelo WhatsApp. Em agosto do mesmo ano, o catálogo ganhou o próprio site.</p></div></section>
<section class="tres"><figure><img src="img/ed-sacola.webp" alt="Sacola branca Prunelle ao lado de caixa com laço dourado" loading="lazy"></figure><div><h2>Você recebe uma experiência</h2><p>Cada pedido é preparado com calma, atenção e muito carinho. A peça chega na sacolinha da Prunelle, com o certificado de garantia.</p><h2>Você fala com gente</h2><p>O atendimento é feito pela Bianca, que ajuda a escolher as peças que mais combinam com você.</p>{link(zap("Oi, Bianca! Vim pelo site e queria uma ajuda para escolher."),"Falar com a Bianca")}</div></section>
<section class="texto faixa-alt"><h2>Noble, a linha masculina</h2><div><p>Palavra francesa para o que é digno, forte e refinado. Detalhes que carregam presença sem precisar chamar atenção.</p>{link("produto/pulseira-masculina-elo-longo.html","Ver a linha Noble")}</div></section>{NEWS}''')

# ---------- Journal
page("journal/index.html","Journal | Prunelle Semijoias","Guias e histórias da Prunelle.",f'''<div class="pg-topo"><h1>Journal</h1><p>Guias e histórias para usar, escolher e cuidar.</p></div><section class="grade-s"><ul class="arts">{"".join(artcard(k,"h2") for k in ARTIGOS)}</ul></section>{NEWS}''')
for k, a in ARTIGOS.items():
    corpo = a["corpo"] or '<p class="lead">Cuidar bem das suas peças é parte do charme. São detalhes que fazem a diferença.</p><dl class="graus">' + "".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x,y in CUIDADOS) + "</dl>"
    outros = [x for x in ARTIGOS if x != k]
    page(f"journal/{k}.html", f'{a["t"]} | Prunelle Semijoias', a["r"], f'''<article class="artigo"><header>{f'<p class="data">{a["d"]}</p>' if a["d"] else ""}<h1>{e(a["t"])}</h1></header><img src="../img/{a["img"]}.webp" alt="{e(a["alt"])}"><div class="corpo">{corpo}</div></article>
<section class="grade-s"><div class="cab"><h2>Leia também</h2></div><ul class="arts dois">{"".join(artcard(x) for x in outros)}</ul></section>''')

# ---------- Contato
page("contato.html","Contato | Prunelle Semijoias","Fale com a Prunelle pelo WhatsApp ou Instagram.",f'''<div class="contato"><div><h1>Fale com a gente</h1><p>Dúvida sobre uma peça, ajuda para presentear ou o seu pedido. Quem responde é a Bianca.</p><dl><div><dt>WhatsApp</dt><dd><a href="https://wa.me/{WHATS}">{WHATS_TXT}</a></dd></div><div><dt>Instagram</dt><dd><a href="{INSTA}">@prunellesemijoias</a></dd></div></dl></div>
<form data-zap="Oi, Prunelle! Sou {{nome}}. Assunto: {{assunto}}. {{mensagem}}"><label>Nome<input name="nome" autocomplete="name" required maxlength="80"></label><label>Assunto<select name="assunto"><option>Dúvida sobre uma peça</option><option>Ajuda para presentear</option><option>Meu pedido</option><option>Garantia</option></select></label><label>Mensagem<textarea name="mensagem" rows="5" required maxlength="900"></textarea></label><button class="btn" type="submit">Continuar no WhatsApp</button><p class="nota">A mensagem abre pronta no WhatsApp. Você revisa antes de enviar.</p></form></div>''')

# ---------- Ajuda
def ajuda(k, t, c): page(f"ajuda/{k}.html", f"{t} | Prunelle Semijoias", t, f'<article class="artigo doc"><header><h1>{t}</h1></header><div class="corpo">{c}</div></article>')
ajuda("entrega-e-pagamento","Entrega e pagamento",f'''<h2>Como comprar</h2><p>Monte a sua sacola aqui no site e finalize pelo WhatsApp. A Bianca confirma disponibilidade, valor, frete e prazo antes do pagamento.</p><h2>Entrega</h2><p>As peças são a pronta entrega. Nas compras acima de R$ 199, o frete é grátis.</p><h2>Pagamento</h2><p>No Pix, 5% de desconto automático. No parcelamento, as condições sem juros aparecem na página de cada peça.</p><h2>Primeira compra</h2><p>O cupom PRIMEIRACOMPRA dá 10% de desconto. Em pedidos pelo WhatsApp, ele é aplicado automaticamente.</p>''')
ajuda("garantia","Garantia",f'''<p class="lead">Toda peça tem 1 ano de garantia contra defeitos de fabricação, com reparo ou substituição gratuitos, desde que o defeito seja comprovado.</p><h2>O que ela não cobre</h2><ul>{"".join(f"<li>{x[0].upper()+x[1:]}</li>" for x in NAO_COBRE)}</ul><h2>Como acionar</h2><p>Guarde o certificado que acompanha a peça e <a href="{zap("Oi, Bianca! Preciso acionar a garantia de uma peça.")}">chame a Bianca no WhatsApp</a>.</p>''')
ajuda("privacidade","Privacidade",'''<p class="lead">Este site não tem cadastro e não guarda os seus dados em servidor próprio.</p><h2>No seu navegador</h2><p>A sacola e a preferência de tema ficam salvas apenas neste aparelho. Limpar os dados do navegador apaga as duas.</p><h2>No WhatsApp</h2><p>Os formulários e a sacola montam uma mensagem e abrem o WhatsApp. Nada é enviado antes de você confirmar por lá. A partir daí, vale a política do próprio WhatsApp.</p><h2>Hospedagem e fontes</h2><p>O site fica no GitHub Pages e as letras vêm do Google Fonts. Os dois serviços recebem o endereço IP da sua conexão.</p>''')

js = {s: dict(n=p[0], p=p[2], x=p[3]) for s, p in P.items()}
open(os.path.join(OUT,"produtos.js"),"w",encoding="utf-8").write("window.LOJA="+json.dumps(dict(whats=WHATS,frete=FRETE_GRATIS,p=js),ensure_ascii=False,separators=(",",":"))+";")
here = os.path.dirname(os.path.abspath(__file__))
for f in ("estilo.css","site.js"): shutil.copy(os.path.join(here,f), OUT)
print("ok:", sum(len([x for x in fs if x.endswith(".html")]) for _,_,fs in os.walk(OUT)), "páginas")
