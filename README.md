# MHD Zlín

Webová aplikace s mapou zastávek a živými odjezdy trolejbusů a autobusů DSZO (Zlín, Otrokovice).

- Odjezdy seskupené podle linky a směru, náhled zastávky po najetí myší
- Živá zpoždění a polohy vozů (GTFS-RT, obnova každých 20 s)
- Filtr zastávek: v okolí / oblíbené / všechny, zastávky v okolí podle polohy
- Responzivní: panel vedle mapy na Macu, vytahovací panel na iPhonu; jde přidat na plochu

## Data

- Jízdní řády a živá data: [IDZK Data Hub](https://datahub.idzk.cz), KOVED, licence CC BY 4.0. `tt.json` se každý den přegeneruje GitHub Action (`scripts/build_idzk.py`).
- Mapový podklad: © přispěvatelé OpenStreetMap přes Overture Maps (`base.json`).
- Knihovna Leaflet 1.9.4 (BSD-2).
