"""Dados da loja. Edite aqui e rode: python site-fonte/build.py"""
WHATS = "5551985557174"
WHATS_TXT = "+55 (51) 98555-7174"
INSTA = "https://www.instagram.com/prunellesemijoias/"
FRETE_GRATIS = 199

CATS = {"aneis": "Anéis", "brincos": "Brincos", "colares": "Colares", "pulseiras": "Pulseiras"}

# slug: (nome, categoria, preço ou None, parcelas sem juros ou None, acabamento, frase, nº de fotos, linha)
P = {
 "anel-duas-gotas": ("Anel Duas Gotas","aneis",259,8,"liso","Feito para quem gosta de protagonizar o look. Um design imponente que transmite confiança, poder e sofisticação.",2,""),
 "brinco-goutte": ("Brinco Goutte","brincos",189,6,"liso","Um detalhe escultural para quem ama presença.",2,""),
 "choker-laminada": ("Choker Laminada","colares",298,None,"liso","Textura sofisticada e brilho espelhado: a peça que transforma o look com um único detalhe.",3,""),
 "pulseira-luxo": ("Pulseira Luxo","pulseiras",219,7,"liso","Clássica e imponente, em qualquer ocasião.",2,""),
 "brinco-soleil": ("Brinco Soleil","brincos",129,4,"pedras","Elegância que ilumina.",2,""),
 "anel-celeste": ("Anel Celeste","aneis",198,6,"pedras","Brilho que impõe presença.",2,""),
 "corrente-coracao-liso": ("Corrente Coração Liso","colares",139,4,"liso","Para carregar amor em cada look.",1,""),
 "bracelete-harmonie": ("Bracelete Harmonie","pulseiras",179,5,"liso","Design ousado, atitude refinada.",1,""),
 "anel-lien": ("Anel Lien","aneis",179,5,"liso","Conexão e elegância em um só design.",1,""),
 "argola-tubo": ("Argola Tubo","brincos",159,5,"liso","A argola clássica em volume cheio e superfície polida.",1,""),
 "choker-elo-torcido": ("Choker de Elo Torcido","colares",389,10,"liso","Marcante, versátil e com um toque de ousadia.",2,""),
 "pulseira-coracao-esticadinho": ("Pulseira Coração Esticadinho Cravejado","pulseiras",139,4,"pedras","Delicada e cheia de brilho. Aquele detalhe sutil que ilumina o pulso.",3,""),
 "brinco-maille": ("Brinco Maille","brincos",98,3,"liso","O dourado se entrelaça em formas que nunca saem de moda.",1,""),
 "anel-oval": ("Anel Oval","aneis",129,2,"liso","Une delicadeza e sofisticação em um clássico atemporal.",2,""),
 "corrente-elo-trabalhado": ("Corrente Elo Trabalhado 3x1","colares",298,9,"liso","Clássico com presença.",2,""),
 "anel-flor": ("Anel Flor","aneis",198,None,"liso","Pétalas em volume, para ser o ponto de luz da mão.",1,""),
 "brinco-flor": ("Brinco Flor","brincos",169,None,"liso","Pétalas esculpidas que acompanham o contorno da orelha.",1,""),
 "argola-grume-cravejada": ("Argola Grume Cravejada","brincos",109,2,"pedras","Imponente, elegante e cheia de personalidade.",2,""),
 "argola-cravejada-grande": ("Argola Cravejada Grande","brincos",79,2,"pedras","Um clássico repaginado em luz.",2,""),
 "pulseira-laminada-diamantada": ("Pulseira Laminada Diamantada","pulseiras",189,6,"liso","Trama plana e diamantada, que reflete a cada movimento.",2,""),
 "pulseira-torcida-diamantada": ("Pulseira Torcida Diamantada","pulseiras",159,None,"liso","Elos torcidos que combinam sozinhos ou em composição.",1,""),
 "anel-mini-coracoes": ("Anel Mini Corações","aneis",89,None,"liso","Uma sequência de corações vazados em volta do dedo.",1,""),
 "anel-lumiere": ("Anel Lumière","aneis",79,None,"pedras","O brilho sutil que valoriza cada gesto.",2,""),
 "anel-torcido": ("Anel Torcido","aneis",69,None,"liso","Fino e trançado, feito para usar em composição.",1,""),
 "anel-aurora": ("Anel Aurora","aneis",None,None,"pedras","Expressão de delicadeza e sofisticação.",2,""),
 "anel-duo": ("Anel Duo","aneis",None,None,"liso","Dois aros em uma só peça. Combina com o Anel Croissant.",1,""),
 "anel-croissant": ("Anel Croissant","aneis",None,None,"liso","Gomos em volume e muito brilho. Combina com o Anel Duo.",2,""),
 "brinco-gala": ("Brinco Gala","brincos",None,None,"liso","Quente, vibrante e com personalidade.",2,""),
 "pulseira-masculina-elo-longo": ("Pulseira Masculina Elo Longo","pulseiras",None,None,"liso","Minimalismo com atitude.",2,"Noble"),
 "pulseira-masculina-6x2": ("Pulseira Masculina 6x2","pulseiras",None,None,"liso","Estilo sutil, presença garantida.",1,"Noble"),
 "pulseira-masculina-3x1": ("Pulseira Masculina 3x1","pulseiras",None,None,"liso","Clássica, fina e sempre certa.",1,"Noble"),
 "pulseira-masculina-grume-dupla": ("Pulseira Masculina Grume Dupla","pulseiras",None,None,"liso","Leve no pulso, forte no visual.",1,"Noble"),
}
DESTAQUES = ["anel-duas-gotas","choker-laminada","brinco-goutte"]
HOME = ["brinco-soleil","corrente-coracao-liso","anel-celeste","pulseira-luxo","anel-lien","argola-tubo"]
MENU = ["anel-duas-gotas","brinco-soleil","choker-laminada","pulseira-luxo"]

CUIDADOS = [
 ("Evite água de mar e piscina","O sal e o cloro são corrosivos e podem danificar o banho da peça."),
 ("Perfume, creme e spray, só antes","Aplique seus produtos e espere secar antes de colocar os acessórios."),
 ("No banho, pode","Ajuda a remover suor e oleosidade. Só não esqueça de secar bem depois."),
 ("Na academia, não","Suor, atrito e impacto podem desgastar a peça."),
 ("Guarde com carinho","Em saquinhos individuais, longe da umidade e da luz direta."),
 ("Limpeza suave, sempre","Uma flanela seca e macia basta. Evite produtos abrasivos."),
]
NAO_COBRE = ["danos por quebra","arranhões","perda de pedras","desgaste natural","manchas por produtos químicos","mau uso","oxidação do metal"]

ARTIGOS = {
 "bijuteria-folheado-semijoia-ou-joia": dict(t="Bijuteria, folheado, semijoia ou joia?", r="O que muda em matéria, valor e durabilidade, para você escolher sabendo.", d="25/06/2025", img="ed-solitario", alt="Anel solitário dourado entre dedos com esmalte vinho",
  corpo="""<p class="lead">Conhecer o que se usa é um gesto de elegância. As quatro palavras parecem sinônimos, mas cada uma carrega diferenças importantes.</p>
<dl class="graus">
<div><dt>Bijuteria</dt><dd>Feita com materiais simples, sem banho de metais nobres. Baixo custo, baixa durabilidade.</dd></div>
<div><dt>Folheado</dt><dd>Uma camada muito fina de ouro ou prata sobre metal comum. Exige cuidado e desgasta com o tempo.</dd></div>
<div class="aqui"><dt>Semijoia</dt><dd>Banho espesso de ouro, acabamento refinado e proteção antialérgica. É o que você encontra na Prunelle.</dd></div>
<div><dt>Joia</dt><dd>Feita com metais nobres e pedras preciosas. Valor eterno, beleza atemporal.</dd></div>
</dl>
<p>Na Prunelle, todas as peças são banhadas a ouro 18K, hipoalergênicas e têm 1 ano de garantia.</p>"""),
 "uma-cidade-uma-peca": dict(t="Uma cidade da França, uma peça da Prunelle", r="Cinco cidades, cinco jeitos de ser. Qual delas combina mais com você?", d="08/07/2025", img="ed-paris", alt="Rua arborizada com mesas de café em Paris",
  corpo="""<p class="lead">Prunelle é francesa no nome e no olhar. Cada peça traduz um pouco desse estilo leve, elegante e cheio de significado.</p>
<dl class="graus">
<div><dt>Paris</dt><dd>Clássica, elegante, sempre refinada. <em>Brinco Ponto de Luz.</em></dd></div>
<div><dt>Nice</dt><dd>Leve, ensolarada, descomplicada. <em>Corrente Nice.</em></dd></div>
<div><dt>Lyon</dt><dd>Discreta, sofisticada e forte sem esforço. <a href="../produto/anel-oval.html">Anel Oval</a></dd></div>
<div><dt>Toulouse</dt><dd>Romântica, delicada e cheia de charme. <a href="../produto/corrente-coracao-liso.html">Coração Liso</a></dd></div>
<div><dt>Marseille</dt><dd>Quente, vibrante e com personalidade. <a href="../produto/brinco-gala.html">Brinco Gala</a></dd></div>
</dl>"""),
 "como-cuidar-das-suas-semijoias": dict(t="Como cuidar das suas semijoias", r="Seis hábitos simples que fazem o brilho durar.", d="", img="ed-mesa", alt="Brincos dourados sobre superfície clara, com sombras longas", corpo=None),
}
