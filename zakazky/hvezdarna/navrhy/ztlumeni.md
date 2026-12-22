# Ztlumení jedním klepnutím (Vojta schválil funkci 22. 12.; vzhled posoudil Design 22. 12. 7:55)

STAV: výjimka ze Smaragdu čeká na Vojtovo ano (Design poslal Minii, termín 14:00). Připravit ano, do sestavení až po jeho ano.

Místo: první tlačítko v .pohled, nad plus, v téže kapsli (nejvýš 4 skla). Ne menu, ne horní kapsle. Na mapě být nemusí.
- obnovPohled() celý #pohled skrývá (vypnuté „tlacitka“, začátek ukázky): podmínku rozdělit, ztlumení během tahu vždy, plus/minus/sever podle nastavení.
- 320×568: samotné ztlumení 52×52 px prvnímu tahu nevadí. Se čtyřmi tlačítky sahá kapsle asi do y 252 a zakryje poslední hvězdu Kasiopeje (288, 230): ošetřit, třeba posunem kresby.
- Toast #pohled na chvíli schová, v pořádku.

Ikony jako místní symboly vedle #sever (mřížka 24, tah 2 ze třídy ikona):
- zvuk: `<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="M15.5 9.2a4 4 0 0 1 0 5.6M18.3 6.5a7.8 7.8 0 0 1 0 11"/>`
- zvuk-vypnuto: `<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="m16 9.5 5 5M21 9.5l-5 5"/>`

Chování: stálý popisek „Ztlumit zvuk a vibrace“ + aria-pressed. Zapamatovat kombinaci zvuky/hudba/vibrace a zrušením vrátit přesně ji; když nic zapamatovaného není, výchozí. Ikona „vypnuto“ jen když je vypnuté všechno.

Ověřit: 320 px při 100 a 200 %, jeden RTL jazyk.

Boční list od 840 px: přilepené hlavní tlačítko nechat (Design doporučuje výjimku, taky čeká na Vojtu).
