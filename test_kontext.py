import json
import subprocess
import sys
import unittest

from kontext import BOOKS, ROOT, check, check_paths, read


class ModelTest(unittest.TestCase):
    def test_graph(self):
        files = {p.stem: p for p in (ROOT / 'modell').glob('*.json')}
        check(files, read(BOOKS / 'zuordnung.json'), False)
        check_paths(files, read(BOOKS / 'lesepfade.json'), False)
        todo, seen = ['eudaimonia'], set()
        while todo:
            key = todo.pop()
            if key not in seen:
                seen.add(key)
                todo.extend(read(files[key])['verweise'])
        self.assertEqual(set(files), seen)

    def test_contexts(self):
        for flag, fname in [('--werk', 'lesepfade.json'), ('--buch', 'zuordnung.json')]:
            for key, app in read(BOOKS / fname).items():
                with self.subTest(key=key, option=flag):
                    data = subprocess.check_output([sys.executable, str(ROOT / 'kontext.py'), flag, key])
                    self.assertEqual([x['id'] for x in json.loads(data)['bausteine']], app['modell'])

    def test_invalid_reference(self):
        paths = read(BOOKS / 'lesepfade.json')
        paths['meta']['modell'].append('nicht-vorhanden')
        with self.assertRaisesRegex(ValueError, 'nicht-vorhanden'):
            check_paths({p.stem: p for p in (ROOT / 'modell').glob('*.json')}, paths, False)
