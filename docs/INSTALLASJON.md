# Installasjon · Tears of the Kingdom v0.1.0

Bygg kontrollert med Tears of the Kingdom 1.4.3 for Nintendo Switch og filene fra TOTK Recomp 0.4.1 i et Linux-miljø på SteamOS. Selve spillet er ikke prøvekjørt med denne utgaven. Direkte installasjon på Switch, andre spillversjoner og egne tillegg er ikke testet. Filnavnets 142 er riktig for dette bygget. Modder for PC- og Xbox-knapper kan endre samme arkiv.

## Før du begynner

Bruk din egen lovlig anskaffede spillkopi. Du trenger Python 3.10 eller nyere og kommandolinjeprogrammet Zstandard (kommandoen `zstd`). Sjekk i terminalen med `python3 --version` og `zstd --version`. På SteamOS kan du bruke skrivebordsmodus og en terminal i et Linux-miljø som har tilgang til spillmappa. Bygget er testet i Distrobox på SteamOS. Windows og selve Steam Deck-maskinvaren er ikke verifisert.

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

## Oppdater eller fjern

Bygg hver ny versjon i en ny mappe med de uendrede originalene. Flytt gammel `Norsk` ut av mods-mappa mens spillet er lukket og kopier inn den nye. Behold den gamle til du har prøvd den nye. Slå av modden eller flytt den ut og start på nytt for å gå tilbake. La spillfiler og lagrede spill ligge urørt.

[Hjelp og konflikter](https://github.com/mortelil/totk-norsk/blob/main/docs/FEILSOKING.md)
