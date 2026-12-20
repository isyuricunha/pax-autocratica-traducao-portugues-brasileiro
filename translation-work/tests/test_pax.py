import csv
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import test_toolkit as t
import native as n
from toolkit import Project, discover_game, validate_game, WORK, MANIFEST

class Pax(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)/"project"
        t.setup_root(self.root)
        self.p = Project(self.root)

    def test_lossless_and_bad_native(self):
        raw = n.fixture()
        rows,_ = n.decode(raw)
        self.assertEqual(n.encode(rows),raw)
        for bad in [raw[:-1],raw+b'!',raw.replace(b'en-US',b'pt-BR'),n.encode([rows[0]]*2),b'bad']:
            with self.assertRaises(n.Invalid):
                n.extract(bad)

    def test_csv_unicode_protected_and_fallback(self):
        rows,_ = n.decode(n.fixture())
        rows[0][2][0] = '<color=red>Text, "value"</color>\r\n{0:P,N} {1}'
        rows[1][2][0] = ''
        rows[2][2][0] = 'https://example.org'
        data = n.encode(rows)
        source,profile = n.extract(data)
        self.assertEqual(profile['sources'],{'en-US':1,'zh':1})
        source[0]['PTBR'] = '<color=red>Çã, "á"</color>\r\n{1} {0:P,N}'
        source[1]['PTBR'] = '例'
        out = n.build(data,source)
        self.assertEqual(set(out),{n.CSV,n.DESCRIPTOR})
        self.assertEqual(json.loads(out[n.DESCRIPTOR])['ModType'],'localization')
        values = list(csv.reader(io.StringIO(out[n.CSV].decode(),newline='')))
        self.assertEqual(values,[n.HEADER]+[[r['key'],r['PTBR']] for r in source])
        for old,new in [('</color>',''),('{1}','{0}'),('\r\n','\n'),('P,N','K,1'),('Ç','\x00')]:
            with self.assertRaises(n.Invalid):
                n.validate_text(source[0]['EN'],source[0]['PTBR'].replace(old,new))
        with self.assertRaises(n.Invalid):
            n.validate_text('https://example.org','https://bad.org')

    def test_incremental_sync_history(self):
        raw = n.fixture(505)
        self.p.sync(raw,initial=True)
        self.p.apply(t.payload(self.p))
        before = self.p.load()[2]
        rows,_ = n.decode(raw)
        rows[0][2][0] = 'Changed %?'
        rows[1][2][1] = '换'
        rows[2],rows[3] = rows[3],rows[2]
        rows[4] = ('HUD/Renamed',*rows[4][1:])
        changed = n.encode(rows)
        (self.root/'EN'/n.DEPLOY).write_bytes(changed)
        report = self.p.sync(changed)
        counts = report['counts']
        self.assertEqual([counts[k] for k in ['modified','moved','added','removed','preserved_translations']],[2,2,1,1,502])
        _,active,after,_ = self.p.load(True)
        self.assertEqual(sum(not r['PTBR'] for r in active),3)
        for key in set(before)&set(after):
            self.assertEqual(before[key],after[key])
        history = json.loads(next((self.root/WORK/'history').glob('*.json')).read_bytes())
        self.assertEqual(len(history),3)
        self.assertTrue(all(i['previous']['PTBR'] for i in history))
        self.assertEqual(self.p.sync(changed)['status'],'unchanged')

    def test_import_identity_autodiscovery_and_conflicts(self):
        game = self.root.parent/'Pax Autocratica'
        bundle = game/n.BUNDLE
        t.durable(bundle,b'fixture')
        t.durable(game/'Version.txt',b'0.198.0.211329')
        info = bundle.parent/'app.info'
        t.durable(info,b'Other\nGame')
        with self.assertRaisesRegex(n.Invalid,'WRONG_GAME'):
            validate_game(self.p,game)
        t.durable(info,b'Multiverse\nPax Autocratica')
        t.durable(self.p.path(WORK+'.state/local-install.json'),t.json_bytes({'game_root':str(game)}))
        with patch('native.import_bundle',return_value=(n.fixture(),2232)),patch('toolkit.steam_libraries',return_value=[]):
            root,data,prov=discover_game(self.p)
            self.assertEqual(root,game)
            self.assertTrue(self.p.sync(data,provenance=prov,dry=True)['dry_run'])
            self.assertFalse(self.p.path(MANIFEST).exists())
            self.p.sync(data,provenance=prov)
            self.assertEqual(self.p.sync(data,provenance=prov)['status'],'unchanged')
            self.assertEqual(bundle.read_bytes(),b'fixture')
        with self.assertRaisesRegex(n.Invalid,'OVERLAP'):
            validate_game(self.p,self.root)
        with patch('toolkit.steam_libraries',return_value=[]),patch('toolkit.validate_game',side_effect=n.Invalid("wrong")):
            with self.assertRaisesRegex(n.Invalid,'AUTODISCOVERY'):
                discover_game(self.p)

    def test_real_table_in_memory_only(self):
        path = t.SOURCE/'EN'/n.DEPLOY
        if not path.is_file():
            self.skipTest("Run after extraction")
        raw = path.read_bytes()
        rows,profile = n.extract(raw)
        self.assertEqual(profile['native_count'],len(rows)+len(profile['excluded']))
        for row in rows:
            row['PTBR']=n.reference(row)
        out = n.build(raw,rows)
        self.assertTrue(out[n.CSV].startswith('Key,Português (Brasil)[pt-BR>en-US]'.encode()))
        self.assertEqual(path.read_bytes(),raw)

    def test_missing_dependency(self):
        self.p.path(WORK+'tests/fixtures/minimal.assets').unlink()
        with self.assertRaisesRegex(n.Invalid,'MISSING_DEPENDENCY'):
            self.p.doctor(False)

    def test_first_tree_crash_and_retry(self):
        self.p.sync(n.fixture(),initial=True)
        self.p.apply(t.payload(self.p))
        commit=self.p.store.commit
        with patch.object(self.p.store,"commit",side_effect=lambda *a,**kw: commit(*a,crash_after=1,**kw)):
            with self.assertRaisesRegex(n.Invalid,"SIMULATED_CRASH"):
                self.p.build()
        self.assertEqual(set(self.p.inventory("PTBR")),{n.CSV,n.DESCRIPTOR})
        with self.assertRaisesRegex(n.Invalid,"RECOVERY_REQUIRED"):
            self.p.verify_output()
        self.p.store.recover()
        self.assertFalse(self.p.inventory("PTBR"))
        self.p.build()
        self.p.verify_output()
        self.p.path("PTBR/"+n.CSV).write_bytes(b"tampered")
        with self.assertRaises(n.Invalid):
            self.p.verify_output()

    def test_ambiguous_and_missing_catalog(self):
        libraries = [self.root.parent/x for x in ("A","B")]
        for lib in libraries:
            t.durable(lib/"steamapps/appmanifest_1067360.acf",b'"installdir" "Pax Autocratica"')
        with patch("toolkit.steam_libraries",return_value=libraries),patch("toolkit.validate_game",return_value=(n.fixture(),{})):
            with self.assertRaisesRegex(n.Invalid,"AUTODISCOVERY"):
                discover_game(self.p)
        self.p.sync(n.fixture(),initial=True)
        self.p.path(MANIFEST).unlink()
        with self.assertRaisesRegex(n.Invalid,"MISSING_SNAPSHOT"):
            self.p.sync(n.fixture())
