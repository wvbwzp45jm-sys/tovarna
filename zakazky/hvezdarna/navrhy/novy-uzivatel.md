# Developer: „Začít jako nový uživatel“ (Vojta 23. 12. přes Minii)

Vojta: „Otevře app znovu jako pro nového uživatele, tedy vymaže současný setup, současný progres a všechny ty věci. Chci mít možnost to jako vývojář testovat, jako kdyby to byl nový uživatel.“

1. **Smazat všechno, co appka v telefonu drží:** postup, světlo, karty, album, profil, Moje noc, nastavení, jazyk, zhlédnuté nápovědy, naplánovaná upozornění, atrapy nákupů, vzkazy, statistiky, souhlasy, zálohu z převodu. Nejdřív soupis všech úložišť v kódu (hra, sdk, nativní vrstva, widget, cache). Pak appka sama začne od první obrazovky. Zápis běžící na pozadí nebo při zavírání nesmí starý stav vrátit.
2. **Jedno potvrzení**, které řekne, co zmizí.
3. **„Vrátit můj postup“** (návrh Minie): jedna záloha před smazáním. Nová hra o ní neví a nic z ní nečte. Druhé smazání nesmí potichu přepsat zálohu skutečné hry testovací hrou. Když by to práci výrazně zdrželo, nejdřív 1 a 2.
4. Povolení telefonu (poloha, oznámení) appka vrátit neumí, krátce u tlačítka.
5. V ostré verzi (MIRASKY_RELEASE=1) nedostupné jako celý Developer.

Hotové prvky Smaragdu. Test: stav po smazání = stav po čisté instalaci, úložiště po úložišti.
