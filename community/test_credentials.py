"""Offline checks using synthetic credentials and a private temporary HOME."""
import base64
import contextlib
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bridge as b


class CredentialsTest(unittest.TestCase):
    def setUp(self):
        home = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict(os.environ, {'HOME':home},clear=True))
        self.enterContext(patch('builtins.input',side_effect=AssertionError('Unexpected prompt')))
        self.enterContext(patch('getpass.getpass',side_effect=AssertionError('Unexpected prompt')))
        self.output = self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.file = Path(home)/'.netrc'
        self.line = 'machine quadratic-gravity.atlassian.net login reader@example.invalid password fake+key=\n'
        b.credentials.cache_clear()
        self.addCleanup(b.credentials.cache_clear)

    def write(self,body,mode=0o600):
        self.file.write_text(body,encoding='utf-8')
        self.file.chmod(mode)

    def test_direct_tenant_request(self):
        self.write('machine elsewhere.invalid login other password different\n'+self.line+
                   'default login other password unused\n')
        os.environ['QG_SCOPED'] = '1'
        with patch('bridge.build_opener') as opener, patch('sys.stdin.isatty',return_value=True):
            opener.return_value.open.return_value.__enter__.return_value.read.return_value='{"results":[]}'
            b.api('GET','spaces')
            req = opener.return_value.open.call_args.args[0]
            self.assertEqual(req.full_url,'https://quadratic-gravity.atlassian.net/wiki/api/v2/spaces')
            basic = base64.b64encode(b'reader@example.invalid:fake+key=').decode()
            self.assertEqual(req.get_header('Authorization'),'Basic '+basic)
        self.assertNotIn('QG_TOKEN',os.environ)
        self.assertNotIn('fake+key',self.output.getvalue())
        self.assertNotIn('reader@example.invalid',self.output.getvalue())

    def test_noninteractive_netrc(self):
        self.write(self.line)
        with patch('sys.stdin.isatty',return_value=False):
            self.assertEqual(b.credentials(),('reader@example.invalid','fake+key=',False))

    def test_ignore_other_hosts_and_default(self):
        self.write('machine other.atlassian.net login other password unused\ndefault login x password y\n')
        with patch('sys.stdin.isatty',return_value=False),self.assertRaises(RuntimeError):
            b.credentials()

    def test_scoped_environment_pair(self):
        os.environ.update(QG_EMAIL='bot',QG_TOKEN='env-placeholder',QG_SCOPED='1')
        with patch('bridge.netrc.netrc',side_effect=AssertionError('Unneeded file read')):
            self.assertEqual(b.credentials(),('bot','env-placeholder',True))

    def test_mismatched_login(self):
        self.write(self.line)
        os.environ['QG_EMAIL']='different@example.invalid'
        with self.assertRaises(RuntimeError):
            b.credentials()

    def test_invalid_file_does_not_echo_token(self):
        self.write(self.line+'bad-placeholder\n')
        with self.assertRaises(RuntimeError) as err:
            b.credentials()
        self.assertNotIn('bad-placeholder',str(err.exception))

    @unittest.skipUnless(os.name=='posix','POSIX permissions')
    def test_shared_file_refused(self):
        self.write(self.line,0o644)
        with self.assertRaisesRegex(RuntimeError,'chmod 600'):
            b.credentials()

    def test_missing_file_fallback(self):
        with patch('sys.stdin.isatty',return_value=True), patch('builtins.input',side_effect=['user','n']), \
                patch('getpass.getpass',return_value='prompt-placeholder'):
            self.assertEqual(b.credentials(),('user','prompt-placeholder',False))

    def test_preview_remains_offline(self):
        with patch('bridge.netrc.netrc',side_effect=AssertionError('Unneeded file read')):
            b.preview(self.file.parent/'offline.html',None)
