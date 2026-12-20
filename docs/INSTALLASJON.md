# Installer norsk i The Legend of Zelda: Tears of the Kingdom

Denne ferdige modpakken er bygget for **spillversjon 1.4.3** og erstatter **English (UK) / britisk engelsk (EUen)**. Du trenger ikke Python, Zstandard eller terminalkommandoer for å installere den. Tallet 142 i arkivnavnet er riktig for dette bygget.

Modpakken kan brukes med emulatorer og TOTK Recomp som støtter RomFS-modder. **Testet med TOTK Recomp.** Emulatorer er ikke bekreftet testet.

## Installasjon

1. Lukk spillet og last ned **TOTK-Norsk-v0.2.0.zip** fra [siste utgivelse](https://github.com/mortelil/totk-norsk/releases/latest). Velg denne filen under **Assets**, ikke «Source code».
2. Finn modmappen for spillet i emulatoren eller Recomp. Se [Finn modmappen](#finn-modmappen) nedenfor.
3. Ved oppdatering: Flytt den gamle **Norsk**-mappen ut av modmappen først. Dette er viktig ved overgang fra v0.1.0, som erstattet amerikansk engelsk.
4. Pakk ut ZIP-filen direkte i modmappen. ZIP-filen inneholder allerede mappen **Norsk**.
5. Kontroller at stien fra modmappen er **Norsk/romfs/Mals/EUen.Product.142.sarc.zs**. Unngå **Norsk/Norsk** eller en ekstra mappe med ZIP-filens navn.
6. Aktiver **Norsk** i emulatorens modinnstillinger eller i Recomp-modmenyen og velg **English (UK)** / **britisk engelsk** som spillspråk. Hvis oppsettet bruker region og språk separat, velg **Europa** og **engelsk**.
7. Start spillet på nytt. Kontroller norsk tekst og æ, ø og å i en gjenstandsbeskrivelse og en samtale.

## Finn modmappen

- **Emulator:** Åpne emulatorens modmappe for TOTK, vanligvis via spillets høyreklikkmeny. I Yuzu heter valget **Open Mod Data Location**. Menynavn og plassering varierer mellom emulatorer. Pakk ut ZIP-filen der og aktiver **Norsk** i spillets modinnstillinger.
- **TOTK Recomp:** Bruk spillets modmappe. I det undersøkte oppsettet ligger **mods** ved siden av **totk** / **totk.exe**. Aktiver **Norsk** i modmenyen.

Begge oppsett skal ha **Norsk/romfs/Mals/EUen.Product.142.sarc.zs** under modmappen og bruke **English (UK)** som spillspråk.

## Slå av eller fjern

Slå av **Norsk** i modmenyen, eller lukk spillet og flytt **Norsk** ut av modmappen. Start på nytt for å få britisk engelsk tilbake. Originalfilene endres ikke.

## Kontroll og kompatibilitet

**SHA256SUMS.txt** er tilgjengelig som valgfri nedlastingskontroll. Pakken er bygget og teknisk kontrollert fra lokale originalressurser. Oversettelsen er testet med TOTK Recomp; emulatorstøtte er ikke bekreftet ved spilltest. Andre spillversjoner og direkte installasjon på Switch er ikke testet. Modder som endrer samme EUen-språkarkiv, kan overstyre oversettelsen.

[Hjelp og konflikter](FEILSOKING.md)
