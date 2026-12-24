"""Karty dvanácti znamení cs+en. Doplněk k dnešní kartě souhvězdí (kde ho najít, historie, mýtus už hra má)."""
import re
Z = "Ari Tau Gem Cnc Leo Vir Lib Sco Sgr Cap Aqr Psc".split()
ZNAM = ["21. 3.–19. 4.","20. 4.–20. 5.","21. 5.–20. 6.","21. 6.–22. 7.","23. 7.–22. 8.","23. 8.–22. 9.","23. 9.–22. 10.","23. 10.–21. 11.","22. 11.–21. 12.","22. 12.–19. 1.","20. 1.–18. 2.","19. 2.–20. 3."]
SOUH = ["20. 4.–14. 5.","15. 5.–21. 6.","22. 6.–21. 7.","22. 7.–11. 8.","12. 8.–17. 9.","18. 9.–31. 10.","1. 11.–23. 11.","24. 11.–30. 11.","19. 12.–20. 1.","21. 1.–16. 2.","17. 2.–12. 3.","13. 3.–19. 4."]
CS = [
("Beran","Podle tradice je Beran znamení ohně a vládne mu Mars. Otevírá zvěrokruh i jaro na severu, proto se spojuje s chutí začínat."),
("Býk","Podle tradice je Býk znamení země a vládne mu Venuše. Stojí uprostřed severního jara a spojuje se s růstem a stálostí."),
("Blíženci","Podle tradice jsou Blíženci znamení vzduchu a vládne jim Merkur. Spojují se se zvědavostí, řečí a se dvěma pohledy na jednu věc."),
("Rak","Podle tradice je Rak znamení vody a vládne mu Měsíc. Otevírá severní léto a spojuje se s domovem a s péčí o blízké."),
("Lev","Podle tradice je Lev znamení ohně a vládne mu Slunce. Stojí uprostřed severního léta a spojuje se s teplem, hrou a velkorysostí."),
("Panna","Podle tradice je Panna znamení země a vládne jí Merkur. Patří ke sklizni na severu, proto se spojuje s pečlivostí a citem pro detail."),
("Váhy","Podle tradice jsou Váhy znamení vzduchu a vládne jim Venuše. Začínají, když jsou den a noc skoro stejně dlouhé, proto se spojují s rovnováhou."),
("Štír","Podle tradice je Štír znamení vody a ve starém pojetí mu vládne Mars. Stojí uprostřed severního podzimu a spojuje se s hloubkou a vytrvalostí."),
("Střelec","Podle tradice je Střelec znamení ohně a vládne mu Jupiter. Spojuje se s cestami, dalekým cílem a dobrou náladou."),
("Kozoroh","Podle tradice je Kozoroh znamení země a vládne mu Saturn. Otevírá severní zimu a spojuje se s trpělivým stoupáním."),
("Vodnář","Podle tradice je Vodnář znamení vzduchu a ve starém pojetí mu vládne Saturn. Spojuje se s nápady, které slouží víc lidem."),
("Ryby","Podle tradice jsou Ryby znamení vody a ve starém pojetí jim vládne Jupiter. Zvěrokruh uzavírají a spojují se s představivostí.")]
EN = [
("Aries","By tradition, Aries is a fire sign ruled by Mars. It opens the zodiac and the northern spring, so it is linked with the joy of beginning."),
("Taurus","By tradition, Taurus is an earth sign ruled by Venus. It stands in the middle of the northern spring and is linked with growth and steadiness."),
("Gemini","By tradition, Gemini is an air sign ruled by Mercury. It is linked with curiosity, talk and seeing one thing from two sides."),
("Cancer","By tradition, Cancer is a water sign ruled by the Moon. It opens the northern summer and is linked with home and care for loved ones."),
("Leo","By tradition, Leo is a fire sign ruled by the Sun. It stands in the middle of the northern summer and is linked with warmth, play and generosity."),
("Virgo","By tradition, Virgo is an earth sign ruled by Mercury. It belongs to the northern harvest, so it is linked with care and an eye for detail."),
("Libra","By tradition, Libra is an air sign ruled by Venus. It begins when day and night are almost equal, so it is linked with balance."),
("Scorpio","By tradition, Scorpio is a water sign, ruled by Mars in the older teaching. It stands in the middle of the northern autumn and is linked with depth and endurance."),
("Sagittarius","By tradition, Sagittarius is a fire sign ruled by Jupiter. It is linked with journeys, distant goals and good spirits."),
("Capricorn","By tradition, Capricorn is an earth sign ruled by Saturn. It opens the northern winter and is linked with patient climbing."),
("Aquarius","By tradition, Aquarius is an air sign, ruled by Saturn in the older teaching. It is linked with ideas that serve many people."),
("Pisces","By tradition, Pisces is a water sign, ruled by Jupiter in the older teaching. It closes the zodiac and is linked with imagination.")]
ROZDIL = {"cs": "Slunce je ve znamení asi {znameni}, ve skutečném souhvězdí {souhvezdi}. Znamení a souhvězdí se za dva tisíce let rozešla.",
          "en": "The Sun is in the sign around {znameni}, but in the real constellation {souhvezdi}. Over two thousand years, signs and constellations have drifted apart."}
NEVI = {"cs": "Pokud máš narozeniny první nebo poslední den znamení, může ti patřit i to sousední. Záleží na roce.", "en": "If you were born on the first or last day of a sign, yours may be the neighbouring one. It depends on the year."}
OTAZKA = {"cs": {"nadpis": "Co tě na obloze láká?", "podnadpis": "Podle toho vyberu, co ti budu vyprávět. Kreslení je pro všechny stejné.", "hvezdy": "Hvězdy a vesmír", "znameni": "Znamení a horoskop", "oboji": "Obojí", "preskocit": "Chci jen kreslit", "pozdeji": "Změníš to kdykoli v profilu.",
   "vyber": "Které znamení je tvoje?", "neznam": "Neznám ho", "datum": "Kdy máš narozeniny?", "datum_proc": "Stačí den a měsíc. Podle nich najdu tvoje znamení a neuložím je.", "hrana": "Jsi na hranici dvou znamení. Které bereš za své?", "zadne": "Teď ne",
   "nadpis_tydne": "Tvůj týden podle tradice", "vysvetleni": "Horoskop vychází ze staré tradice, není to předpověď. Polohy planet jsou skutečné, věty k nim jsou napsané pro tuhle hru.", "vypnout": "Znamení a horoskop",
   "profil_nadpis": "Tvoje znamení", "profil_obloha": "Teď na obloze", "profil_karta": "Karta souhvězdí", "profil_zmenit": "Změnit znamení", "tyden_obloha": "Na skutečné obloze", "datum_den": "Den", "datum_mesic": "Měsíc"},
 "en": {"nadpis": "What draws you to the sky?", "podnadpis": "This decides which stories I tell you. Drawing is the same for everyone.", "hvezdy": "Stars and space", "znameni": "Signs and horoscope", "oboji": "Both", "preskocit": "I just want to draw", "pozdeji": "You can change this any time in your profile.",
   "vyber": "Which sign is yours?", "neznam": "I don't know it", "datum": "When is your birthday?", "datum_proc": "Day and month are enough. I use them to find your sign and do not save them.", "hrana": "You are on the border of two signs. Which one feels like yours?", "zadne": "Not now",
   "nadpis_tydne": "Your week by tradition", "vysvetleni": "The horoscope draws on an old tradition; it is not a forecast. The planet positions are real, and the lines about them were written for this game.", "vypnout": "Signs and horoscope",
   "profil_nadpis": "Your sign", "profil_obloha": "In the sky now", "profil_karta": "Constellation card", "profil_zmenit": "Change sign", "tyden_obloha": "In the real sky", "datum_den": "Day", "datum_mesic": "Month"}}

MES = "January February March April May June July August September October November December".split()
def en_datum(t): return " – ".join(f"{MES[int(m) - 1]} {d}" for d, m in re.findall(r"(\d+)\. (\d+)\.", t))
