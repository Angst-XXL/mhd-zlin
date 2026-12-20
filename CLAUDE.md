# MHD Zlín – předávací shrnutí (stav 20. 12. 2026)

**Jediná platná verze kódu je v tomto repozitáři na GitHubu (Angst-XXL/mhd-zlin, větev `main`).** Kopie jinde (např. projektové soubory) jsou neplatné a mohou být zastaralé.

**K čemu to je:** webová aplikace (PWA, jde přidat na plochu iPhonu) s mapou zastávek a vozů DSZO (trolejbusy i autobusy, Zlín + Otrokovice, 37 linek) a s odjezdy včetně živého zpoždění. Inspirace aplikací Catch. Používá se hlavně na iPhonu, dál na PC s Windows a MacBooku.

**Živý web:** https://angst-xxl.github.io/mhd-zlin/ – GitHub Pages z větve `main` (kořen) repa **Angst-XXL/mhd-zlin**. Poslední nasazená verze: PR #49 (8c073d0). Žádné otevřené PR.

## Pravidla uživatele (platí vždy)
- **Nikdy nenasazovat** (merge do `main`) bez výslovného souhlasu – vždy se zeptat. Náhled = jen náhled na větvi `claude/…`, s variantami `?xx=a|b|c`, a čekat na volbu.
- Každá změna platí **pro trolejbusy i autobusy** a **pro mobil i PC** – nepřipomínat, rovnou tak dělat.
- S uživatelem si **tykat**, psát česky. Náhledy = každá varianta vlastní obrázek s velkým nadpisem (DNES / A / B).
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
- **Ovládání:** lišta záložek Hledat · Oblíbené · V okolí · Linky · Tabule (mobil dole, PC svislá vlevo). Okénko zastávky (Uložit / Detail zastávky ›) zamyká mapu a lištu, na PC klik sbalí panel (#30), řádky spojů v okénku klikatelné (#31).
- **Jen živé vozy, bez simulace jízdy (#38):** na mapě jen vozy s GPS ≤ 10 min, poloha starší než 2 min bledne s oranžovým štítkem, plynulý 1s přejezd na novou polohu. Spoj bez polohy = jen „Podle JŘ“.
- **Konečná / točna (#39):** bez zpoždění a stáří; točna „odjezd v HH:MM“ (po čase „čeká N min“), konečná „další spoj“.
- **Panel spoje, varianta A (#40, #43–45):** pevná hlavička, roluje jen seznam (první a konečná připnuté), mobil max 52 %. Zelený řádek = další zastávka, šedý řádek se štítkem „Podle JŘ“ = kde má vůz být podle JŘ; seznam se po nové GPS vrátí k vozu.
- **Zrychlení PC (#46–48):** jedno sdílené plátno, retina jen od DPR 1,75, pulzování jen transform/opacity, filtr zastávek jen změny.
- **Sjednocená tlačítka (#49):** jedno tlačítko Uložit (hvězdička, uložená = zlatý rámeček), v detailu na mobilu jen hvězdička; kulaté křížky 32 px, tlačítka 38 px, rohy 12 px.
- **Pevná hlavička detailů (20. 12.):** detail linky, detail zastávky i Moje odjezdy mají pevnou hlavičku (zpět, název, filtry), roluje jen obsah pod ní (`.vfix` / `.vscroll` v `index.html`), stejně jako panel spoje. U detailu linky roluje celý seznam zastávek – připnutá první/konečná by při stropu panelu 44 % seznam smrskla na nulu (ověřeno Playwrightem mobil i desktop). Pozice rolování se při aktualizaci dat drží.
- **Detail linky bez sekce Trasa (20. 12.):** detail linky ukazuje jen hlavičku a „Na trase teď“ se seznamem vozů; seznam zastávek se objeví až v detailu spoje po klepnutí na vůz (tam zelená tečka mezi zastávkami podle GPS, šedý řádek „Podle JŘ“, pulzující kruh a sledování vozu na mapě). Hlavička: typ vozu (Trolejbus/Autobus) na vlastním řádku, zastávky trasy pod čarou přes celou šířku panelu, oddělené tečkou, výchozí a konečná tučně. Stejné zvýraznění i v okénku linky na webu. Mobil i PC.
- **Detail linky: mapa a panel (20. 12.):** zvýrazněná trasa má okraj podle tématu (světlý v tmavém, tmavý ve světlém) a tečky svých zastávek navrchu, aby byla vidět i černá linka N; barva trasy zůstává barvou linky. Zastávky trasy v hlavičce menší a těsnější, strop panelu detailu linky 58 %, aby se vozy vešly celé. „Podle JŘ · bez polohy“ se u vozů neopakuje, když jsou tak všechny. Mobil i PC.
- **Panel na celé řádky (20. 12.):** výška mobilního panelu detailu zastávky, Mojich odjezdů, detailu linky i panelu spoje se zaokrouhluje dolů na poslední celý řádek rolovatelného seznamu (`snapRows` v `pvTarget`), aby poslední viditelný řádek nebyl uříznutý u lišty záložek.
- **Detail spoje: předěl a čitelnost (20. 12.):** odstraněno vyblednutí spodku seznamu zastávek (čas zpoždění na posledním řádku byl napůl průhledný). Mezi připnutou první/konečnou a rolovatelný prostředek se ukazuje předěl „⋮ dalších N zastávek“ podle pozice rolování (`updGap`), aby připnutá konečná nevypadala jako následující zastávka. Mobil i PC.
- **České skloňování (20. 12.):** opraveno „další 2–4 zastávky/odjezdy“ místo „dalších“ v předělu detailu spoje i v rozbalovacím řádku odjezdů; tvar „dalších“ patří až od 5.
- **Panel záložek (20. 12.):** záložky V okolí, Oblíbené a Linky mají na mobilu strop panelu 58 % výšky, zarovnaný na celé řádky, obsah roluje uvnitř; Hledat a Tabule beze změny. Volná část mapy pro zarovnání se počítá z cílové výšky panelu, ne z animované pozice, takže zastávky nezůstanou za panelem.
- **Záložky a mapa (20. 12.):** klepnutí na V okolí nebo Oblíbené vždy zarovná mapu na zastávky záložky nad panelem, i když filtr už platil. Z detailu klepnutí na stejnou záložku vrací panel záložky a mapu; zavírá jen z domovské záložky. Mobil i PC.
- **Drobné chyby (20. 12.):** odjezd za víc než hodinu ukazuje vpravo minuty místo duplicitního času; u chyby polohy v záložce V okolí je zelené tlačítko „Zkusit znovu“; detail zastávky se zvoleným časem má zelený pruh „Odjezdy … / Zpět na teď“. Mobil i PC.
- **Hledání linek (20. 12.):** hledání při přesné shodě s názvem linky ukáže nahoře řádek linky (štítek, typ vozu, zastávky trasy), klepnutí otevře detail linky; pod tím zastávky jako dosud. Mobil i PC.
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
