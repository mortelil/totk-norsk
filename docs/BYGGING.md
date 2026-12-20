# Bygging og kontroll

Spillere bruker den ferdige ZIP-filen; Python og Zstandard trengs bare for å bygge utgivelsen.

Kjør fra prosjektroten med Python 3.10 eller nyere og `zstd` på søkestien:

```sh
python3 patcher/norsk.py
python3 tools/utgave.py
python3 tools/utgave.py --pakke --romfs "/sti/til/romfs"
```

Bygget leser `romfs.bin` og `index.json`, eller utpakkede `Mals/EUen.Product.142.sarc.zs` og `Pack/ZsDic.pack.zs`. Begge originalressursene må ha de forventede kontrollsummene for spillversjon 1.4.3. Originalene endres ikke.

Pakkekommandoen bygger først modden, kontrollerer tekst-ID-er og markører, leser alle endrede meldinger tilbake og kontrollerer det komprimerte arkivet. Den avviser en eksisterende `lokalt/Norsk`-mappe og eksisterende utgivelsesfiler. Flytt tidligere bygg ut før du bygger på nytt.

ZIP-en inneholder bare `Norsk/romfs/Mals/EUen.Product.142.sarc.zs`, `Norsk/LESMEG.txt` og `Norsk/RIGHTS.md`. Den inneholder ikke Python, oversettelseskilder, komprimeringsordboken eller hele spillarkivet. ZIP-innholdet sammenlignes med byggefilene. ZIP og `SHA256SUMS.txt` havner i `dist`.

## Overgang til English (UK)

Ved overgangen til v0.2.0 ble alle 44 129 oversatte tekst-ID-er kontrollert mot EUen. Kontrollkodene i disse feltene var identiske med USen-kilden. Selve utgaven bygges fra EUen; uendrede tekster følger dermed britisk engelsk. Statistikkens opprinnelige grunntall er fra USen.

## Før publisering

Kontroller sjekksummen, pakk ut ZIP-en i en tom testmappe og kontroller mappestrukturen. Kontroller tekst og knapper i spillet når et fungerende testoppsett er tilgjengelig; oppgi eksplisitt om spilltest ikke er utført.

Bare den ferdige modpakken og sjekksummen skal legges ved utgivelsen. Hold originalressurser, `romfs.bin`, `index.json` og eventuell lokal referanse utenfor GitHub. Kildene forblir redigerbare i `translations/nb-NO`.
