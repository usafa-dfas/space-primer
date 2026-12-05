"""Regression checks for shared HTML/print reference destinations."""
import copy
import csv
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import primer
from terms import TermMatcher, style_word_copy, term_id
from web import name_index

spec = importlib.util.spec_from_file_location('glossary_filter', ROOT / 'tools/glossary-filter.py')
filter_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(filter_module)


class ReferenceLinks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = primer.read_json(ROOT / 'data/sources.json')
        cls.records = primer.read_coverage(cls.sources)
        cls.matcher = TermMatcher(cls.records)

    def target(self, text, web=True):
        matches = list(self.matcher.matches(text))
        self.assertEqual(len(matches), 1, text)
        return self.matcher.link_target(matches[0][1], web)

    def test_orbit_aliases_and_system_names(self):
        for label, section in [('LEO', 'leo'), ('low Earth orbits', 'leo'),
                               ('MEO', 'meo'), ('medium Earth orbits', 'meo'),
                               ('GEO', 'geo'), ('Geostationary', 'geo'),
                               ('Sun-synchronous', 'sso'), ('HEO', 'heo'),
                               ('Sun–Earth L1', 'lagrange'), ('Sun–Earth L2', 'lagrange')]:
            self.assertEqual(self.target(label), f'orbits.html#orbit-{section}')
            self.assertEqual(self.target(label, False), f'#orbit-{section}')
        self.assertEqual(self.target('Amazon Leo'), 'name-index.html#term-amazon-leo')

    def test_band_concepts_do_not_replace_system_names(self):
        self.assertEqual(self.target('Ka-band'), 'electromagnetic-spectrum.html#spectrum-ka-higher')
        self.assertEqual(self.target('EHF'), 'electromagnetic-spectrum.html#spectrum-radio')
        self.assertTrue(self.target('Advanced Extremely High Frequency').startswith('name-index.html#'))
        self.assertTrue(self.target('AEHF').startswith('name-index.html#'))

    def test_spectrum_reference_and_isar_launcher_are_distinct(self):
        self.assertEqual(self.target('spectrum'),
                         'electromagnetic-spectrum.html#spectrum-reference')
        self.assertEqual(list(self.matcher.matches('Prime contractor')), [])
        self.assertEqual(self.target('Prime launch vehicle'),
                         'name-index.html#term-orbex-prime')
        self.assertEqual(self.target('Spectrum launch vehicle'),
                         'name-index.html#term-isar-spectrum')

    def test_index_locates_registered_mention_variant(self):
        record = next(r for r in self.records if r['Name'] == 'Isar Spectrum')
        path = ROOT / 'chapters/17-other-launch-and-in-space-transportation.md'
        pages = {path: ['# Chapter 17. Transport', '', '## European launch', '',
                        'Isar develops the Spectrum launch vehicle.']}
        web, _ = name_index([record], pages)
        self.assertIn(path.stem + '.qmd#lookup-isar-spectrum', web)

    def test_ssc_ground_provider_and_us_command_are_distinct(self):
        self.assertEqual(self.target('SSC Space'), 'name-index.html#term-ssc-space')
        self.assertEqual(self.target('Space Systems Command'),
                         'name-index.html#term-space-systems-command')
        self.assertEqual(self.target('SSC'), 'name-index.html#senses-term-ssc')

    def test_cso_service_chief_and_french_program_are_distinct(self):
        self.assertEqual(self.target('Chief of Space Operations'),
                         'name-index.html#term-chief-of-space-operations')
        self.assertEqual(self.target('Composante Spatiale Optique'),
                         'name-index.html#term-composante-spatiale-optique')
        self.assertEqual(self.target('CSO'), 'name-index.html#senses-term-cso')
        self.assertEqual(list(self.matcher.matches('Composante Spatiale Optique (CSO)'))[-1][1],
                         'term-composante-spatiale-optique')

    def test_index_has_one_reference_definition_per_concept(self):
        pages = {p: text.splitlines() for p, text in primer.read_manuscript()}
        web, printed = name_index(self.records, pages)
        for name, alias in [('Low Earth orbit', 'LEO'), ('Medium Earth orbit', 'MEO'),
                            ('Geostationary Earth orbit', 'GEO')]:
            for index in (web, printed):
                self.assertEqual(index.count('#' + term_id(name)), 1)
                self.assertIn(f'{name} ({alias})', index)
                self.assertNotIn(f'{alias} — {name}', index)

    def test_filter_uses_print_bookmarks_and_web_pages(self):
        for web, expected in [(True, 'orbits.html#orbit-leo'), (False, '#orbit-leo')]:
            nodes = filter_module.linked_text('LEO', self.matcher, web)
            self.assertEqual(nodes[0]['c'][2][0], expected)

    def test_filter_preserves_existing_links(self):
        node = {'t': 'Link', 'c': [['', [], []], [{'t': 'Str', 'c': 'LEO'}],
                                  ['https://example.org/source', '']]}
        before = copy.deepcopy(node)
        self.assertEqual(filter_module.annotate(node, self.matcher, True), before)

    def test_invalid_reference_fails_offline_check(self):
        record = dict(next(r for r in self.records if r['Name'] == 'Low Earth orbit'))
        record['Reference passage'] = 'appendices/orbits.md#missing'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            (root / 'appendices').mkdir()
            (root / 'appendices/orbits.md').write_text('# Orbits {#orbit-reference}\n')
            with (root / 'data/coverage.csv').open('w', newline='') as stream:
                writer = csv.DictWriter(stream, list(record))
                writer.writeheader()
                writer.writerow(record)
            with patch.object(primer, 'ROOT', root), self.assertRaisesRegex(ValueError, 'missing reference section'):
                primer.read_coverage(self.sources)

    def test_word_heading_link_targets_heading_not_end_of_section(self):
        xml = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
        <w:body><w:bookmarkStart w:id="1" w:name="orbit-leo"/>
        <w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr><w:r><w:t>LEO</w:t></w:r></w:p>
        <w:p><w:r><w:t>A long section ending on a later page.</w:t></w:r></w:p>
        <w:bookmarkEnd w:id="1"/></w:body></w:document>'''
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'test.docx'
            with ZipFile(path, 'w') as archive:
                archive.writestr('word/document.xml', xml)
            style_word_copy(path, True)
            with ZipFile(path) as archive:
                doc = ET.fromstring(archive.read('word/document.xml'))
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        heading = doc.find('w:body/w:p', ns)
        self.assertIsNotNone(heading.find('w:bookmarkStart', ns))
        self.assertIsNotNone(heading.find('w:bookmarkEnd', ns))
        self.assertIsNone(doc.find('w:body/w:bookmarkStart', ns))


if __name__ == '__main__':
    unittest.main()
