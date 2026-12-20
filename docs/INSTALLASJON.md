# Installer norsk i The Legend of Zelda: Tears of the Kingdom

Denne ferdige modpakken er bygget for **spillversjon 1.4.3** og erstatter **English (UK) / britisk engelsk (EUen)**. Du trenger ikke Python, Zstandard eller terminalkommandoer for å installere den. Tallet 142 i arkivnavnet er riktig for dette bygget.

## TOTK Recomp

1. Lukk spillet og last ned **TOTK-Norsk-v0.2.0.zip** fra [siste utgivelse](https://github.com/mortelil/totk-norsk/releases/latest). Velg denne filen under **Assets**, ikke «Source code».
2. Finn spillets **mods**-mappe. I oppsettet som er undersøkt, ligger den ved siden av programmet **totk** / **totk.exe**.
3. Ved oppdatering: Flytt den gamle **Norsk**-mappen ut av modmappen først. Dette er viktig ved overgang fra v0.1.0, som erstattet amerikansk engelsk.
4. Pakk ut ZIP-filen direkte i **mods**. ZIP-filen inneholder allerede mappen **Norsk**.
5. Kontroller at stien er **mods/Norsk/romfs/Mals/EUen.Product.142.sarc.zs**. Unngå **Norsk/Norsk** eller en ekstra mappe med ZIP-filens navn.
6. Start spillet, aktiver **Norsk** i modmenyen og velg **English (UK)** / **britisk engelsk** som spillspråk. Hvis oppsettet bruker region og språk separat, velg **Europa** og **engelsk**.
7. Start spillet på nytt. Kontroller norsk tekst og æ, ø og å i en gjenstandsbeskrivelse og en samtale.

## Yuzu på PC

Pakken er bygget for spillversjon 1.4.3. Installasjon i Yuzu er ikke testet med denne utgaven.

Høyreklikk spillet og velg **Open Mod Data Location**. Pakk ZIP-filen ut der, slik at **Norsk/romfs/Mals/EUen.Product.142.sarc.zs** ligger i modmappen. Aktiver **Norsk** under spillets tillegg. Velg **English (UK)**; hvis region og språk velges separat, bruk **Europa** og **engelsk**. Start spillet på nytt.

## Slå av eller fjern

Slå av **Norsk** i modmenyen, eller lukk spillet og flytt **Norsk** ut av modmappen. Start på nytt for å få britisk engelsk tilbake. Originalfilene endres ikke.

## Kontroll og kompatibilitet

**SHA256SUMS.txt** er tilgjengelig som valgfri nedlastingskontroll. Pakken er bygget og teknisk kontrollert fra lokale originalressurser, men denne utgaven er ikke testkjørt i spillet. Andre spillversjoner og direkte installasjon på Switch er ikke testet. Modder som endrer samme EUen-språkarkiv, kan overstyre oversettelsen.

[Hjelp og konflikter](FEILSOKING.md)
