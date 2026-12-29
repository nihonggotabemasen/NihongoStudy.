#!/usr/bin/env python3
"""Fetch OpenJLPT vocabulary, optionally translate English glosses to Indonesian,
then bundle the compact dataset into Android WebView assets for offline use.
"""
import json, os, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'app' / 'src' / 'main' / 'assets'
ASSETS.mkdir(parents=True, exist_ok=True)
BASE = 'https://raw.githubusercontent.com/evanclan/OpenJLPT/main/data/json/vocab/{}.json'
LEVELS = ['n5', 'n4', 'n3', 'n2', 'n1']

def fetch_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'NihongoStudy-Offline-Builder/1.0'})
    with urllib.request.urlopen(req, timeout=90) as response:
        return json.loads(response.read().decode('utf-8'))

def get_translator():
    """Install Argos en->id package in CI if available; return callable or None."""
    try:
        import argostranslate.package as package
        import argostranslate.translate as translate
        package.update_package_index()
        available = package.get_available_packages()
        match = next((p for p in available if p.from_code == 'en' and p.to_code == 'id'), None)
        if not match:
            print('NOTICE: Argos en-id model unavailable; retaining source English glosses.')
            return None
        pkg_path = match.download()
        package.install_from_path(pkg_path)
        translator = translate.get_translation_from_codes('en', 'id')
        return translator.translate
    except Exception as exc:
        print(f'NOTICE: Indonesian offline translation could not be initialized: {exc}')
        return None

def main():
    translator = get_translator()
    cache = {}
    all_levels = {}
    totals = {}
    for level in LEVELS:
        print(f'Downloading OpenJLPT {level.upper()} ...')
        rows = fetch_json(BASE.format(level))
        normalized = []
        for row in rows:
            glosses = row.get('meanings') or []
            glosses = [str(x).strip() for x in glosses if str(x).strip()]
            gloss_en = glosses[0] if glosses else ''
            meaning_id = ''
            if translator and gloss_en:
                if gloss_en not in cache:
                    try:
                        cache[gloss_en] = translator(gloss_en)
                    except Exception:
                        cache[gloss_en] = ''
                meaning_id = cache[gloss_en]
            examples = []
            for ex in (row.get('examples') or [])[:2]:
                if ex.get('ja'):
                    examples.append({'ja': ex.get('ja', ''), 'en': ex.get('en', '')})
            normalized.append({
                'id': row.get('id', ''),
                'word': row.get('word', ''),
                'reading': row.get('reading', ''),
                'romaji': row.get('romaji', ''),
                'meanings': glosses[:3],
                'meaning_id': meaning_id,
                'level': row.get('level', level.upper()),
                'pos': row.get('pos', []),
                'examples': examples,
            })
        all_levels[level.upper()] = normalized
        totals[level.upper()] = len(normalized)
        print(f'  {len(normalized)} words')
    total = sum(totals.values())
    translated = sum(1 for level in all_levels.values() for item in level if item.get('meaning_id'))
    payload = {'N5': all_levels['N5'], 'N4': all_levels['N4'], 'N3': all_levels['N3'], 'N2': all_levels['N2'], 'N1': all_levels['N1']}
    js = '/* OpenJLPT dataset. See OPENJLPT-NOTICE.md and CC BY-SA 4.0 attribution. */\nwindow.NIHONGO_VOCAB = ' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n'
    (ASSETS / 'vocab-data.js').write_text(js, encoding='utf-8')
    report = {'source': 'OpenJLPT', 'license': 'CC BY-SA 4.0', 'counts': totals, 'total_words': total,
              'indonesian_glosses_translated': translated, 'translation_engine': 'Argos Translate en→id' if translator else 'not available; English fallback'}
    (ASSETS / 'vocab-build-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if total < 7000:
        raise SystemExit(f'Expected at least 7,000 vocabulary entries, got {total}')

if __name__ == '__main__':
    main()
