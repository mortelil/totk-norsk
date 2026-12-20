# 🇳🇴 The Legend of Zelda: Tears of the Kingdom – Norsk oversettelse

**[Last ned siste utgave](https://github.com/mortelil/totk-norsk/releases/latest)** · [Installasjon](docs/INSTALLASJON.md) · [Meld en feil](https://github.com/mortelil/totk-norsk/issues/new/choose)

**v0.1.0 · Bokmål · Testutgave**

Spill med norsk dialog, oppdragslogg, menyer, kartnavn, tips og gjenstandsbeskrivelser. Zonai-innretninger, oppskrifter og evner følger ordlista. Sammensatt utstyr vises med «+» mellom delene. Tale og kjøremiljøets egne innstillinger er uendret.

## Hvor langt har vi kommet?

44 129 av 47 800 tekstfelt er endret (92,32 %). 3 671 bruker originalen. Språkvasken har omfattet 35 008 dialogfelt, inkludert svar og utrop. Det kan fortsatt finnes feil og engelske uttrykk. [Se tall per kategori og hvordan de er beregnet](docs/STATUS.md).

Bygg kontrollert med Tears of the Kingdom 1.4.3 for Nintendo Switch og filene fra TOTK Recomp 0.4.1 i et Linux-miljø på SteamOS. Selve spillet er ikke prøvekjørt med denne utgaven. Direkte installasjon på Switch, andre spillversjoner og egne tillegg er ikke testet. Filnavnets 142 er riktig for dette bygget. Modder for PC- og Xbox-knapper kan endre samme arkiv.

## Kom i gang

Du trenger din egen spillkopi, Python 3.10 eller nyere og kommandolinjeprogrammet Zstandard (kommandoen `zstd`). Nedlastingen inneholder norsk tekst og en lokal patcher. **Ikke pakk ZIP-fila direkte ut i mods.**

Pakk ut `TOTK-Norsk-v0.1.0.zip`. Åpne en terminal i mappa med `patcher`. Kjør `python3 patcher/norsk.py "/sti/til/romfs"` med din egen sti. Kopier deretter `lokalt/Norsk` til modsmappa, aktiver Norsk og velg amerikansk engelsk (USen). Start spillet på nytt.

Sjekk særlig linjeskift, knappeikoner og navn som spillet setter sammen. [Se feilsøking](docs/FEILSOKING.md) hvis du får engelsk tekst.

## Bli med

Du kan [foreslå en rettelse](CONTRIBUTING.md) i nettleseren. Se [språkstandard](TRANSLATION_GUIDE.md), [ordliste](docs/ORDLISTE.md), [terminologirapport](docs/TERMINOLOGI.md), [bygging](docs/BYGGING.md) og [endringslogg](CHANGELOG.md).

Prosjekt ved mortelil. Oversettelsen er utarbeidet med maskinoversettelse og KI-assistert språkvask. Takk til alle som tester og foreslår bedre formuleringer.

Uoffisielt fanprosjekt uten tilknytning til Nintendo. [Rettigheter og avhengigheter](RIGHTS.md).

Også på bokmål · [The Legend of Zelda: Breath of the Wild](https://github.com/mortelil/botw-norsk)
