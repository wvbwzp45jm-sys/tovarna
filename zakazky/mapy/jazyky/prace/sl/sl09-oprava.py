import re
D='/Users/hub/kod/tovarna/zakazky/mapy/jazyky/prace/sl/'
F={5076:"Star rek o 808 mostovih Osake je pomenil, da je nečesa toliko, da se ne da prešteti.",
4959:"Prvi naseljenci so bili leta 1871 kovač in njegova družina.",
5252:"Vsako nedeljo glavne ceste za nekaj ur zaprejo za avtomobile in prepustijo kolesarjem.",
5729:"Hrib Cerro de la Campana, po naše Hrib zvona, naj bi dobil ime po zvoku svojih skal.",
5159:"Tu ima sedež ena največjih korejskih rodbin Kim. Pravi, da izvira od starodavnih kraljev.",
4825:"V bližini so ruševine velikanskega tempeljskega kompleksa. Pred 900 leti so se tam ljudje tudi učili.",
4861:"Na mestnih avtobusih so uvedli nenavadno plačilo: potniki so vozovnico plačali z odpadno plastiko.",
5055:"v dolini na otoku Honšu, z gorami na treh straneh"}
for n in ('09','10'):
    src=[l.split('\t')[0] for l in open(D+f'zdroj-{n}.tsv') if not l.startswith('#')]
    out=[]
    for x in 'abc':
        p=D+f'preklad-{n}{x}.tsv'; L=[l.rstrip('\n').split('\t') for l in open(p)]
        for r in L:
            if int(r[0]) in F: r[1]=F[int(r[0])]
        open(p,'w').write(''.join('\t'.join(r)+'\n' for r in L)); out+=[r[0] for r in L]
        print(p[-7:],len(L),[r for r in L if len(r)!=2 or re.search('[–—!]',r[1]) or (r[1].endswith('.') and len(r[1])<15)])
    print(n,src==out)
