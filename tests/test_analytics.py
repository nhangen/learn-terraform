import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class AnalyticsTests(unittest.TestCase):
    def test_dedicated_production_property(self):
        for file in ('public/index.html', 'README.md'):
            text = (ROOT / file).read_text()
            self.assertEqual(set(re.findall(r'G-[A-Z0-9]{10}', text)), {'G-WWXJJZZXCD'})
        html = (ROOT / 'public/index.html').read_text()
        for guard in ("location.hostname !== 'learn-terraform.pages.dev'", 'navigator.globalPrivacyControl', 'navigator.doNotTrack', 'page_location: location.origin + location.pathname', 'allow_google_signals: false', 'allow_ad_personalization_signals: false', "gtag('event', 'site_click'"):
            self.assertIn(guard, html)
        self.assertEqual(html.count('googletagmanager.com/gtag/js'), 1)

    def test_visitor_facing_disclosure(self):
        html = (ROOT / 'public/index.html').read_text()
        footer = re.search(r'<footer\b[^>]*>(.*?)</footer>', html, re.DOTALL)
        self.assertIsNotNone(footer)
        self.assertIn('This site uses Google Analytics for page views and link interactions.', footer.group(1))
        self.assertIn('Do Not Track and Global Privacy Control', footer.group(1))
        self.assertIn('https://policies.google.com/privacy', footer.group(1))

if __name__ == '__main__':
    unittest.main()
