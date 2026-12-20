# Tears of the Kingdom på bokmål · v0.1.0

Første testutgave med norsk dialog, menyer, kart og oppdrag. 44 129 av 47 800 tekstfelt er endret (92,32 %). 3 671 bruker originalen. Språkfeil og feil i tekstbredde eller knappevisning kan forekomme.

Bygg kontrollert med Tears of the Kingdom 1.4.3 for Nintendo Switch og filene fra TOTK Recomp 0.4.1 i et Linux-miljø på SteamOS. Selve spillet er ikke prøvekjørt med denne utgaven. Direkte installasjon på Switch, andre spillversjoner og egne tillegg er ikke testet. Filnavnets 142 er riktig for dette bygget. Modder for PC- og Xbox-knapper kan endre samme arkiv.

Last ned ZIP-fila nedenfor og kontroller den med SHA256SUMS.txt. Du trenger Python 3.10 eller nyere og kommandolinjeprogrammet Zstandard (kommandoen `zstd`).

Pakk ut `TOTK-Norsk-v0.1.0.zip`. Åpne en terminal i mappa med `patcher`. Kjør `python3 patcher/norsk.py "/sti/til/romfs"` med din egen sti. Kopier deretter `lokalt/Norsk` til modsmappa, aktiver Norsk og velg amerikansk engelsk (USen). Start spillet på nytt.

[Detaljert installasjon](https://github.com/mortelil/totk-norsk/blob/v0.1.0/docs/INSTALLASJON.md) · [Rapporter feil](https://github.com/mortelil/totk-norsk/issues/new/choose)
