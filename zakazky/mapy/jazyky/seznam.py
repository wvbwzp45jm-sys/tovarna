"""Úřední jazyky zemí, kde Mapemo vyjde (162: App Store 160, jen Google Play Bangladéš a Etiopie). python3 -I -B seznam.py
Země z ~/kod/studio/produkty/mapy/zeme_obchod.py (30. 12. 2026). Úřední jazyky psala Továrna z vlastní znalosti, lidé: JAZYKY.md Výzkumu, zbytek odhad."""
import sys, os
sys.path.insert(0, os.path.expanduser("~/kod/studio/produkty/mapy"))
import zeme_obchod as Z
U = """AF fa ps|AL sq|DZ ar ber|AO pt|AI en|AG en|AM hy|AU en|BS en|BH ar|BB en|BE nl fr de|BZ en|BJ fr|BM en|BT dz|BO es qu ay gn|BA bs hr sr|BW en tn|BR pt-BR|VG en|BN ms|BG bg|BF fr|HR hr|CD fr|DM en|DO es|DK da|EG ar|EC es|EE et|SZ en ss|FJ en fj hif|PH fil en|FI fi sv|FR fr|GA fr|GM en|GH en|GD en|GE ka|GT es|GW pt|GY en|HN es|ID id|IE ga en|IQ ar ku|IS is|IT it|IL he|JM en|JP ja|YE ar|ZA en zu xh af nso tn st ts ss ve nr|KR ko|JO ar|KY en|KH km|CM fr en|CA en fr|CV pt|QA ar|KZ kk ru|KE sw en|CO es|CG fr|XK sq sr|CR es|CY el tr|KG ky ru|LA lo|LY ar|LR en|LT lt|LV lv|LU lb fr de|MG mg fr|MY ms|MW en ny|MV dv|ML fr|MT mt en|MU en|MR ar|HU hu|MX es|FM en|MD ro|MN mn|MS en|MZ pt|MM my|NA en|NR na en|NE fr|NG en|NI es|NL nl|NO nb nn|NZ en mi|DE de|OM ar|PW pau en|PA es|PG en tpi ho|PY es gn|PE es qu ay|CI fr|PL pl|PT pt|AT de|RO ro|RW rw en fr sw|SV es|SA ar|SN fr|MK mk sq|SC en fr crs|SL en|SG en ms zh-Hans ta|SK sk|SI sl|AE ar|GB en cy|RS sr|LK si ta|SR nl|LC en|KN en|ST pt|VC en|TZ sw en|TW zh-Hant|TH th|TO to en|TT en|TN ar|TR tr|TM tk|TC en|TJ tg|US en|UG en sw|UA uk|UY es|UZ uz|VU bi en fr|ZM en|ZW en sn nd ny xh st tn|AZ az|TD fr ar|ME cnr sr sq bs hr|CZ cs|GR el|SB en|ES es ca gl eu|SE sv|CH de fr it rm|BD bn|ET am om ti so aa"""
Z2 = {r.split()[0]: r.split()[1:] for r in U.split("|")}
assert set(Z2) == set(Z.ZEME), (set(Z2) ^ set(Z.ZEME))
JAZ = {}
for z, js in Z2.items():
    for j in js: JAZ.setdefault(j, []).append(z)
MA = "cs en de es fr it pl pt-BR ja ko tr id th ar".split()
bez = [z for z, js in Z2.items() if not {("pt-BR" if j == "pt" else j) for j in js} & set(MA)]
print(len(Z2), "zemí,", len(JAZ), "jazyků; zapnutých", len([j for j in JAZ if j in MA])); print("země bez zapnutého úředního jazyka:", len(bez), [(Z.jm(z), Z2[z]) for z in bez])
for j in sorted(JAZ, key=lambda j: -len(JAZ[j])):
    if j not in MA: print(j, len(JAZ[j]), " ".join(JAZ[j]))
