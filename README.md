# MHD Zlín

Webová aplikace s mapou zastávek, živými vozy a odjezdy trolejbusů a autobusů DSZO (Zlín a Otrokovice, 37 linek) včetně zpoždění. Funguje na iPhonu (jde přidat na plochu jako aplikace), na PC i na Macu.

**Živý web:** https://angst-xxl.github.io/mhd-zlin/

## Co umí

- **Lišta záložek** Hledat · Oblíbené · V okolí · Linky · Tabule (na mobilu dole, na PC svisle vlevo).
- **Okénko zastávky** s nejbližšími spoji, tlačítkem Uložit (hvězdička) a odkazem na detail zastávky. Řádky spojů jdou rozkliknout.
- **Odjezdy** s číslem linky vlevo, minutami a časy podle jízdního řádu a červeným štítkem se zpožděním. U blízkých zastávek ukazuje, jestli spoj stihneš pěšky (chůze 90 m/min + 2,5 min, jen do 10 min chůze).
- **Živé vozy na mapě:** jen vozy s polohou GPS starou nejvýš 10 min, poloha starší než 2 min bledne a má oranžový štítek, vůz plynule přejede na novou polohu. Spoj bez polohy je označený „Podle JŘ“.
- **Panel spoje:** pevná hlavička, roluje jen seznam zastávek (první a konečná zůstávají vidět). Zelený řádek je další zastávka, šedý řádek „Podle JŘ“ ukazuje, kde má vůz být podle jízdního řádu.
- **Konečná a točna:** bez zpoždění; na točně „odjezd v HH:MM“, na konečné „další spoj“.
- **Offline režim:** po souhlasu si aplikace uloží data (asi 3 MB) a funguje i bez signálu. Stav ukazuje štítek Živě / Offline / Bez signálu.
- **Widgety pro iPhone** z předpočítaných dat ve složce `w/`.
- Světlé i tmavé téma, aplikace se po nasazení nové verze sama obnoví.

## Soubory

| Soubor | K čemu |
|---|---|
| `index.html` | celá aplikace (HTML, CSS, JS, vlastní dekodér GTFS-RT) |
| `sw.js` | offline režim (síť napřed, záloha v cache) |
| `tt.json` | jízdní řády DSZO |
| `walk.json` | pěší síť pro výpočet chůze |
| `base.json` | mapový podklad |
| `w/` | data pro widgety (seznam zastávek a odjezdy na 3 dny) |
| `scripts/build_idzk.py` | GTFS z IDZK → `tt.json` |
| `scripts/build_widget.py` | `tt.json` → `w/` |
| `scripts/walk.py` | pěší síť → `walk.json` |
| `scripts/stamp.sh` | nové číslo verze v `index.html`, spouštět před každým commitem |

GitHub Action `.github/workflows/update-timetable.yml` každý den ve 4:30 UTC přegeneruje `tt.json` a `w/`.

## Nasazení

Web běží na GitHub Pages z větve `main` (kořen repozitáře). Změny se dělají na vlastní větvi a do `main` jdou přes pull request.

## Data a licence

- Jízdní řády a živá data (polohy a zpoždění každých 20 s): [IDZK Data Hub](https://datahub.idzk.cz), KOVED, licence CC BY 4.0. Linky DSZO mají `route_id` s prefixem `mhd_zlin_otrokovice_`.
- Mapový podklad a pěší síť: © přispěvatelé OpenStreetMap přes Overture Maps.
- Knihovna Leaflet 1.9.4 (BSD-2).

## Známá omezení

- Živá poloha chybí zhruba u poloviny vozů (např. celá linka 8), ty jsou jen „Podle JŘ“. Poloha GPS je stará 40 až 60 s a mění se asi jednou za 30 s.
- Widgety na iPhonu otevírají Safari, ne aplikaci z plochy.
