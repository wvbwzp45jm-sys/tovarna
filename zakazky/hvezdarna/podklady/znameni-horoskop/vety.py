"""Věty týdenního horoskopu cs+en. Vzdálenost znamení: 0 stejné, 1 sousední, 2 ob jedno, 3 čtvrtina kruhu, 4 třetina, 5 bez spojení, 6 naproti. Vždy dvě varianty."""
VZT = {"cs": ["ve tvém znamení", "hned vedle tvého znamení", "dvě znamení od tvého", "čtvrt kruhu od tvého znamení", "třetinu kruhu od tvého znamení", "pět znamení od tvého", "přesně naproti tvému znamení"],
       "en": ["in your own sign", "right next to your sign", "two signs from yours", "a quarter of the circle from your sign", "a third of the circle from your sign", "five signs from yours", "directly opposite your sign"]}
CS = {
"Slunce": [
 ["Tvůj čas v roce. Dobrá chvíle začít s něčím vlastním.", "Tradice u toho mluví o chuti dělat věci víc po svém."],
 ["Sousední znamení se podle staré nauky navzájem nevidí. Klidnější týden, který nemusí nikam spěchat.", "Čas na úklid a drobné resty."],
 ["Taková vzdálenost se v tradici bere jako přátelská. Spojuje se s chutí ozvat se lidem kolem.", "Tradice v tom vidí lehkost a malé dobré nápady."],
 ["Čtvrtina kruhu je v tradici napětí, které člověka rozhýbe.", "Dvě přání táhnou každé jinam. Stačí si jedno vybrat."],
 ["Třetina kruhu spojuje znamení stejného živlu. Tradice jí přisuzuje lehkost a souhru.", "Tradice to spojuje s radostí z toho, co už umíš."],
 ["Znamení v téhle vzdálenosti se podle staré nauky navzájem nevidí. Pozvání zkusit něco nezvyklého.", "Týden na drobné úpravy: přesunout, opravit, zjednodušit."],
 ["Protější znamení se berou jako zrcadlo. Zkus se na sebe podívat očima druhých.", "Od tvých narozenin uběhlo asi půl roku. Chvíle ohlédnout se, co se změnilo."]],
"Merkur": [
 ["Merkuru patří v tradici slova. Zkus napsat něco, co dlouho odkládáš.", "Tradice u toho mluví o zvědavosti a rychlých nápadech. Vyplatí se je zapsat."],
 ["Tiché přemýšlení, které ještě nepotřebuje posluchače.", "Hledáš správné slovo? Zkus na něj chvíli netlačit."],
 ["Tradice v tom vidí lehké rozhovory a dobré otázky.", "Vhodná chvíle něco se naučit od někoho blízkého."],
 ["Různé názory u jednoho stolu. Pomáhá nejdřív poslouchat.", "Když se myšlenky perou, zkus místo debaty procházku."],
 ["Tradice to spojuje s porozuměním, na které stačí pár slov.", "Dobrý čas na knihu, hádanku nebo dlouhý rozhovor."],
 ["Týden, kdy se vyplatí přečíst zprávu dvakrát.", "Zkus úhel pohledu, který tě ještě nenapadl."],
 ["Tradice v tom vidí rozhovor dvou stran, kde má každá kus pravdy.", "Zkus se zeptat, místo hádat, co si druhý myslí."]],
"Venuše": [
 ["Venuši patří v tradici krása a náklonnost. Týden pro hezké drobnosti.", "Tradice u toho mluví o vlídnosti, i k sobě."],
 ["Tichá náklonnost, která nepotřebuje velká slova.", "Radost z obyčejných věcí, které člověk snadno přehlédne."],
 ["Tradice v tom vidí příjemnou společnost a smysl pro krásu.", "Dobrá chvíle udělat někomu malou radost."],
 ["Rozdíl ve vkusu, ne v přátelství. Každému se může líbit něco jiného.", "Některá přání si zaslouží zaznít nahlas."],
 ["Tradice to spojuje se souladem a s chutí něco krásného vytvořit.", "Týden pro hudbu, barvy a dobré jídlo s někým."],
 ["Dej šanci něčemu, co ti dřív nic neříkalo.", "Některou krásu je potřeba chvíli hledat."],
 ["Tradice to bere jako pozvánku víc naslouchat druhým.", "Rovnováha mezi tím, co dáváš, a tím, co si necháš dát."]],
"Mars": [
 ["Marsu patří v tradici odvaha. Vyber si jednu věc a začni.", "Tradice u toho mluví o síle, které prospěje jasný cíl."],
 ["Energie se teprve sbírá. Nemusíš ji hned utratit.", "Práce v zákulisí není vidět, ale počítá se."],
 ["Tradice v tom vidí chuť hýbat se a zkoušet věci společně.", "Dobrý čas dokončit něco, co dlouho čeká."],
 ["Tradice tomu přisuzuje netrpělivost. Pomáhá zpomalit o jeden nádech.", "Síla, která potřebuje pohyb víc než hádku."],
 ["Tradice to spojuje s odvahou, která nikoho nepřemáhá.", "Týden na práci rukama ve vlastním rytmu."],
 ["Úsilí nezvyklým směrem. Malé kroky stačí.", "Když starý postup přestal fungovat, zkus jiný."],
 ["Tradice v tom vidí soupeře, od kterého se dá něco naučit.", "Férová domluva místo přetahování."]],
"Jupiter": [
 ["Jupiteru patří v tradici růst a velkorysost. Dovol si chvíli myslet ve velkém.", "Tradice u toho mluví o dobré náladě, která se ráda sdílí."],
 ["Růst, který zatím není vidět, podobně jako u semínka.", "Chvíle na vděčnost za to, co už máš po ruce."],
 ["Tradice v tom vidí otevřené dveře a zvědavost.", "Dobrý čas na plány, zatím jen tužkou."],
 ["Tradice radí nebrat si toho moc najednou. Méně bývá víc.", "Velké sliby umí každý. Hezčí jsou malé a splněné."],
 ["Tradice to spojuje s důvěrou a širším rozhledem.", "Zkus se něco naučit, nebo to naučit někoho jiného."],
 ["Příležitost někdy vypadá jinak, než člověk čekal.", "Cesta oklikou, která stojí za to kvůli výhledu."],
 ["Tradice v tom vidí radost z úspěchu druhých.", "Chvíle přijmout pozvání a poděkovat."]],
"Saturn": [
 ["Saturnu patří v tradici čas a trpělivost. Týden na jednu věc, zato pořádně.", "Tradice u toho mluví o řádu, o který se dá opřít."],
 ["Tichá příprava, na kterou není potřeba spěchat.", "Staré věci, které si zaslouží místo, nebo rozloučení."],
 ["Tradice v tom vidí spolehlivost a pravidelný malý krok.", "Dobrá chvíle zeptat se někoho zkušenějšího."],
 ["Hranice někdy ukáže, co vlastně chceš.", "Trpělivost. Věci mají své tempo a nemusí být hned."],
 ["Tradice to spojuje s klidem, který přichází s cvikem.", "Ohlédni se za prací, kterou už máš za sebou."],
 ["Povinnost, kterou jde udělat jednodušeji.", "Rozmysli si, co jde bez výčitek odložit."],
 ["Tradice v tom vidí dohodu, ve které je jasné, kdo co dělá.", "Úcta k času druhých i k vlastnímu."]]}
EN = {
"Slunce": [
 ["Your time of year. A good moment to begin something of your own.", "Tradition speaks here of the wish to do things more in your own way."],
 ["In the old teaching, neighbouring signs do not see each other. A quieter week with no need to hurry.", "Time for tidying up and small unfinished things."],
 ["Tradition takes this distance as friendly. It is linked with the wish to get in touch with people around you.", "Tradition sees lightness in it, and small good ideas."],
 ["In tradition, a quarter of the circle is a tension that gets you moving.", "Two wishes pull in different directions. Choosing one is enough."],
 ["A third of the circle joins signs of the same element. Tradition gives it lightness and harmony.", "Tradition links it with enjoying what you already do well."],
 ["In the old teaching, signs this far apart do not see each other. An invitation to try something unusual.", "A week for small adjustments: move it, mend it, make it simpler."],
 ["Opposite signs are taken as a mirror. Try to see yourself through other people's eyes.", "Your birthday was about half a year ago. A moment to look back at what has changed."]],
"Merkur": [
 ["In tradition, words belong to Mercury. Try writing something you have long put off.", "Tradition speaks of curiosity and quick ideas. They are worth writing down."],
 ["Quiet thinking that does not need an audience yet.", "Searching for the right word? Try not pushing for a while."],
 ["Tradition sees easy conversations and good questions in it.", "A good moment to learn something from someone close."],
 ["Different opinions at one table. Listening first helps.", "When thoughts wrestle, try a walk instead of a debate."],
 ["Tradition links it with an understanding that needs only a few words.", "A good time for a book, a puzzle or a long talk."],
 ["A week for reading every message twice.", "Try a point of view you have not thought of yet."],
 ["Tradition sees a talk between two sides, each holding a piece of the truth.", "Try asking instead of guessing what others think."]],
"Venuše": [
 ["In tradition, beauty and affection belong to Venus. A week for small lovely things.", "Tradition speaks of kindness, towards yourself too."],
 ["Quiet affection that needs no big words.", "Joy in ordinary things that are easy to overlook."],
 ["Tradition sees pleasant company in it, and an eye for beauty.", "A good moment to give someone a small joy."],
 ["A difference in taste, not in friendship. Everyone may like something else.", "Some wishes deserve to be said out loud."],
 ["Tradition links it with harmony and the wish to make something beautiful.", "A week for music, colours and good food with someone."],
 ["Give a chance to something that never spoke to you before.", "Some beauty takes a while to find."],
 ["Tradition takes it as an invitation to listen more to others.", "The balance between what you give and what you let others give you."]],
"Mars": [
 ["In tradition, courage belongs to Mars. Choose one thing and begin.", "Tradition speaks of a strength that does well with a clear goal."],
 ["Energy is still gathering. You need not spend it right away.", "Work behind the scenes is not seen, but it counts."],
 ["Tradition sees the wish to move and to try things together.", "A good time to finish something that has waited long."],
 ["Tradition links it with impatience. Slowing down by one breath helps.", "A strength that needs movement more than an argument."],
 ["Tradition links it with a courage that overpowers no one.", "A week for working with your hands, at your own rhythm."],
 ["Effort in an unusual direction. Small steps are enough.", "When the old method has stopped working, try another."],
 ["Tradition sees a rival you can learn something from.", "A fair agreement instead of a tug of war."]],
"Jupiter": [
 ["In tradition, growth and generosity belong to Jupiter. Let yourself think big for a while.", "Tradition speaks of a good mood that likes to be shared."],
 ["Growth that cannot be seen yet, much like a seed.", "A moment of gratitude for what is already at hand."],
 ["Tradition sees open doors and curiosity in it.", "A good time for plans, in pencil for now."],
 ["Tradition advises against taking on too much at once. Less is often more.", "Anyone can make big promises. Small ones that are kept are nicer."],
 ["Tradition links it with trust and a wider view.", "Try learning something, or teaching it to someone else."],
 ["An opportunity sometimes looks different from what you expected.", "A detour that is worth it for the view."],
 ["Tradition sees joy in the success of others.", "A moment to accept an invitation and say thank you."]],
"Saturn": [
 ["In tradition, time and patience belong to Saturn. A week for one thing, done properly.", "Tradition speaks of an order you can lean on."],
 ["Quiet preparation that needs no hurry.", "Old things that deserve a place, or a farewell."],
 ["Tradition sees reliability in it, and a small regular step.", "A good moment to ask someone more experienced."],
 ["A limit sometimes shows what you really want.", "Patience. Things have their own pace and need not happen at once."],
 ["Tradition links it with the calm that comes with practice.", "Look back at the work you have already done."],
 ["A duty that can be done more simply.", "Think about what can wait, without regret."],
 ["Tradition sees an agreement where it is clear who does what.", "Respect for other people's time, and for your own."]]}
MESIC = {"cs": {
 "nov": ["Měsíc je kolem novu, noci jsou tmavé. Pro hledání hvězd je to nejlepší týden v měsíci.", "Blíží se nebo právě skončil nov. Slabší hvězdy jsou teď vidět nejlíp.", "Kolem novu Měsíc skoro nesvítí. Dopřej očím aspoň dvacet minut tmy.", "Kolem novu zkus najít hvězdu, kterou ještě neznáš."],
 "dorusta": ["Měsíc dorůstá a svítí hlavně večer. Hvězdy hledej co nejdál od něj.", "Měsíc je každý večer o kus větší. Podívej se na něj dvakrát v týdnu a uvidíš rozdíl.", "Dorůstající Měsíc zapadá během noci. Po jeho západu nebe ztmavne.", "Na hranici světla a stínu má dorůstající Měsíc nejhezčí krátery. Stačí malý ruční dalekohled."],
 "uplnek": ["Měsíc je kolem úplňku a přesvítí slabší hvězdy. Drž se těch nejjasnějších.", "Kolem úplňku Měsíc vychází zhruba při západu Slunce. Stojí za to si počkat.", "Měsíc teď svítí tak, že venku vrháš stín. Zkus poznat souhvězdí jen podle dvou nejjasnějších hvězd.", "Úplněk je dobrá noc na Měsíc a horší na hvězdy. Ty počkají do příštího týdne."],
 "ubyva": ["Měsíc ubývá a vychází čím dál později. Večery budou tmavší.", "Na ubývající Měsíc si každou noc počkáš déle. Hvězdy mezitím mají víc tmy.", "Ubývající Měsíc uvidíš i ráno na denním nebi.", "Večerní nebe zase tmavne. Je dobrý čas vrátit se k rozkreslenému souhvězdí."]},
 "en": {
 "nov": ["The Moon is around new and the nights are dark. This is the best week of the month for finding stars.", "New Moon is near or has just passed. Fainter stars are easiest to see now.", "Around new Moon there is almost no moonlight. Give your eyes at least twenty minutes of darkness.", "Around new Moon, try to find a star you do not know yet."],
 "dorusta": ["The Moon is growing and shines mostly in the evening. Look for stars as far from it as you can.", "The Moon is a little bigger every evening. Look twice this week and you will see the difference.", "A growing Moon sets during the night. After that the sky turns darker.", "Craters look best along the line between light and shadow. Small handheld binoculars are enough."],
 "uplnek": ["The Moon is around full and outshines the fainter stars. Stay with the brightest ones.", "Around full Moon, the Moon rises at about sunset. It is worth waiting for.", "The Moon is bright enough to cast your shadow. Try to recognise a constellation from its two brightest stars.", "Full Moon is a good night for the Moon and a poor one for stars. They will wait until next week."],
 "ubyva": ["The Moon is shrinking and rises later each night. Evenings will be darker.", "You wait a little longer for the shrinking Moon each night. Meanwhile the stars get more darkness.", "You can see the shrinking Moon in the morning too, in the daytime sky.", "The evening sky is growing dark again. A good time to return to an unfinished constellation."]}}

# Věta o skutečné poloze (fakt). Planeta, která během týdne mění znamení, se ten týden nevybírá.
POLOHA = {"cs": {"0": "{planeta} je tento týden ve tvém znamení.", "jinak": "{planeta} je tento týden {ve_znameni}, {vzt}."},
          "en": {"0": "{planeta} is in your own sign this week.", "jinak": "{planeta} is in the sign of {ve_znameni} this week, {vzt}."}}
PLANETY = {"cs": dict(zip(CS, CS)), "en": dict(zip(CS, ["The Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn"]))}
VE = {"cs": ["ve znamení " + x for x in "Berana Býka Blíženců Raka Lva Panny Vah Štíra Střelce Kozoroha Vodnáře Ryb".split()],
      "en": "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()}
# Závěr: kde je skutečné souhvězdí hráče. Hra vybere podle výpočtu výšky pro místo hráče.
SOUHVEZDI = {"cs": {
  "vecer": ["Tvoje souhvězdí je teď večer nad obzorem. Zkus ho najít.", "Tvoje souhvězdí svítí hned po setmění. Klepni a ukážu ti, kterým směrem."],
  "noc": ["Tvoje souhvězdí vychází až později v noci.", "Na své souhvězdí si teď počkáš do noci. Večer je ještě pod obzorem."],
  "rano": ["Tvoje souhvězdí je teď vidět jen ráno před svítáním.", "Kdo vstává brzy, najde tvoje souhvězdí před východem Slunce."],
  "slunce": ["Tvoje souhvězdí je teď na obloze blízko Slunce, takže vidět není. Vrátí se na ranní nebe.", "Tvoje souhvězdí teď svítí ve dne spolu se Sluncem. Nakreslit ho můžeš i tak."],
  "necele": ["Z tvého místa tohle souhvězdí nikdy nevyjde celé. Tady ho uvidíš celé aspoň na obrazovce.", "Část tvého souhvězdí zůstává u tebe vždycky pod obzorem. Na mapě oblohy ho najdeš celé."],
  "nizko": ["Tvoje souhvězdí u tebe vystoupá jen nízko nad obzor.", "Tvoje souhvězdí zůstává u tebe nízko u obzoru. Hledej místo s volným výhledem."]},
 "en": {
  "vecer": ["Your constellation is above the horizon in the evening now. Try to find it.", "Your constellation shines right after dark. Tap and I will show you which way."],
  "noc": ["Your constellation rises later in the night.", "You will have to wait for the night to see your constellation. In the evening it is still below the horizon."],
  "rano": ["Your constellation can be seen only in the morning now, before dawn.", "Early risers can find your constellation before sunrise."],
  "slunce": ["Your constellation is close to the Sun in the sky now, so it cannot be seen. It will return to the morning sky.", "Your constellation is up in the daytime now, together with the Sun. You can still draw it."],
  "necele": ["From where you are, this constellation never rises completely. Here you can see all of it, at least on the screen.", "Part of your constellation always stays below your horizon. The sky map shows all of it."],
  "nizko": ["Your constellation climbs only a little above your horizon.", "Your constellation stays low near your horizon. Look for a place with an open view."]}}
