import os
import subprocess
import unittest

class WebBuildEnvironmentTest(unittest.TestCase):
    def test_missing_or_insecure_production_api_url_fails(self):
        for value, message in [(None, 'VITE_API_BASE_URL is required'), ('http://127.0.0.1:4010', 'VITE_API_BASE_URL must be an HTTPS URL')]:
            with self.subTest(value=value):
                env = os.environ.copy()
                env.pop('VITE_API_BASE_URL', None)
                if value is not None:
                    env['VITE_API_BASE_URL'] = value
                result = subprocess.run(['pnpm', '--filter', '@moim-card/apps-web', 'exec', 'vite', 'build'], env=env, capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr + result.stdout)

    def test_missing_or_invalid_share_configuration_fails(self):
        for app_name, og_url, message in [(None, 'https://example.invalid/x', 'VITE_APP_NAME'), ('bad/name', 'https://example.invalid/x', 'VITE_APP_NAME'), ('ci-mock', None, 'VITE_OG_IMAGE_URL'), ('ci-mock', '/og/image.png', 'VITE_OG_IMAGE_URL'), ('ci-mock', 'http://example.invalid/x', 'VITE_OG_IMAGE_URL')]:
            with self.subTest(app_name=app_name, og_url=og_url):
                env = os.environ.copy()
                env['VITE_API_BASE_URL'] = 'https://example.invalid'
                env.pop('VITE_APP_NAME', None)
                env.pop('VITE_OG_IMAGE_URL', None)
                if app_name is not None:
                    env['VITE_APP_NAME'] = app_name
                if og_url is not None:
                    env['VITE_OG_IMAGE_URL'] = og_url
                result = subprocess.run(['pnpm', '--filter', '@moim-card/apps-web', 'exec', 'vite', 'build'], env=env, capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr + result.stdout)

    def test_notification_template_warning_does_not_block_build(self):
        for template in [None, 'example-template']:
            with self.subTest(template=template):
                env = os.environ.copy()
                env['VITE_API_BASE_URL'] = 'https://example.invalid'
                env['VITE_APP_NAME'] = 'ci-mock'
                env['VITE_OG_IMAGE_URL'] = 'https://example.invalid/og/share-card.png'
                env.pop('VITE_NOTIFICATION_TEMPLATE_CODE', None)
                if template:
                    env['VITE_NOTIFICATION_TEMPLATE_CODE'] = template
                result = subprocess.run(['pnpm', '--filter', '@moim-card/apps-web', 'exec', 'vite', 'build'], env=env, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual('VITE_NOTIFICATION_TEMPLATE_CODE is unset' in (result.stderr + result.stdout), template is None)

if __name__ == '__main__':
    unittest.main()
