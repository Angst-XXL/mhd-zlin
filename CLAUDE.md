# MHD Zlín – předávací shrnutí (stav 20. 12. 2026)

**Jediná platná verze kódu je v tomto repozitáři na GitHubu (Angst-XXL/mhd-zlin, větev `main`).** Kopie jinde (např. projektové soubory) jsou neplatné a mohou být zastaralé.

**K čemu to je:** webová aplikace (PWA, jde přidat na plochu iPhonu) s mapou zastávek a vozů DSZO (trolejbusy i autobusy, Zlín + Otrokovice, 37 linek) a s odjezdy včetně živého zpoždění. Inspirace aplikací Catch. Používá se hlavně na iPhonu, dál na PC s Windows a MacBooku.

**Živý web:** https://angst-xxl.github.io/mhd-zlin/ – GitHub Pages z větve `main` (kořen) repa **Angst-XXL/mhd-zlin**. 
## Pravidla uživatele (platí vždy)
- **Nikdy nenasazovat** (merge do `main`) bez výslovného souhlasu – vždy se zeptat. Náhled = jen náhled na větvi `claude/…`, s variantami `?xx=a|b|c`, a čekat na volbu.
- Každá změna platí **pro trolejbusy i autobusy** a **pro mobil i PC** – nepřipomínat, rovnou tak dělat.
- S uživatelem si **tykat**, psát česky. Náhledy = srovnání obrázků před a po úpravě pro mobil i web, v obrázcích nápisy „Před úpravou“ a „Po úpravě“, ze skutečné aplikace; scénář musí ukazovat rozdíl.
- Žádné toasty (krátké zprávy), žádné animace přes `box-shadow`, vozy nikdy bokem mimo silnici, uživatel nikdy neběží (jen chůze 90 m/min + 2,5 min).

## Důležité soubory
- `index.html` – celá aplikace (HTML+CSS+JS, ruční dekodér GTFS-RT). Před commitem spustit `scripts/stamp.sh` (nová verze → stránka se sama obnoví).
- `sw.js` – offline (síť napřed, záloha v cache). `tt.json` – jízdní řády, `walk.json` – pěší síť, `base.json` – mapový podklad (Overture), `w/` – data pro iPhone widgety.
- `scripts/build_idzk.py`, `build_widget.py`, `walk.py`; `.github/workflows/update-timetable.yml` denně 4:30 UTC přegeneruje `tt.json` a `w/`.
- Mimo repo (projektové soubory Claude): `base_fetch.py`, `base.py` (generování podkladu), `navrhy/` a `nahledy/` (obrázky variant). Tamní `index.html` je starší – vždy pracovat z repa.
- Podrobná historie rozhodnutí je v paměti projektu Claude (`mhd-zlin-data.md`).

## Data
IDZK Data Hub (datahub.idzk.cz, CC BY 4.0, KOVED): GTFS denně, GTFS-RT polohy/zpoždění každých 20 s. DSZO = `route_id` s prefixem `mhd_zlin_otrokovice_`.

## Platná rozhodnutí (výběr, dnešní PR 30–49)
- **Ovládání:** lišta záložek Hledat · Oblíbené · V okolí · Linky · Tabule (mobil dole, PC svislá vlevo). Okénko zastávky (Uložit / Detail zastávky ›) zamyká mapu a lištu, na PC klik sbalí panel (#30), řádky spojů v okénku klikatelné (#31); okénko po najetí myší, kliknutí i ťuknutí ukazuje všechny spoje do 60 minut, každý na vlastním řádku podle času, nic se do řádku nepřidává. Rozbalení ovládání mapy (⋯) si na mobilu pamatuje každá záložka zvlášť; v Hledat se při vstupu vždy sbalí do ⋯ včetně tlačítka polohy, aby nepřekrývalo vyhledávací pole, ruční rozbalení se tam nepamatuje; na PC beze změny.
- **Jen živé vozy (#38):** na mapě jen vozy s GPS ≤ 10 min, poloha starší než 2 min bledne s oranžovým štítkem. Mezi GPS polohami vůz dál jede po trase podle JŘ posunutého o zpoždění, natočený po směru jízdy, nejvýš 12 m/s a 450 m od poslední polohy; nová GPS ho srovná, nikdy necouvá ani neskočí zpět, ani na výchozí zastávku; vůz na výchozí před odjezdem odhad dopředu neposílá. Spoj bez polohy = jen „Podle JŘ“.
- **Konečná / točna (#39):** bez zpoždění a stáří; točna „odjezd v HH:MM“ (po čase „čeká N min“), konečná „další spoj“.
- **Panel spoje, varianta A (#40, #43–45):** pevná hlavička, roluje jen seznam (první a konečná připnuté), mobil max 52 %. Zelený řádek = další zastávka, šedý řádek se štítkem „Podle JŘ“ = kde má vůz být podle JŘ; seznam se po nové GPS vrátí k vozu, dokud do něj člověk sám nesáhne; pak zůstane narolovaný, kde si ho nechal.
- **Zrychlení PC (#46–48):** jedno sdílené plátno, retina jen od DPR 1,75, pulzování jen transform/opacity, filtr zastávek jen změny.
- **Sjednocená tlačítka (#49):** jedno tlačítko Uložit (hvězdička, uložená = zlatý rámeček), v detailu na mobilu jen hvězdička; kulaté křížky 32 px, tlačítka 38 px, rohy 12 px.
- **Panely a hlavičky (20. 12.):** detail linky, zastávky, Moje odjezdy i spoj mají pevnou hlavičku, roluje jen obsah; výška mobilního panelu se zarovnává na celé řádky (`snapRows`), záložky V okolí/Oblíbené/Linky mají strop 58 % (Hledat a Tabule beze změny) a mapa se zarovnává podle konečné výšky panelu. Klepnutí na V okolí/Oblíbené vždy ukáže jejich zastávky na mapě i v panelu; z detailu klepnutí na stejnou záložku vrací panel a mapu, zavírá jen z domovské záložky. Panel bez animace výšky i vysunutí, konečná podoba hned, bez přeformátování řádků (`snapRows` bere skutečnou výšku prvku panelu, ne `sheetH` – jinak se Linky ze zavřeného panelu otevřely jen s Trolejbusy a Autobusy dorazily až po dalším překreslení); V okolí bez mezikroku (pěší síť se přednačítá při startu, panel rovnou v konečné výšce).
- **Detail linky a spoje (20. 12.):** detail linky jen hlavička a „Na trase teď“ se seznamem vozů, bez sekce Trasa; hlavička typ vozu zvlášť, zastávky trasy přes celou šířku, výchozí a konečná tučně, stejně v okénku linky. Trasa na mapě barvou linky s kontrastním okrajem a tečkami zastávek navrchu; „podle JŘ · bez polohy“ se neopakuje, když jsou tak všechny vozy. V detailu spoje předěl „⋮ další N zastávky“ se skrytými zastávkami, bez vyblednutí spodku; české skloňování „další 2–4“, „dalších 5+“.
- **Drobnosti (20. 12.):** odjezd za víc než hodinu ukazuje minuty místo duplicitního času; u chyby polohy zelené tlačítko „Zkusit znovu“; detail zastávky se zvoleným časem má pruh „Odjezdy … / Zpět na teď“; hledání při přesné shodě najde i linku; ikona tlačítka zpět (předchozí agenda) bíle všude včetně hvězdičky a štítku linky, z mapy zaměřovač, tvary beze změny; v detailu spoje svislý bílý/černý přepínač v mapě pod tlačítkem polohy (1× ikona linky / počet živých vozů linky / celkový počet vozů s ikonou trolejbusu), po otevření spoje vždy jen tento vůz, přepínač jen při sledování vozu, nepřekresluje se každou sekundu a je hned pod tlačítkem aktuální polohy ve sloupci ovládacích tlačítek se stejnou mezerou jako ostatní tlačítka (neukotvuje se k panelu) a na mobilu je celý nad panelem; klik/ťuknutí do mapy mimo vůz sledování ukončí a vůz úplně odznačí (zelený kruh jen při sledování, zmizí s přepínačem), klik na přepínač ne; po přepnutí na linku/vše se mapa oddálí na zobrazené vozy do volné části mapy nad panelem a sledování ji pak necentruje zpět na jeden vůz (centruje jen v režimu Jen tento vůz; vozy téže linky na stejném místě se posunou po trase za sebe, natočené přesně po směru jízdy a dál se pohybují s živou polohou, nikdy stranou mimo silnici ani jako statické obrázky, aby byly vidět všechny a počet v přepínači seděl s mapou) a zpět na jeden vůz se přiblíží do detailu; vodorovná osa zastávek vždy na celou šířku a její popisek se vejde celý a je zelený (u výchozí „odjezd za N min“, na konečné „další odjezd HH:MM“; zelený rámeček „Stojí na výchozí zastávce …“ čas odjezdu neopakuje, jen po čase odjezdu červené „měl odjet v …, čeká N min“); točna Kocanda: vůz stojí čelem k jihovýchodu, odjíždí doprava kolem točny a doleva přes kruhový objezd na Valachův žleb (linkám 6 a N se okruh točny doplňuje do trasy, natočení vozu podle vzdálenosti po trase); trasa i po kliku na spoj v okénku zastávky; panel spoje na mobilu strop 54 %, konečná výška zarovnaná na celé řádky se počítá hned při otevření a pak je pevná (panel po otevření neposkočí), mapa se nezarovnává na celou trasu; panel Oblíbených jen podle obsahu; zpět na záložku zarovná mapu podle výšky panelu.
- **Oblíbené po směrech (19. 12.):** každý směr (nástupiště) zastávky je samostatná oblíbená (`favPls`, `mhdzl-favpls`; staré `favPl` se převede). Okénko zastávky má přepínač směrů a Uložit ukládá jen vybraný směr; od z15 se ★/🚶 zastávky dělí na nástupiště; Oblíbené i V okolí mají řádek za každý směr; Tabule bere jen uložené směry.
- Dřív: offline info v okénku u štítku (#33), číslo linky vlevo v seznamech (#34), zpoždění = červený štítek ⏳, minuty a časy podle JŘ, stihnu/nestihnu jen do 10 min pěšky.

## Rozdělané / otevřené
- Mapové podklady (Mapbox / Mapy.cz) – náhledy v `navrhy/podklady-*.png`, uživatel zatím nerozhodl.
- `README.md` v repu je zastaralý (popisuje starý panel a filtry).

## Známé chyby a omezení
- IDZK RT chybí zhruba u poloviny vozů (např. celá linka 8) → jen „Podle JŘ“. GPS je stará 40–60 s, mění se ~1× za 30 s. Po dojetí vůz z dat zmizí.
- Vůz čekající na výchozí hlásí staré zpoždění (ošetřeno v `delayAt`).
- Pages občas nezveřejní commit → nový stamp + push.
- iOS: widgety otevírají Safari, ne aplikaci z plochy; aplikace z plochy hlásí polohu „prompt“ i po povolení (obejito).
- Ze session nejde otevřít github.io → testovat lokálně Playwrightem (`timezoneId: 'Europe/Prague'`, safe area přes sed na 34 px).
