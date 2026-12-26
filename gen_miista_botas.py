# -*- coding: utf-8 -*-
"""MIISTA botas -> miista_botas.json. Formula EUR x 6.5 + 5477 (termina em 7).
Titulo MIISTA + nome EN maiusculo. Descricao fiel ao anuncio, PT 3a pessoa.
Numeracao EU mantida (site nao expoe conversao BR). Produto entra em 3 categorias Stivali."""
import json
from decimal import Decimal, ROUND_HALF_UP
CATS=[37387075,37387139,37393571]  # todas as 3 categorias
ADD=5477
BASE="https://cdn.sanity.io/images/mq16w1ud/production/"
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
MAT_CC="Cabedal em couro bovino, forro em couro bovino, solado de couro"
MAT_SHEEP="Cabedal em couro de carneiro, forro em couro bovino, solado de couro"
MAT_RUB_COW="Cabedal em couro bovino, forro em couro bovino, solado de borracha"
MAT_RUB_SHEEP="Cabedal em couro de carneiro, forro em couro bovino, solado de borracha"
MAT_RUB_GOAT="Cabedal em couro caprino, forro em couro bovino, solado de borracha"
MAT_COWGOAT="Cabedal em couro bovino e caprino, forro em couro bovino, solado de couro"
SZ7=["35","36","37","38","39","40","41"]
SZ9=["35","36","37","38","39","40","41","42","43"]
P=[
 {"name":"Armelle Boots Black Leather","cor":"Black","corpt":"preto","eur":810,"sz":SZ7,"mat":MAT_SHEEP,
  "imgs":["e8a5d6de433a8e740e6d62f8eb5966549b62e0bf-2560x3838.jpg","e819dd33a6439c339f4adae3b6db1f4d89f6a8dd-2560x3838.jpg","42ae6d74c09cf4319faabda443c342731cff9ad1-2560x3838.jpg","ce21ce9b299b97bbc0feaa3f6bf32a37016e4329-2560x3838.jpg","e9a65bf20323b244483ac33e9d010628564a20f4-2560x3839.jpg","770c19a9598d7f54a9ca805ca05de83fa0a423d8-2560x3838.jpg","ad0abdb7ada6ca9c93f97441182badd28a5a9955-2560x3840.jpg","16449b02768f4a984c2ce8b72a9238446f712fa4-2560x3840.jpg"],
  "desc":"A Armelle e uma bota acima do joelho, de cano largo, em couro preto, com bico quadrado alongado, painel de couro no bico e salto anabela curvo. Pode ser usada de mais de uma forma gracas ao ziper prateado de duas vias que percorre a frente ate o bico. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria e biqueira em borracha. Altura do salto: 7,5 cm. Acompanha um par de capas de salto para reposicao na caixa."},
 {"name":"Paola Boots Black Leather","cor":"Black","corpt":"preto","eur":365,"sz":SZ7,"mat":MAT_RUB_COW,
  "imgs":["bca4e695b9aa475e6c8ab5b2a68a23d85f4839f7-2560x3840.jpg","742ee2fe4f606858041fba3260f5749990b9e03c-2560x3840.jpg","6c83b0f431081b3c808f5b491e85914938dcd06d-2560x3840.jpg","5831c70b79dbc951af87993c5c02f594ab79bcee-2560x3840.jpg","e39510aa0a9f003aaca15b2aca6bafa5cd906984-2560x3840.jpg","767506e34ed576e44abd88f9dfd163dee7aa2efe-2560x3840.jpg"],
  "desc":"A Paola e uma ankle boot preta de bico quadrado, com salto embutido revestido em couro e solado retangular de borracha que envolve a traseira do calcanhar. O design e inspirado numa jaqueta biker classica, com aba de couro que contorna a bota e pode ser aberta pelo ziper e deixada solta. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria e solado de borracha moldado. Altura do salto: 5 cm."},
 {"name":"Jadwig Boots Black Navy Leather","cor":"Black Navy","corpt":"preto e azul-marinho","eur":620,"sz":SZ7,"mat":MAT_COWGOAT,
  "imgs":["86304e19447a83c18251e01f82423da0de7aeec9-2560x3840.jpg","ace3729350260e70a67083646a80f6e5203d0360-2560x3840.jpg","2657784e162a41f291c339905f1881e464f561d3-2560x3840.jpg","bb0354f802c30a84fc8803468eedf372a3aeddbf-2560x3840.jpg","8e82181c1737d517c17a4aa4fe0c65f972b90e73-2560x3840.jpg","179d4e25c0c9d4d1c5e56ab930a07012e680beed-2560x3840.jpg"],
  "desc":"A Jadwig e uma ankle boot ajustada com design em paineis de couro azul-marinho e preto em contraste e acabamento curvo ate o bico fino. Tem solado em formato de bico saliente e salto esculpido fino de 6 cm. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria, capa de salto em borracha e biqueira em borracha. Altura do salto: 6 cm. Acompanha um par de capas de salto para reposicao."},
 {"name":"Jadwig Boots Black Brown Leather","cor":"Black Brown","corpt":"preto e marrom","eur":620,"sz":SZ7,"mat":MAT_CC,
  "imgs":["00778a4ad9fe5866d8ad5c5a11385f1e450760ef-2560x3838.jpg","7445b2d7b2d0152ea737c9e5a264748a5d67f0d0-2560x3838.jpg","73fc98646727687763a3af3bd600dfd5fc5754d9-2560x3838.jpg","c38ff421552afa880895637434da9dedf062f215-2560x3839.jpg","498b298e062942c87079de0fddc315b8a1249762-2560x3838.jpg","43fa22eafb324b762ac8ceac158678ebac9771cc-2560x3838.jpg","d2e6623d292397c131147f5a4d3b67266e1089e3-2560x3840.jpg","6b928f360e3c6aab6e6a9d0e10fb341351f8370c-2560x3840.jpg"],
  "desc":"A Jadwig e uma ankle boot ajustada com design em paineis de couro preto e marrom em contraste e acabamento curvo ate o bico fino. Tem solado em formato de bico saliente e salto esculpido fino de 6 cm. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria, capa de salto em borracha e biqueira em borracha. Altura do salto: 6 cm. Acompanha um par de capas de salto para reposicao."},
 {"name":"Carissa Boots Black Leather","cor":"Black","corpt":"preto","eur":530,"sz":SZ7,"mat":MAT_SHEEP,
  "imgs":["a8c0421a24b5d9c3ed99499c75d69929117f341d-2560x3840.jpg","03bfcfc36151f560d9f29888854d025c9153a2ba-2560x3840.jpg","5f381c4e2e741cf1d1f5cb5d909b21efc2999dde-2560x3840.jpg","7ec1fb4559149f8123b8899184403634589586cb-2560x3840.jpg","90905f2033fa1705a34369415a1e8b2aa1a0149d-2560x3840.jpg","f5aa048284487672bad8adebfd4bad436f90ea01-2560x3839.jpg","3928f80745ecb13e40befdbfbdf23d0f74c1670b-2560x3840.jpg"],
  "desc":"A Carissa e uma bota bailarina, formada por uma longa e ampla meia de couro que envolve uma sapatilha, com detalhe de tira de couro. Confeccionada em couro macio e sem forro, pode ser usada de varias formas, franzindo para baixo ou puxando o cano ate a altura total. Forro em couro bovino de curtimento vegetal e palmilha ultramacia com espuma de memoria. Altura do salto: 0,5 cm. Observacao: devido ao design distinto, o contraforte traseiro pode dobrar e se danificar; recomenda-se calca-la sempre sentada."},
 {"name":"Eliette Boots Black Leather","cor":"Black","corpt":"preto","eur":465,"sz":SZ9,"mat":MAT_RUB_SHEEP,
  "imgs":["a16636e202b3d415833c6191e84b203ea6786f33-2560x3840.jpg","033ddabdc502c2627e12dee317881b2f2c1d37bf-2560x3840.jpg","a536e2030f3781d9267d3bddb1f9abdc8a34dee9-2560x3841.jpg","0c7eefef3d7ba4c42deacf3e62bafdbd49aaf017-2560x3840.jpg","adfae1404f7bc4290469361ad93e14602f76b62c-2560x3840.jpg","f77d82c3d8af959ac7999e6b55d29a94e9e406c8-2560x3840.jpg","d15fe0948d764ce37a2e6dfbb92f0d760f5525e1-2560x3840.jpg"],
  "desc":"A Eliette e uma sneaker boot com duas identidades. Em couro preto liso, traz um entrelacado de cadarcos que percorre toda a frente ate o bico e solado de borracha moldado. Um painel de couro removivel com amarracao, preso por botoes de pressao, transforma o modelo de ankle boot em bota de cano alto. Forro em couro bovino de curtimento vegetal, palmilha removivel ultramacia com espuma de memoria e solado de borracha ranhurado. Altura do salto: 1 cm."},
 {"name":"Gilberte Boots Black Leather","cor":"Black","corpt":"preto","eur":665,"sz":SZ7,"mat":MAT_SHEEP,
  "imgs":["9f5ac0d94e41a83b705788d744150830058d4a12-2560x3840.jpg","a8c98b7c5a532f25abacf86e4448bbb4b2d4268e-2560x3840.jpg","39141ceb0997f92be79cdb8908f44fed2e6b2d27-2560x3840.jpg","1fbf9f8eece0c54016b2a9be801cfde6917e089c-2560x3839.jpg","329052e9d109d6eaf8d0d91180d378d58fad5697-2560x3840.jpg","b24380d3fe1865ab4075e084323f973451e802c7-2560x3840.jpg"],
  "desc":"A Gilberte e uma bota alta de calce facil (pull-on), com bico quadrado alongado, solado em formato de bico saliente e salto esculpido fino. Em couro preto, apresenta detalhe de tiras de couro craquelado ao redor do pe e um cinto removivel que envolve o topo da bota, permitindo usa-la de mais de uma forma. Forro em couro bovino de curtimento vegetal, palmilha removivel ultramacia com espuma de memoria e biqueira em borracha. Altura do salto: 5,5 cm. Acompanha um par de capas de salto para reposicao."},
 {"name":"Zenaida Boots Tan Black Leather","cor":"Tan","corpt":"caramelo","eur":495,"sz":SZ7,"mat":MAT_CC,
  "imgs":["28f9cab18e4b654d62512a2c3190af2d2c4fb0d2-2560x3840.jpg","e705e393937eb91f127333c24286a689976d8902-2560x3840.jpg","7521bb49c591a81fd8af1a9b31d0f3d2fab7579b-2393x3589.jpg","b4a699ee1b4cd155f15b79afae7e5f4f0ae8839c-2515x3772.jpg","681abadbe946af354879f7fb70b0e3d9ed6672f8-2306x3458.jpg","d10a18d3b050ae2596d36a7105e5e2ee14056ee2-2560x3840.jpg"],
  "desc":"A Zenaida e uma ankle boot em couro caramelo (tan), com bico fino alongado e salto esculpido fino, combinando um cano ajustado com ziper que cobre o calcanhar a um estilo de escarpim, criando um hibrido de modelos. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria, capa de salto e biqueira em borracha."},
 {"name":"Carissa Boots Tan Black Leather","cor":"Tan","corpt":"caramelo","eur":530,"sz":SZ7,"mat":MAT_SHEEP,
  "imgs":["3a74de866adf135d6119743e35f025330ea46473-2560x3840.jpg","9e9ea4a3fd70ec90f83bc17c1f45ac1dc8640b55-2560x3840.jpg","f221cb4c05e00502f27b0a226c12afe482ed5316-2560x3840.jpg","4bd4e2a0238d593b6733e9d34fe900a2d2af2e42-2560x3841.jpg","9465b74c8386bbd58377ded6b83077e9a58b22d4-2560x3840.jpg","ed4d939f0eef0093fa347c024190906c721a8426-2560x3840.jpg","2d7551a4bdd758fcbcb1d55967db0bdfdb32b3bf-2560x3840.jpg"],
  "desc":"A Carissa e uma bota bailarina, formada por uma longa e ampla meia de couro que envolve uma sapatilha, com detalhe de tira de couro, nesta versao em couro caramelo (tan). Confeccionada em couro macio e sem forro, pode ser usada de varias formas, franzindo para baixo ou puxando o cano ate a altura total. Forro em couro bovino de curtimento vegetal e palmilha ultramacia com espuma de memoria. Altura do salto: 0,5 cm. Observacao: devido ao design distinto, o contraforte traseiro pode dobrar e se danificar; recomenda-se calca-la sempre sentada."},
 {"name":"Carissa Boots Brown Brush Off Leather","cor":"Brown","corpt":"marrom","eur":530,"sz":SZ7,"mat":MAT_CC,
  "imgs":["309a185ae748fb58f99056100e91b1249bef9264-2560x3840.jpg","f364f481e7be4f0d55b210c9d1c380d12c58f4f9-2560x3840.jpg","cdee8a4e48d9f57278358617bc1932a63e4f3930-2560x3840.jpg","0f03434b490227c98803b3cb45b610e693b34afc-2560x3840.jpg","45561ad7fdc77536398ade48bcd75c2f3b63bd21-2560x3840.jpg","a498d4f098fd253477e4624e3bb064ba1047e0eb-2560x3841.jpg","dc5d3d7b6c01e64690f15b9bf918f944ddf9de6b-2560x3840.jpg"],
  "desc":"A Carissa e uma bota bailarina, formada por uma longa e ampla meia de couro que envolve uma sapatilha, com detalhe de tira de couro. Confeccionada em couro macio e sem forro, pode ser usada de varias formas, franzindo para baixo ou puxando o cano ate a altura total. O couro recebe acabamento brush-off que cria uma patina de duas tonalidades, que evolui com o tempo. Forro em couro bovino de curtimento vegetal e palmilha ultramacia com espuma de memoria. Altura do salto: 0,5 cm. Observacao: devido ao design distinto, o contraforte traseiro pode dobrar e se danificar; recomenda-se calca-la sempre sentada."},
 {"name":"Ginette Boots Black Leather","cor":"Black","corpt":"preto","eur":390,"sz":SZ7,"mat":MAT_RUB_COW,
  "imgs":["0368f9cb4da69b7ec6d54abdf6e22c68cdaf6500-2560x3840.jpg","c7f5bfa43bc66b875909e44255c2315baadd2d0f-2560x3840.jpg","1852ff254f09b46cd0b0fb3e791cdd60682f7fe1-2560x3840.jpg","f045d78da0042c3d48042ce8105789a82e1fc945-2560x3840.jpg","e3c5ee02218ed2e6afcac6bb430028727f5b94d3-2560x3840.jpg","f0314b53999994de912df50bb28d8d937fac2cbd-2560x3840.jpg","7f075e6afad30462eb36ae1596330ac83a31c701-2560x3840.jpg"],
  "desc":"A Ginette e uma bota com dupla identidade. Em couro preto liso, traz cadarcos duplos, bico quadrado arredondado, solado de borracha esculpido e generoso e aba envolvente no calcanhar. Um painel de couro com amarracao, preso por botoes de pressao, transforma a ankle boot em bota de cano alto, permitindo usa-la de mais de uma forma. Forro em couro bovino de curtimento vegetal e palmilha ultramacia com espuma de memoria. Altura do salto: 3 cm."},
 {"name":"Eliette Boots Navy Leather","cor":"Navy","corpt":"azul-marinho","eur":460,"sz":SZ9,"mat":MAT_RUB_GOAT,
  "imgs":["4f31ef59053200b27f0c24605d599db9aeff3250-2560x3840.jpg","3529251cca2963f77bd5d1bab2ed93bdcb72ba95-2560x3839.jpg","c51d6708a7f9ec7eddc3bc8b4c84f08848c3d169-2560x3840.jpg","5d11b30807e440ac55298061ff698ad81f559f78-2560x3840.jpg","851cd3cf2a8eb7042f0a0f6565c3b2a48987403d-2560x3840.jpg","9ef6f794486f7dd9ab7ce5a133da36a31898a6db-2560x3840.jpg","742c9abcbe45be775f249e018bb401b90f73cdf3-2560x3840.jpg"],
  "desc":"A Eliette e uma sneaker boot com duas identidades, nesta versao em couro azul-marinho liso. Traz um entrelacado de cadarcos que percorre toda a frente ate o bico e solado de borracha moldado. Um painel de couro removivel com amarracao, preso por botoes de pressao, transforma o modelo de ankle boot em bota de cano alto. Forro em couro bovino de curtimento vegetal, palmilha removivel ultramacia com espuma de memoria e solado de borracha ranhurado. Altura do salto: 1 cm."},
 {"name":"Edmee Boots Brown Leather","cor":"Brown","corpt":"marrom","eur":665,"sz":SZ7,"mat":MAT_SHEEP,
  "imgs":["86039231fa06ac6a778149ff05597b147f8122aa-2560x3840.jpg","8b08ecd9211c8299785e7e837c3e2c094bdddf58-2560x3840.jpg","157f8b8fe027c67ed3dcaa23b878d42fe6c751fc-2560x3840.jpg","9cf0d5b746ac14289d03e4f5a3ae5ad64d8ac30c-2560x3840.jpg","4e46c12cb44f6f18d2b9e24abe4494f06e7416d8-2560x3840.jpg","cb06af2d47af21505d37f8341699386036894c26-2560x3840.jpg"],
  "desc":"A Edmee e uma bota de cano alto (ate o joelho) de calce facil, em couro marrom, com silhueta de cano mais largo, bico quadrado alongado e salto anabela curvo. Apresenta duas tiras de couro com fivela na frente e outra no topo, permitindo diferentes formas de usar. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria e biqueira em borracha. Altura do salto: 7,5 cm. Acompanha um par de capas de salto para reposicao."},
 {"name":"Aldona Boots Brown Leather","cor":"Brown","corpt":"marrom","eur":620,"sz":SZ7,"mat":MAT_CC,
  "imgs":["e23f4616bacad17357a0d08a4e135d4c7f65d77f-2560x3840.jpg","6d7ac3d158fc2ec377c5f2a1be899e25c6fb7961-2560x3840.jpg","b136ac363a3dccce7e148e244949ab81fdc5ff1c-2560x3840.jpg","29886a948b0bfa100ed2adb41a1bb06f1e0522f0-2560x3841.jpg","b68d9d9b0f616150930aa1e3c66c5715e4975976-2560x3840.jpg"],
  "desc":"A Aldona e uma bota alta e ajustada em couro marrom, com bico fino, solado em formato de bico saliente e salto esculpido de 6 cm. O design traz um longo e estreito painel central de couro entrelacado por cadarcos nas laterais, que percorrem toda a frente da bota ate o bico. Forro em couro bovino de curtimento vegetal, palmilha ultramacia com espuma de memoria e biqueira em borracha. Altura do salto: 6 cm. Acompanha um par de capas de salto para reposicao."},
]
out=[]
for p in P:
    nome=("MIISTA "+p["name"]).upper()
    preco=preco7(p["eur"])
    nota="Numeracao europeia (EU): "+", ".join(p["sz"])
    bullets=[p["mat"], nota, "Produto original MIISTA, importado \u00b7 pronta entrega"]
    seo_t=f"{p['name']} MIISTA {p['cor']}"[:70]
    seo_d=(f"Bota MIISTA {p['name']} na cor {p['corpt']}, couro original importado. Em ate 12x. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"MIISTA","marca_header":"MIISTA","secao":"CAIMENTO & MATERIAL",
      "images":[BASE+f for f in p["imgs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["miista","botas","feminino",p["cor"].lower()],
      "sizes":p["sz"],"category_id":CATS[0],"category_ids":CATS,"weight":1.2,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/miista_botas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",len(x["sizes"]),"tam","|",len(x["images"]),"fotos")
