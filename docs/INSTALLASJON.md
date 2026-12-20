# Installer norsk i The Legend of Zelda: Tears of the Kingdom

Bruk TOTK Recomp · Switch 1.4.3. Tallet 142 i filnavnet er riktig. Andre knappeoppsett kan endre samme arkiv.

## Før du begynner

Bruk din egen lovlig anskaffede spillkopi. Du trenger Python 3.10 eller nyere og kommandolinjeprogrammet Zstandard (kommandoen `zstd`). Sjekk i terminalen med `python3 --version` og `zstd --version`. På SteamOS kan du bruke skrivebordsmodus og en terminal i et Linux-miljø som har tilgang til spillmappa.

## Lag modden

1. Lukk spillet. Last ned `TOTK-Norsk-v0.1.0.zip` og `SHA256SUMS.txt` fra https://github.com/mortelil/totk-norsk/releases/latest. Velg den navngitte ZIP-fila under utgivelsen.
2. Åpne en terminal i nedlastingsmappa og kjør `sha256sum -c SHA256SUMS.txt`. Fortsett bare ved godkjent kontroll.
3. Pakk ut ZIP-fila i en ny, skrivbar mappe. Åpne mappa med `LESMEG.txt` i terminalen.
4. Finn spillets `romfs`-mappe. Velg mappa med `romfs.bin` og `index.json`. Verktøyet leser bare ressursene `Mals/USen.Product.142.sarc.zs` og `Pack/ZsDic.pack.zs` fra spillarkivet. Utpakkede filer med disse to relative stiene kan også brukes. Ikke bruk PC- eller Xbox-variantene fra andre modder.
5. Bytt ut eksempelstien i kommandoen under med stien til denne mappa. Behold anførselstegnene.

```sh
python3 patcher/norsk.py "/sti/til/romfs"
```

6. Vent til terminalen viser «Ferdig». Originalene blir bare lest. Kopier hele mappa `Norsk` fra `lokalt` til kjøremiljøets mods-mappe. I oppsettet som ble undersøkt, ligger `mods` i samme mappe som programmet `totk`.
7. Sjekk at du nå har `mods/Norsk/romfs/Mals/USen.Product.142.sarc.zs`. Unngå dobbelt mappenavn. Aktiver Norsk i modmenyen, velg amerikansk engelsk og start på nytt.
8. Åpne utstyrsmenyen og les en gjenstandsbeskrivelse. Se etter norsk tekst og riktige bokstaver. Ved problemer, slå av andre tekstmodder og prøv igjen.

## Yuzu på PC

Bruk samme Switch-versjon og uendrede spillfiler som beskrevet ovenfor. Følg trinn 3–5 for å lage språkpakken. Når verktøyet viser «Ferdig», høyreklikker du på spillet i Yuzu og velger **Open Mod Data Location**. Kopier hele mappa `Norsk` fra `lokalt` dit. Sjekk at stien under denne mappa er `Norsk/romfs/Mals/USen.Product.142.sarc.zs`. Aktiver Norsk under spillets tillegg og velg amerikansk engelsk. Start spillet på nytt.

## Fjern oversettelsen

Lukk spillet og flytt `Norsk` ut av modmappa. Start spillet på nytt.

[Hjelp og konflikter](https://github.com/mortelil/totk-norsk/blob/main/docs/FEILSOKING.md)
