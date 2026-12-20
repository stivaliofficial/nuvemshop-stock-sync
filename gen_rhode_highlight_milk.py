# -*- coding: utf-8 -*-
"""RHODE HIGHLIGHT MILK -> rhode_highlight_milk.json. 1 anuncio com 4 tons (01-04),
cada tom com sua foto (fluxo color_variants). cat 42699662 Novidades. EUR 37 -> R$560,5."""
import json
from decimal import Decimal
CAT=42699662
IMGBASE="https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))
PR=preco(37)
TONS=[("01","highlight-milk-1-main.png"),("02","highlight-milk-2-main.png"),
      ("03","highlight-milk-3-main.png"),("04","highlight-milk-4-main.png")]
prod={
 "name":"RHODE HIGHLIGHT MILK","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":"4 tons","price_brl":PR,
 "descricao":"Iluminador hibrido da Rhode, disponivel em 4 tons (01 a 04), que realca a pele nua e a maquiagem com acabamento shimmer e luminoso. Feito com a formula assinatura da Glazing Milk, entrega hidratacao clinicamente comprovada, beneficios de skincare e um brilho perolado suave. Escolha o tom na opcao.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","4 tons disponiveis - selecione na opcao","Pronta entrega / importado"],
 "seo_title":"Rhode Highlight Milk (4 tons)",
 "seo_description":"Highlight Milk da Rhode (Hailey Bieber) em 4 tons. Iluminador hibrido original, importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","iluminador","highlight milk","novidades"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.15,"stock":2,
 "color_variants":[{"cor":n,"price_brl":PR,"img":IMGBASE+a,"sizes":["\u00danico"]} for n,a in TONS],
}
json.dump([prod],open("/home/claude/nuvemshop-stock-sync/rhode_highlight_milk.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(prod["name"],"|",len(prod["color_variants"]),"tons | R$",PR,"cada")
