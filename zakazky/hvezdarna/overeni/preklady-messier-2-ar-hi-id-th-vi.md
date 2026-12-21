# Kontrola překladů karet Messier 2: ar, hi, id, th, vi

Druhý model po překladatelce, 2026-12-21. Všech 110 karet v každém jazyce proti cs a en. Po opravách u všech pěti: 110 objektů, 3 neprázdné oddíly. Věta o poloze v M12 najdi beze změny. Nic necommitováno.

| Jazyk | Opravy | vysoká | střední | nízká |
|---|---|---|---|---|
| ar | 12 | 0 | 4 | 8 |
| hi | 9 | 0 | 3 | 6 |
| id | 14 | 0 | 3 | 11 |
| th | 17 | 1 | 11 | 5 |
| vi | 25 | 0 | 3 | 22 |
| celkem | 77 | 1 | 24 | 52 |

## Opravy

| jazyk | karta a pole | závažnost a problém | před | po |
|---|---|---|---|---|
| ar | M72 historie | střední: „první z pěti“ přeloženo jako „prvních pět kup“ | وكان أول خمسة عناقيد نجمية وجدها | وكان أول عنقود من خمسة عناقيد نجمية وجدها |
| ar | M91 historie | střední: „poslední z devíti“ přeloženo jako „posledních devět objektů“ | وكانت آخر تسعة أجرام، من M 84 إلى M 92، | وكانت آخر جرم من تسعة أجرام، من M 84 إلى M 92، |
| ar | M35 najdi | střední: „u nohou Kastora“ vyšlo jako „u nohou hlavy předního dvojčete“ (jméno hvězdy místo postavy) | عند قدمي رأس التوأم المقدم | عند قدمي التوأم كاستور |
| ar | M50 najdi | střední: severoseverovýchod vyšel nesrozumitelně jako „na sever a k severovýchodu“ | شمالًا وإلى الشمال الشرقي من الشعرى اليمانية | إلى شمال الشمال الشرقي من الشعرى اليمانية |
| ar | M39 najdi | nízká: východoseverovýchod vyšel jako „na východ a severovýchod“ | إلى الشرق والشمال الشرقي من | إلى شرق الشمال الشرقي من |
| ar | M79 najdi | nízká: „přes betu“ přeloženo jako „nad betou“ | وفوق بيتا؛ | ثم عبر بيتا؛ |
| ar | M21 najdi | nízká: nejednotné jméno M 20 (v kartě M20 „ترايفيد“) | السديم ثلاثي الفصوص M 20 | سديم ترايفيد M 20 |
| ar | M76 co_je | nízká: jméno M 27 jinak než v messier.json (سديم دمبل) | وسديم الدمبل، | وسديم دمبل، |
| ar | M29 najdi | nízká: „labutí krk“ jako البجعة, ale souhvězdí je ve hře الدجاجة (dítě nepozná, že jde o totéž) | عند أصل عنق البجعة | عند أصل عنق الدجاجة |
| ar | M17 co_je | nízká: neobratné „nepřesahuje asi milion let“ | لا يتجاوز عمره نحو مليون سنة | عمره نحو مليون سنة فقط |
| ar | M24 historie | nízká: vazba „zapsal ji velká mlhovina“ bez spojky | دوّنه مسييه عام 1764 سديمية كبيرة | دوّنه مسييه عام 1764 على أنه سديمية كبيرة |
| ar | M103 co_je | nízká: „ostrá hvězda“ jako حاد (u hvězdy nedává smysl) | من نجم واحد حاد | من نجم واحد واضح |
| hi | M8 historie | střední: věta vypadala, že Hodierna tvořil seznam „později, jako Messier“ (obrácená časová souslednost) | बाद में मेसियर की तरह उन्होंने भी | जैसा बाद में मेसियर ने किया, वैसे ही उन्होंने भी |
| hi | M61 co_je | střední: „तारा-विस्फोट“ čte dítě jako výbuch hvězd, ne jako starburst (překotný vznik hvězd) | इसलिए इसे तारा-विस्फोट आकाशगंगा कहते हैं | इसलिए इसे स्टारबर्स्ट आकाशगंगा कहते हैं, यानी तेज़ी से तारे बनाने वाली आकाशगंगा |
| hi | M108 historie | střední: „nikdy nedostala vlastní místo“ odporuje další větě o zařazení 1953 | पर इस आकाशगंगा को अपनी अलग जगह कभी नहीं मिली | पर मेसियर की सूची में इस आकाशगंगा को तब अलग जगह नहीं मिली |
| hi | M26 najdi | nízká: rod (डिग्री je ženského rodu) | आधा डिग्री आगे | आधी डिग्री आगे |
| hi | M30 co_je | nízká: „kolem galaxie“ (obecně) znělo jako kolem naší Galaxie | तारागुच्छ आकाशगंगा के चारों ओर | तारागुच्छ किसी आकाशगंगा के चारों ओर |
| hi | M33 co_je | nízká: neobratné „आधी बड़ी“ (napůl velká) | हमारी मिल्की वे से लगभग आधी बड़ी है | आकार में हमारी मिल्की वे की लगभग आधी है |
| hi | M66 co_je | nízká: „टेढ़ी-मेढ़ी“ = klikatá, ne nesouměrná | जिसकी भुजाएँ टेढ़ी-मेढ़ी हैं | जिसकी भुजाएँ एक जैसी नहीं हैं |
| hi | M71 co_je | nízká: „दबा हुआ“ = přitlačený, ne nahuštěný | मिल्की वे का दबा हुआ तारागुच्छ | मिल्की वे का घना तारागुच्छ |
| hi | M82 najdi | nízká: rod (डिग्री je ženského rodu) | आधा डिग्री की दूरी | आधी डिग्री की दूरी |
| id | M25 historie | střední: „his common telescope“ vyšlo jako „dalekohled obvykle“ | Teleskop biasanya hanya | Teleskop biasa miliknya hanya |
| id | M71 co_je | střední: „řídká“ (sparse) vyšlo jako „vzácná“ (jarang) | gugus bola yang jarang. | gugus bola yang renggang. |
| id | M61 co_je | střední: starburst jako „ledakan bintang“ (výbuch hvězd, mate vedle supernov); ověřit u mluvčího | galaksi ledakan bintang | galaksi dengan ledakan kelahiran bintang |
| id | M62 co_je | nízká: slapové síly: ustálený termín je „gaya pasang surut“ | yang gaya pasangnya mengubah | yang gaya pasang surutnya mengubah |
| id | M65 historie | nízká: jedna kometa z let 1773–1774 zněla jako dvě komety | Komet tahun 1773 dan 1774 pernah | Sebuah komet pada 1773 dan 1774 pernah |
| id | M20 najdi | nízká: jméno M 8 nesjednocené s messier.json | di utara Laguna M 8 | di utara Nebula Laguna M 8 |
| id | M87 co_je | nízká: zdvojené „kecepatan ... secepat“ | seperti lampu sorot dengan kecepatan hampir secepat cahaya | seperti lampu sorot, hampir secepat cahaya |
| id | M100 co_je | nízká: „teladan“ znamená mravní vzor, ne ukázkový objekt | Ini galaksi spiral teladan, sistem | Ini contoh indah galaksi spiral, sistem |
| id | M32 najdi | nízká: zorné pole: „medan teleskop“ není srozumitelné | satu medan teleskop | satu medan pandang teleskop |
| id | M35 najdi | nízká: zorné pole (totéž) | medan teleskop yang sama | medan pandang teleskop yang sama |
| id | M60 historie | nízká: zorné pole (totéž) | di medan teleskop | di medan pandang teleskop |
| id | M66 historie | nízká: zorné pole (totéž) | satu medan teleskop | satu medan pandang teleskop |
| id | M86 najdi | nízká: zorné pole (totéž) | di medan yang sama | di medan pandang yang sama |
| id | M109 najdi | nízká: zorné pole (totéž) | berbagi medan dengannya | berbagi medan pandang dengannya |
| th | M44 historie | vysoká: „mlhoviny Raka“ přeloženo jako เนบิวลาแห่งปู, což splývá s Krabí mlhovinou (เนบิวลาปู, M 1); jde o souhvězdí Raka | "เนบิวลาแห่งปู" | "เนบิวลาแห่งกลุ่มดาวปู" |
| th | M37 najdi | střední: „před holení“ vyznělo jako „na holeni“ (หน้าแข้ง = holeň) | กระจุกดาวอยู่หน้าแข้งซ้ายของสารถี | กระจุกดาวอยู่ด้านหน้าของแข้งซ้ายของสารถี |
| th | M53 co_je | střední: ztratil se údaj o neobvykle velkém počtu hvězd (znělo „mnohem mladší a jasnější, než by měly“) | เพราะมีดาวที่ดูอายุน้อยและสว่างกว่าที่ควรจะเป็นมากผิดปกติ | เพราะมีดาวจำนวนมากผิดปกติที่ดูอายุน้อยและสว่างกว่าที่ควรจะเป็น |
| th | M4 najdi | střední: „kousek na západ“ přeloženo jako „přesně na západ“ (พอดี) | อยู่ทางตะวันตกของแอนทาเรสพอดี | อยู่ทางตะวันตกของแอนทาเรสเพียงเล็กน้อย |
| th | M20 najdi | střední: „kousek severně“ přeloženo jako „přesně severně“ (พอดี) | ทางเหนือของเนบิวลาทะเลสาบ M 8 พอดี | ทางเหนือของเนบิวลาทะเลสาบ M 8 เพียงเล็กน้อย |
| th | M40 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | และกระบวยใหญ่ในนั้น | และกลุ่มดาวจระเข้ (กระบวยใหญ่) ในนั้น |
| th | M51 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | ให้หากระบวยใหญ่และ | ให้หากลุ่มดาวจระเข้ (กระบวยใหญ่) และ |
| th | M63 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | ใต้ด้ามของกระบวยใหญ่มี | ใต้ด้ามของกลุ่มดาวจระเข้ (กระบวยใหญ่) มี |
| th | M97 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | ให้หากระบวยใหญ่ | ให้หากลุ่มดาวจระเข้ (กระบวยใหญ่) |
| th | M101 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | ให้หากระบวยใหญ่ | ให้หากลุ่มดาวจระเข้ (กระบวยใหญ่) |
| th | M108 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | ให้หากระบวยใหญ่ | ให้หากลุ่มดาวจระเข้ (กระบวยใหญ่) |
| th | M109 najdi | střední: Velký vůz se ve hře jmenuje กลุ่มดาวจระเข้ (asterismus i nápověda hledání); กระบวยใหญ่ ponecháno v závorce kvůli oji a misce | ให้หากระบวยใหญ่และ | ให้หากลุ่มดาวจระเข้ (กระบวยใหญ่) และ |
| th | M32 najdi | nízká: „kousek pod ní“ přeloženo jako „přesně pod ní“ | อยู่ใต้มันพอดี | อยู่ใต้มันลงมาเล็กน้อย |
| th | M32 najdi | nízká: „zorné pole s M 31“ znělo jako „stejný přístroj jako M 31“ | และอยู่ในขอบเขตภาพของกล้องเดียวกับ M 31 ได้ | และอยู่ในขอบเขตภาพเดียวกับ M 31 ในกล้องโทรทรรศน์ได้ |
| th | M40 historie | nízká: nepřirozené „ve starší knize, o které četl“ | ที่เขาเคยอ่านในหนังสือเก่ากว่า | ที่เขาเคยอ่านพบในหนังสือที่เก่ากว่า |
| th | M55 historie | nízká: อากาศหนา zní dítěti nejasně (hustý vzduch) | ที่ซึ่งอากาศหนา ความชื้น | ที่ซึ่งชั้นอากาศที่หนา ความชื้น |
| th | M68 co_je | nízká: „tisíckrát širší“ šlo číst jako „širší než tisíckrát“ | ขณะที่จานของทางช้างเผือกกว้างกว่าหนึ่งพันเท่า | ขณะที่จานของทางช้างเผือกกว้างกว่ามันถึงหนึ่งพันเท่า |
| vi | M1 co_je | nízká: nejasná vazba: čte se jako „zvaná rychle rotující pulsar“ | một sao neutron gọi là sao xung quay rất nhanh | một sao neutron, tức sao xung, quay rất nhanh |
| vi | M3 co_je | nízká: „víc než kterákoli známá hvězdokupa“ zahrnovalo i ji samu (chybí „jiná“) | hơn mọi cụm sao đã biết | hơn mọi cụm sao khác đã biết |
| vi | M12 historie | nízká: astronomický termín: magnituda je „cấp sao“ | ngôi sao mờ cấp chín ngay bên cạnh | ngôi sao mờ có cấp sao 9 ngay bên cạnh |
| vi | M27 co_je | nízká: nepřirozené „nút“ (uzel) pro chuchvalce plynu | Khí của nó tạo thành các nút, mỗi nút lớn gấp | Khí của nó tụ thành các búi, mỗi búi lớn gấp |
| vi | M57 co_je | nízká: nepřirozené „nút“ pro tmavé chuchvalce | có những nút tối trông như | có những búi tối trông như |
| vi | M32 najdi | nízká: kalk „vừa trong“ (vejde se do pole) | và vừa trong cùng trường nhìn của kính với M 31 | và lọt vào cùng một trường nhìn của kính với M 31 |
| vi | M65 najdi | nízká: kalk „vừa trong“ | Trong kính nhỏ, chúng vừa trong một trường nhìn. | Trong kính nhỏ, cả hai lọt vào cùng một trường nhìn. |
| vi | M66 historie | nízká: kalk „vừa trong“ | cả hai vừa trong một trường nhìn của kính | cả hai lọt vào cùng một trường nhìn của kính |
| vi | M34 historie | nízká: „đám sao nhỏ“ lze číst jako malá skupina místo hromada drobných hvězd | gọi nó là một đám sao nhỏ. | gọi nó là một đám sao li ti. |
| vi | M50 historie | nízká: totéž: hromádka malých hvězd | là một đám sao nhỏ, ngôi sáng hơn | là một đám sao li ti, ngôi sáng hơn |
| vi | M93 historie | nízká: totéž: hromádka malých hvězd | là một đám sao nhỏ không có tinh vân | là một đám sao li ti không có tinh vân |
| vi | M41 historie | střední: vadná věta „có mặt trong danh mục … là“; „cụm sao nhỏ“ = malá hvězdokupa místo shluk malých hvězd | nó có mặt trong danh mục của Messier là một cụm sao nhỏ. | danh mục của Messier đã ghi nó là một cụm gồm những ngôi sao nhỏ. |
| vi | M53 historie | nízká: kostrbatá, gramaticky vadná vazba „đo vị trí … so trực tiếp với nó“ | Messier đo vị trí một sao chổi so trực tiếp với nó. | Messier đã so trực tiếp vị trí của một sao chổi với nó. |
| vi | M55 historie | nízká: nepřirozené „tìm nó vô ích“ | Messier tìm nó vô ích vào tháng 7 năm 1764 | Vào tháng 7 năm 1764, Messier tìm nó mà không thấy, |
| vi | M58 co_je | nízká: gramatika: „được nhận ra hình xoắn ốc“ | được nhận ra hình xoắn ốc | được nhận ra là có hình xoắn ốc |
| vi | M59 historie | nízká: kalk „theo dõi cùng sao chổi ấy“ | Messier theo dõi cùng sao chổi ấy và đã thêm | Messier cũng theo dõi sao chổi ấy và đã thêm |
| vi | M61 najdi | nízká: nejednotné jméno: „Trinh Nữ“ místo souhvězdí Xử Nữ | giữa hai vai của Trinh Nữ | giữa hai vai của Xử Nữ |
| vi | M62 historie | nízká: gramatika: „giữa“ použito jako podstatné jméno | có giữa sáng trong quầng mờ | có phần giữa sáng trong quầng mờ |
| vi | M110 najdi | nízká: totéž | hình bầu dục có giữa sáng hơn | hình bầu dục có phần giữa sáng hơn |
| vi | M72 historie | střední: dvojsmysl: „trong năm cụm sao“ se čte jako „první v tom roce“ | cụm đầu tiên trong năm cụm sao mà | cụm đầu tiên trong số 5 cụm sao mà |
| vi | M75 historie | nízká: význam: „Měsíc svítil“, ne „právě vycházel“ | nhưng Mặt Trăng đang mọc nên | nhưng lúc đó trăng đang sáng trên trời nên |
| vi | M76 co_je | nízká: jména mlhovin bez „Tinh vân“ se čtou jako obyčejný prsten a činka | Giống như Chiếc Nhẫn và Quả Tạ, | Giống như Tinh vân Chiếc Nhẫn và Tinh vân Quả Tạ, |
| vi | M78 historie | nízká: „vlevo od Orionu“ místo na jeho levém boku | ở bên trái Lạp Hộ | ở hông trái của Lạp Hộ |
| vi | M79 co_je | střední: dvojsmyslné „nó“: není jasné, že trpasličí galaxii trhá Mléčná dráha | đã giật nó từ một thiên hà lùn trong chòm Đại Khuyển mà có lẽ nay nó đang xé nát và nuốt dần | đã giật nó khỏi một thiên hà lùn trong chòm Đại Khuyển, thiên hà mà có lẽ nay Ngân Hà đang xé nát và nuốt dần |
| vi | M109 najdi | nízká: vypadlo „od ní“ (od Fekdy) | M 109 nằm ngay phía đông nam và | M 109 nằm ngay phía đông nam của sao này và |

## Pro rodilé mluvčí

### ar

- M10, M30: "blue stragglers" jako النجوم الزرقاء الشاردة. Význam sedí; ověřit, zda je to v arabské astronomii obvyklý termín (jiné varianty: المتأخرات الزرقاء, النجوم الزرقاء المتخلفة).
- M94 najdi: "Cor Caroli" je latinkou a bez vysvětlení (český zdroj má navíc „Srdce Karlovo“, anglický ne). Zvážit كور كارولي (قلب شارل) nebo arabské jméno hvězdy.
- M13 najdi, M86 najdi, M105 najdi: "نجمين أخفت", "مجرات أخفت", "مجرتين أخفت" bez من; zvážit أقل سطوعًا.
- M41 historie: "وهو في فهرس مسييه عنقودًا" je gramaticky možné, ale pro dítě toporné.
- M61 co_je: "مجرة انفجار نجمي" je správný termín; ověřit srozumitelnost pro 10 let.
- M51 historie: "غلافاهما الجويان" pro „atmosféry“ mlhovin (v uvozovkách) zní pozemsky; zvážit هالتاهما.

### hi

- M10, M30 co_je: „नीले भटके तारे“ (doslova modré zatoulané hvězdy) pro blue stragglers. Zvážit „नीले पिछड़े तारे“ nebo „ब्लू स्ट्रैगलर“; v obou kartách stejně.
- M59, M60, M67: Koehler jako „कोलर“ může znít jako „kolar“; zvážit „कोहलर“.
- M57 historie: Darquier jako „दार्कियर“; francouzské výslovnosti je blíž „दार्किए“.
- M36, M37, M38: jsou tu vedle sebe „ब्रह्मा तारामंडल“ (jméno ze hry) a „सारथी“ (Vozka). Pochopí dítě, že je to totéž? Případně „ब्रह्मा (सारथी)“.
- M42, M43, M78: vedle sebe „शिकारी (ओरायन)“ a „ओरियन नेबुला“ (jméno z dat), dva přepisy Orionu.
- M40, M51, M63, M97, M101, M108, M109: „बिग डिपर“ (shodně se souhvězdnými kartami hry); ověřit, že je dětem srozumitelné vedle „सप्तर्षि“.
- M84, M97: „दूरबीन लाओ“ (přines dalekohled) za „Bring a telescope“; možná přirozenější „दूरबीन साथ लो“.
- M25 co_je: dvojí „के बीच“ v jedné větě („जिसके बीच में तारा-धूल के बीच“).

### id

- M10, M30: „pengelana biru“ (blue stragglers) zní jako „modrý poutník“; ověřit ustálený termín (možná „pengembara biru“ nebo „blue straggler“). Význam karty vysvětlují, neměněno.
- M61: ověřit „galaksi dengan ledakan kelahiran bintang“ proti „galaksi starburst“.
- „Biduk Besar“ (M40, M51, M63, M97, M101, M108, M109) se liší od popisku asterismu ve hře „Bintang biduk“; sjednotit jedním směrem.
- M103: „satu bintang tajam“ (sharp star) zní nezvykle; možná „satu bintang yang tampak jelas“.
- M29: „Gugus ini kurang sedikit dari 2 derajat di selatannya“ (totéž M68); posoudit plynulost.
- M62: „lubang hitam bermassa bintang“; posoudit, zda desetileté dítě pochopí.

### th

- M10, M30: "blue stragglers" je ดาวแปลกพวกสีน้ำเงิน. Ponecháno (myslím, že jde o používaný odborný termín, neověřeno ve zdroji); ověřit, že dítěti nezní jen jako "divné modré hvězdy".
- M61: "starburst galaxy" je ดาราจักรดาวกระจาย. Ověřit, zda nepůsobí jako "rozházené hvězdy"; případně ดาราจักรชนิดดาวกระจาย nebo krátké vysvětlení.
- M35, M82, M102, M108: přezdívky กระจุกดาวหัวเข็มขัดรองเท้า, ดาราจักรซิการ์, ดาราจักรกระสวย, ดาราจักรกระดานโต้คลื่น jsou významově správné; ověřit přirozenost (กระสวย dítě může číst jako raketoplán).
- Přepisy jmen เคอเลอร์ (Koehler), ดาร์กีเย (Darquier), ดังโกส a อังโกเซียด (d'Angos, angosiáda), ฟอน ซัค (von Zach), กิงเกอริช (Gingerich), เมแช็ง (Méchain) vypadají v pořádku; výslovnost potvrdit.
- M93: titul เชอวาลีเย pro dítě neznámý; zvážit อัศวิน.
- "Zorné pole" je napříč kartami ขอบเขตภาพ; ověřit, zda není srozumitelnější ช่องมองภาพ nebo ลานสายตา.
- M12 historie: ดาวจางโชติมาตรเก้า (M12 najdi neměněno).
- M36, M78, M108 najdi: "těsně pod/nad" je ใต้/เหนือ ... พอดี; ověřit, že nezní jako "přesně".
- M29 historie: เดคลิเนชัน je pro dítě těžké slovo (je i ve zdroji).
- M98 historie: มันจะสว่างขึ้นเมื่อเข้าใกล้ใจกลาง může znít, že se jasní, když se něco přibližuje ke středu.

### vi

- M10, M30: „sao lang thang xanh“ pro blue stragglers – ověřit, zda nezní lépe jiný zavedený termín a zda dítě pochopí.
- M61: „thiên hà bùng phát sao“ (starburst) vs. „thiên hà bùng nổ sao“.
- M35, M82, M102, M108: přezdívky „Cụm sao Khóa Giày“ (může se číst jako „zamykání bot“), „Thiên hà Điếu Xì Gà“, „Thiên hà Con Thoi“, „Thiên hà Ván Lướt Sóng“.
- M85, M86, M90: „thiên hà hình hạt đậu“ (lentikulární) vs. „thiên hà dạng thấu kính“.
- M86, M96, M98: „ngang hàng với“ ve smyslu stejné výšky (jinde „ngang tầm“, „cùng độ cao“).
- M26: „sau sao 2 Aquilae khoảng nửa độ“ – zda je jasné, na kterou stranu.
- M36, M39, M50: „vệt (sao) bắn tóe“ pro splash of stars.
- M34, M39, M49, M69, M81 aj.: délky dalekohledů ve „foot“ – zda dítě rozumí.
- M20: v textu „Trifid“, v názvu objektu „Tinh vân Chẻ Ba“ – zvážit „Tên Trifid (Chẻ Ba)“.
- M12 najdi: neměněno (řeší zadavatelka).

## Návrhy pro hra/texty (neupraveno)

### ar

- k_co_je: "ما هذا" (nadpis „Co to je“) -> "ما هو؟" (sedí ke všem objektům i rodům lépe než ukazovací "هذا"; aspoň doplnit otazník).
- cele_nebe_slib: význam odpovídá českému slibu; volitelně přirozeněji "السماوات الخمس المدفوعة كلها في هذا العرض. السماوات اللاحقة غير مشمولة في السعر."
- ms_typ_oblak: "سحابة نجمية" v pořádku, beze změny.

### hi

- cele_nebe_slib, k_co_je, ms_typ_oblak: v pořádku, beze změny (slib odpovídá českému).
- Mimo hra/texty, jen k prověření: ve vygenerovaných datech (data/vystup/mirasky-data.json) je Štír jako „वॄश्चिक तारामंडल“ (znak ॄ), karty mají správně „वृश्चिक“.

### id

- cele_nebe_slib, k_co_je, ms_typ_oblak: význam sedí, beze změny.
- Volitelně k_co_je „Apa ini“ je v pořádku i jako nadpis oddílu co_je.

### th

- th.json: klíče cele_nebe_slib, k_co_je a ms_typ_oblak jsou v pořádku, návrh na změnu není. cele_nebe_slib odpovídá českému slibu (5 placených obloh z této nabídky, pozdější v ceně nejsou).

### vi

- cele_nebe_slib: nyní „Cả 5 bầu trời trả phí trong danh mục này. Các bầu trời ra mắt sau không nằm trong giá.“ „danh mục“ znamená katalog/seznam (v kartách Messierův katalog), ne nabídku. Návrh: „Cả 5 bầu trời trả phí trong gói này. Những bầu trời ra mắt sau không bao gồm trong giá.“
- k_co_je („Đây là gì“) a ms_typ_oblak („đám mây sao“): v pořádku.

## Mimo překlady (jen k prověření)

- karty.json M63 najdi: angličtina nemá „Na jaře najdi Velký vůz“, které český text má.
- karty.json M38 najdi: angličtina má navíc „In winter, find Auriga“.
- data/vystup/mirasky-data.json: hindský název Štíra je „वॄश्चिक तारामंडल“ (znak ॄ), správně „वृश्चिक“.
