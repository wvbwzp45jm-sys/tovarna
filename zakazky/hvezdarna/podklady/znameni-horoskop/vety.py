"""Věty týdenního horoskopu cs+en. Vzdálenost znamení: 0 stejné, 1 sousední, 2 ob jedno, 3 čtvrtina kruhu, 4 třetina, 5 bez spojení, 6 naproti. Vždy dvě varianty."""
VZT = {"cs": ["v tvém znamení", "hned vedle tvého znamení", "dvě znamení od tvého", "čtvrt kruhu od tvého znamení", "třetinu kruhu od tvého znamení", "pět znamení od tvého", "přesně naproti tvému znamení"],
       "en": ["in your own sign", "right next to your sign", "two signs from yours", "a quarter of the circle from your sign", "a third of the circle from your sign", "five signs from yours", "directly opposite your sign"]}
CS = {
"Slunce": [
 ["Čte se to jako tvůj čas v roce, kdy je dobré začít s něčím vlastním.", "Tradice u toho mluví o chuti dělat věci víc po svém."],
 ["Sousední znamení se podle staré nauky navzájem nevidí. Čte se to jako klidnější týden bez spěchu.", "Dá se to číst jako čas na úklid a drobné resty."],
 ["Taková vzdálenost se čte jako přátelská. Spojuje se s chutí ozvat se lidem kolem.", "Tradice v tom vidí lehkost a malé dobré nápady."],
 ["Čtvrtina kruhu se čte jako napětí, které člověka rozhýbe.", "Dá se to číst jako dvě přání, která táhnou každé jinam. Stačí si jedno vybrat."],
 ["Třetina kruhu spojuje znamení stejného živlu. Čte se to jako týden, kdy jdou věci lehčeji.", "Tradice to spojuje s radostí z toho, co už umíš."],
 ["Znamení v téhle vzdálenosti se podle staré nauky navzájem nevidí. Čte se to jako pozvání zkusit něco nezvyklého.", "Dá se to číst jako drobné úpravy: přesunout, opravit, zjednodušit."],
 ["Protější znamení se berou jako zrcadlo. Čte se to jako chvíle podívat se na sebe očima druhých.", "Od tvých narozenin uběhlo asi půl roku. Dá se to číst jako chvíle ohlédnout se, co se změnilo."]],
"Merkur": [
 ["Merkur se spojuje se slovy. Čte se to jako týden, kdy se dobře píše i vysvětluje.", "Tradice u toho mluví o zvědavosti a rychlých nápadech. Vyplatí se je zapsat."],
 ["Čte se to jako tiché přemýšlení, které ještě nepotřebuje posluchače.", "Dá se to číst jako hledání správného slova. Přijde, když na něj netlačíš."],
 ["Tradice v tom vidí lehké rozhovory a dobré otázky.", "Čte se to jako vhodná chvíle něco se naučit od někoho blízkého."],
 ["Čte se to jako různé názory u jednoho stolu. Pomáhá nejdřív poslouchat.", "Dá se to číst jako myšlenky, které se perou. Procházka je srovná líp než debata."],
 ["Tradice to spojuje s porozuměním, na které stačí pár slov.", "Čte se to jako dobrý čas na knihu, hádanku nebo dlouhý rozhovor."],
 ["Čte se to jako týden, kdy se vyplatí přečíst zprávu dvakrát.", "Dá se to číst jako úhel pohledu, který tě ještě nenapadl."],
 ["Tradice v tom vidí rozhovor dvou stran, kde má každá kus pravdy.", "Čte se to jako pozvánka zeptat se, místo hádat, co si druhý myslí."]],
"Venuše": [
 ["Venuše se spojuje s krásou a náklonností. Čte se to jako týden pro hezké drobnosti.", "Tradice u toho mluví o vlídnosti, i k sobě."],
 ["Čte se to jako tichá náklonnost, která nepotřebuje velká slova.", "Dá se to číst jako radost z obyčejných věcí, které člověk běžně přehlédne."],
 ["Tradice v tom vidí příjemnou společnost a smysl pro krásu.", "Čte se to jako dobrá chvíle udělat někomu malou radost."],
 ["Čte se to jako rozdíl ve vkusu, ne v přátelství. Každému se může líbit něco jiného.", "Dá se to číst jako přání, která si zaslouží zaznít nahlas."],
 ["Tradice to spojuje se souladem a s chutí něco krásného vytvořit.", "Čte se to jako týden pro hudbu, barvy a dobré jídlo s někým."],
 ["Čte se to jako překvapivá sympatie k něčemu, co ti dřív nic neříkalo.", "Dá se to číst jako krása, kterou je potřeba chvíli hledat."],
 ["Tradice to čte jako pozvánku víc naslouchat druhým.", "Dá se to číst jako rovnováha mezi tím, co dáváš, a tím, co si necháš dát."]],
"Mars": [
 ["Mars se spojuje s odvahou. Čte se to jako týden, kdy se lehčeji začíná.", "Tradice u toho mluví o síle, které prospěje jasný cíl."],
 ["Čte se to jako energie, která se teprve sbírá.", "Dá se to číst jako práce v zákulisí. Není vidět, ale počítá se."],
 ["Tradice v tom vidí chuť hýbat se a zkoušet věci společně.", "Čte se to jako dobrý čas dokončit něco, co dlouho čeká."],
 ["Čte se to jako netrpělivost. Pomáhá zpomalit o jeden nádech.", "Dá se to číst jako síla, která potřebuje pohyb víc než hádku."],
 ["Tradice to spojuje s odvahou, která nikoho nepřemáhá.", "Čte se to jako týden, kdy má práce rukama dobrý rytmus."],
 ["Čte se to jako úsilí nezvyklým směrem. Malé kroky stačí.", "Dá se to číst jako změna postupu, když starý přestal fungovat."],
 ["Tradice v tom vidí soupeře, od kterého se dá něco naučit.", "Čte se to jako chvíle pro férovou domluvu místo přetahování."]],
"Jupiter": [
 ["Jupiter se spojuje s růstem a velkorysostí. Čte se to jako chuť myslet ve velkém.", "Tradice u toho mluví o dobré náladě, která se ráda sdílí."],
 ["Čte se to jako růst, který zatím není vidět, podobně jako u semínka.", "Dá se to číst jako vděčnost za to, co už máš po ruce."],
 ["Tradice v tom vidí otevřené dveře a zvědavost.", "Čte se to jako dobrý čas na plány, zatím jen tužkou."],
 ["Čte se to jako sklon brát si toho moc najednou. Méně bývá víc.", "Dá se to číst jako velké sliby. Hezčí jsou malé a splněné."],
 ["Tradice to spojuje s důvěrou a širším rozhledem.", "Čte se to jako týden, kdy se dobře učí i učí druhé."],
 ["Čte se to jako příležitost, která vypadá jinak, než člověk čekal.", "Dá se to číst jako cesta oklikou, která stojí za to kvůli výhledu."],
 ["Tradice v tom vidí radost z úspěchu druhých.", "Čte se to jako chvíle přijmout pozvání a poděkovat."]],
"Saturn": [
 ["Saturn se spojuje s časem a trpělivostí. Čte se to jako týden na jednu věc, zato pořádně.", "Tradice u toho mluví o řádu, o který se dá opřít."],
 ["Čte se to jako tichá příprava, na kterou není potřeba spěchat.", "Dá se to číst jako staré věci, které si zaslouží místo, nebo rozloučení."],
 ["Tradice v tom vidí spolehlivost a pravidelný malý krok.", "Čte se to jako dobrá chvíle zeptat se někoho zkušenějšího."],
 ["Čte se to jako hranice, díky které je jasnější, co vlastně chceš.", "Dá se to číst jako trpělivost. Věci mají své tempo a nemusí být hned."],
 ["Tradice to spojuje s klidem, který přichází s cvikem.", "Čte se to jako týden, kdy je vidět dřívější práce."],
 ["Čte se to jako povinnost, kterou jde udělat jednodušeji.", "Dá se to číst jako otázka, co jde bez výčitek odložit."],
 ["Tradice v tom vidí dohodu, ve které je jasné, kdo co dělá.", "Čte se to jako úcta k času druhých i k vlastnímu."]]}
EN = {
"Slunce": [
 ["This is read as your time of year, a good moment to begin something of your own.", "Tradition speaks here of the wish to be a little more yourself."],
 ["In the old teaching, neighbouring signs do not see each other. It is read as a quieter week without hurry.", "It can be read as a time for tidying up and small unfinished things."],
 ["This distance is read as friendly. It is linked with the wish to get in touch with people around you.", "Tradition sees lightness in it, and small good ideas."],
 ["A quarter of the circle is read as a tension that gets you moving.", "It can be read as two wishes pulling in different directions. Choosing one is enough."],
 ["A third of the circle joins signs of the same element. It is read as a week when things come more easily.", "Tradition links it with enjoying what you already do well."],
 ["In the old teaching, signs this far apart do not see each other. It is read as an invitation to try something unusual.", "It can be read as small adjustments: move it, mend it, make it simpler."],
 ["Opposite signs are taken as a mirror. It is read as a moment to see yourself through other people's eyes.", "Your birthday was about half a year ago. It can be read as a moment to look back at what has changed."]],
"Merkur": [
 ["Mercury is linked with words. It is read as a week when writing and explaining go well.", "Tradition speaks of curiosity and quick ideas. They are worth writing down."],
 ["This is read as quiet thinking that does not need an audience yet.", "It can be read as searching for the right word. It comes when you stop pushing."],
 ["Tradition sees easy conversations and good questions in it.", "This is read as a good moment to learn something from someone close."],
 ["This is read as different opinions at one table. Listening first helps.", "It can be read as thoughts that wrestle. A walk settles them better than a debate."],
 ["Tradition links it with an understanding that needs only a few words.", "This is read as a good time for a book, a puzzle or a long talk."],
 ["This is read as a week for reading every message twice.", "It can be read as a point of view you have not thought of yet."],
 ["Tradition sees a talk between two sides, each holding a piece of the truth.", "This is read as an invitation to ask instead of guessing what others think."]],
"Venuše": [
 ["Venus is linked with beauty and affection. It is read as a week for small lovely things.", "Tradition speaks of kindness, towards yourself too."],
 ["This is read as quiet affection that needs no big words.", "It can be read as joy in ordinary things that are easy to overlook."],
 ["Tradition sees pleasant company in it, and an eye for beauty.", "This is read as a good moment to give someone a small joy."],
 ["This is read as a difference in taste, not in friendship. We need not like the same things.", "It can be read as wishes that deserve to be said out loud."],
 ["Tradition links it with harmony and the wish to make something beautiful.", "This is read as a week for music, colours and good food with someone."],
 ["This is read as a surprising liking for something that never spoke to you before.", "It can be read as a beauty that takes a while to find."],
 ["Tradition reads it as an invitation to listen more to others.", "It can be read as the balance between what you give and what you let others give you."]],
"Mars": [
 ["Mars is linked with courage. It is read as a week when starting comes more easily.", "Tradition speaks of a strength that does well with a clear goal."],
 ["This is read as energy that is still gathering.", "It can be read as work behind the scenes. It is not seen, but it counts."],
 ["Tradition sees the wish to move and to try things together.", "This is read as a good time to finish something that has waited long."],
 ["This is read as impatience. Slowing down by one breath helps.", "It can be read as a strength that needs movement more than an argument."],
 ["Tradition links it with a courage that overpowers no one.", "This is read as a week when work with your hands finds a good rhythm."],
 ["This is read as effort in a direction you are not used to. Small steps are enough.", "It can be read as changing the method when the old one has stopped working."],
 ["Tradition sees a rival you can learn something from.", "This is read as a moment for a fair agreement instead of a tug of war."]],
"Jupiter": [
 ["Jupiter is linked with growth and generosity. It is read as the wish to think bigger.", "Tradition speaks of a good mood that likes to be shared."],
 ["This is read as growth that cannot be seen yet, much like a seed.", "It can be read as gratitude for what is already at hand."],
 ["Tradition sees open doors and curiosity in it.", "This is read as a good time for plans, in pencil for now."],
 ["This is read as a habit of taking on too much at once. Less is often more.", "It can be read as big promises. Small ones that are kept are nicer."],
 ["Tradition links it with trust and a wider view.", "This is read as a week when learning and teaching both go well."],
 ["This is read as an opportunity that looks different from what you expected.", "It can be read as a detour that is worth it for the view."],
 ["Tradition sees joy in the success of others.", "This is read as a moment to accept an invitation and say thank you."]],
"Saturn": [
 ["Saturn is linked with time and patience. It is read as a week for one thing, done properly.", "Tradition speaks of an order you can lean on."],
 ["This is read as quiet preparation that needs no hurry.", "It can be read as old things that deserve a place, or a farewell."],
 ["Tradition sees reliability in it, and a small regular step.", "This is read as a good moment to ask someone more experienced."],
 ["This is read as a limit that helps you see more clearly what you want.", "It can be read as patience. Things have their own pace and need not happen at once."],
 ["Tradition links it with the calm that comes with practice.", "This is read as a week when earlier work begins to show."],
 ["This is read as a duty that can be done more simply.", "It can be read as a question of what can wait."],
 ["Tradition sees an agreement where it is clear who does what.", "This is read as respect for other people's time, and for your own."]]}
MESIC = {"cs": {
 "nov": ["Měsíc je kolem novu, noci jsou tmavé. Pro hledání hvězd je to nejlepší týden v měsíci.", "Blíží se nebo právě skončil nov. Slabší hvězdy jsou teď vidět nejlíp.", "Kolem novu Měsíc skoro nesvítí. Dopřej očím aspoň dvacet minut tmy.", "Kolem novu zkus najít hvězdu, kterou ještě neznáš."],
 "dorusta": ["Měsíc dorůstá a svítí hlavně večer. Hvězdy hledej co nejdál od něj.", "Měsíc je každý večer o kus větší. Podívej se na něj dvakrát v týdnu a uvidíš rozdíl.", "Dorůstající Měsíc zapadá během noci. Po jeho západu nebe ztmavne.", "Na hranici světla a stínu má dorůstající Měsíc nejhezčí krátery. Stačí dalekohled do ruky."],
 "uplnek": ["Měsíc je kolem úplňku a přesvítí slabší hvězdy. Drž se těch nejjasnějších.", "Kolem úplňku Měsíc vychází zhruba při západu Slunce. Stojí za to si počkat.", "Měsíc teď svítí tak, že venku vrháš stín. Zkus poznat souhvězdí jen podle dvou nejjasnějších hvězd.", "Úplněk je dobrá noc na Měsíc a horší na hvězdy. Ty počkají do příštího týdne."],
 "ubyva": ["Měsíc ubývá a vychází čím dál později. Večery budou tmavší.", "Na ubývající Měsíc si každou noc počkáš déle. Hvězdy mezitím mají víc tmy.", "Ubývající Měsíc uvidíš i ráno na denním nebi.", "Večerní nebe zase tmavne. Je dobrý čas vrátit se k rozkreslenému souhvězdí."]},
 "en": {
 "nov": ["The Moon is around new and the nights are dark. This is the best week of the month for finding stars.", "New Moon is near or has just passed. Fainter stars are easiest to see now.", "Around new Moon there is almost no moonlight. Give your eyes at least twenty minutes of darkness.", "Around new Moon, try to find a star you do not know yet."],
 "dorusta": ["The Moon is growing and shines mostly in the evening. Look for stars as far from it as you can.", "The Moon is a little bigger every evening. Look twice this week and you will see the difference.", "A growing Moon sets during the night. After that the sky turns darker.", "Craters look best along the line between light and shadow. Handheld binoculars are enough."],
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
