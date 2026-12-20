"""Kontroller, tell og pakk en lokal utgave med ferdig modmappe."""
import sys
from pathlib import Path
from collections import Counter
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'patcher'))
from norsk import ROOT, NB, GAME, validate, digest

VERSION = '0.2.0'
texts, totals = validate()
counts = Counter()
for name, entries in texts.items():
    counts[name.split('/')[0]] += len(entries)
lines = ['# Tekststatus', '', 'Tabellen viser oppføringer der patchen erstatter originalfeltet. Andelen måler endrede felt, også endret formatering. En tekst kan inneholde egennavn eller ha flere varianter. Uendrede felt omfatter blant annet koder, navn, utrop og eventuelle uoversatte tekster.', '',
         '| Ressursgruppe | Totalt | Endret | Uendret | Endret i prosent |',
         '|---|---:|---:|---:|---:|']
for name, n in list(totals.items()) + [('Totalt', sum(totals.values()))]:
    k = counts[name] if name != 'Totalt' else sum(counts.values())
    lines.append(f'| {name} | {n} | {k} | {n-k} | {100*k/n:.2f} % |'.replace('.', ','))
lines += ['', 'EventFlowMsg dekker blant annet dialog og valg. LayoutMsg gjelder grensesnittet. Oppdrag og gjenstander kan ha flere felt hver. Historie, sideoppdrag og eventuelle tillegg er ikke skilt ut når kildene blander dem.', '',
          'Grunntallene kommer fra den lokale USen-versjonen. Verktøyet teller ID-er i oversettelsen per ressursgruppe. Det finnes ingen separat attest for korrektur eller spilltest per tekst. En pålitelig prosent for ferdig oversettelse kan derfor ikke beregnes.']
status = '\n'.join(lines) + '\n'
if '--status' in sys.argv:
    (ROOT/'docs/STATUS.md').write_text(status, encoding='utf8')
if (ROOT/'docs/STATUS.md').read_text(encoding='utf8') != status:
    sys.exit('Kjør med --status for å oppdatere statistikken.')
if '--pakke' in sys.argv:
    from norsk import TARGET
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--pakke', action='store_true')
    parser.add_argument('--status', action='store_true')
    parser.add_argument('--romfs', type=Path, required=True,
                        help='Originalressurser som brukes til å bygge utgivelsen')
    opt = parser.parse_args()
    from norsk import run
    # Bygg og kontroller fra kjente originalfiler før hver pakking.
    # run avviser en eksisterende resultatmappe, så gamle bygg aldri publiseres.
    run(opt.romfs, False)
    out = ROOT / 'dist'
    out.mkdir(exist_ok=True)
    dest = out / f'{GAME.upper()}-Norsk-v{VERSION}.zip'
    files = {
        'Norsk/romfs/' + TARGET: ROOT / 'lokalt/Norsk/romfs' / TARGET,
        'Norsk/LESMEG.txt': ROOT / 'LESMEG.txt',
        'Norsk/RIGHTS.md': ROOT / 'RIGHTS.md',
    }
    with ZipFile(dest, 'x') as z:
        for name, path in files.items():
            if path.is_symlink() or ROOT not in path.resolve().parents:
                sys.exit('Ugyldig filbane')
            entry = ZipInfo(name)
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as z:
        assert z.testzip() is None and z.namelist() == list(files)
        for name, path in files.items():
            assert z.read(name) == path.read_bytes()
    with (out/'SHA256SUMS.txt').open('x') as f:
        print(digest(dest.read_bytes()), ' ', dest.name, sep='', file=f)
    print(dest.name)
