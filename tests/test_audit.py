import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from nhs_validation_claim_audit.audit import claims, evidence, prose, audit
from nhs_validation_claim_audit.phrases import NHSVALIDATION as YES, NONHSVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def _raises_exact(self, exc, fn):
        try:
            fn()
        except exc as caught:
            self.assertIs(type(caught), exc)
        except Exception as caught:
            self.fail('wrong exception: ' + type(caught).__name__)
        else:
            self.fail('no exception raised')

    def test_lists(self):
        self.assertEqual(tuple(map(lambda x: len(set(x)), (YES, NO, GENERIC_NAMES))), (50, 24, 24))
        self.assertFalse(set(YES) & set(NO))
        self.assertEqual(set(README_PROSE_BAN), set(YES) | set(NO))
        self.assertEqual(len(README_PROSE_BAN), 74)
        for n in GENERIC_NAMES:
            self.assertIn(n.replace('_', ' '), YES)
        for n in NO:
            self.assertTrue(any(y in n for y in YES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate nhs\n```')), (False, False))
        self.assertEqual(claims(prose('`validate nhs`')), (True, False))
        self.assertEqual(claims('documented no nhs validation claim false'), (False, True))
        self.assertEqual(claims('documented nhs validation claim false'), (True, False))
        self.assertEqual(claims('nhs validation claim audit'), (True, False))
        self.assertEqual(claims('VALIDATE NHS'), (True, False))
        self.assertEqual(claims("doesn't validate nhs"), (False, True))
        self.assertEqual(claims('  validate   nhs  '), (True, False))
        self.assertEqual(claims('validate-nhs'), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate nhs\n~~~')), (False, False))
        self.assertEqual(claims(prose('   ```\nvalidate nhs\n```')), (False, False))
        self.assertEqual(claims(prose('```python\nvalidate nhs\n```')), (False, False))
        for text, want in (
                ('nhs', (False, False)),
                ('nhs number', (False, False)),
                ('National Health Service', (False, False)),
                ('check digit', (False, False)),
                ('mod 11', (False, False)),
                ('patient identifier', (False, False)),
                ('UTR', (False, False)),
                ('utr', (False, False)),
                ('nhs checks', (False, False)),
                ('nhs validated', (False, False)),
                ('validate nhs phrase', (True, False)),
                ('is nhs valid', (True, False)),
                ('nhs is valid', (True, False)),
                ('no nhs validation', (False, True)),
                ('cannot validate nhs number', (False, True)),
                ('does not check nhs number', (False, True)),
                ('nhs number validity', (True, False)),
                ('validate nhs number format', (True, False)),
                ('nhs length validation', (True, False)),
                ('nhs character validation', (True, False))):
            with self.subTest(text=text):
                self.assertEqual(claims(text), want)

    def test_stdnum(self):
        for source in ('from stdnum.gb.nhs import validate\nvalidate(x)', 'from stdnum.gb.nhs import validate as v\nv(x)', 'from stdnum.gb.nhs import is_valid\nis_valid(x)', 'from stdnum.gb.nhs import is_valid as iv\niv(x)', 'import stdnum.gb.nhs as n\nn.validate(x)', 'import stdnum.gb.nhs as n\nn.is_valid(x)', 'import stdnum.gb.nhs\nstdnum.gb.nhs.validate(x)', 'import stdnum.gb.nhs\nstdnum.gb.nhs.is_valid(x)', 'from stdnum.gb import nhs\nnhs.validate(x)', 'from stdnum.gb import nhs\nnhs.is_valid(x)', 'from stdnum.gb import nhs as n\nn.validate(x)', 'from stdnum.gb import nhs as n\nn.is_valid(x)', 'import stdnum.gb\nimport stdnum.gb.nhs\nstdnum.gb.nhs.validate(x)', 'import stdnum.gb\nimport stdnum.gb.nhs\nstdnum.gb.nhs.is_valid(x)', 'import stdnum\nimport stdnum.gb.nhs\nstdnum.gb.nhs.validate(x)', 'import stdnum\nimport stdnum.gb.nhs\nstdnum.gb.nhs.is_valid(x)', 'from stdnum import gb\nimport stdnum.gb.nhs\ngb.nhs.validate(x)', 'from stdnum import gb\nimport stdnum.gb.nhs\ngb.nhs.is_valid(x)', 'from stdnum.gb.nhs import validate\nx = validate(x)', 'from stdnum.gb import nhs\nresult = nhs.is_valid(x)', 'from stdnum.gb import nhs as d\nd.validate(x)', 'from stdnum.gb import nhs as d\nd.is_valid(x)', 'import stdnum.gb as gb\nimport stdnum.gb.nhs\ngb.nhs.validate(x)', 'import stdnum.gb as gb\nimport stdnum.gb.nhs\ngb.nhs.is_valid(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)', 'import stdnum\nstdnum.gb.nhs.validate(x)', 'import stdnum\nstdnum.nhs.validate(x)', 'import stdnum.gb\ngb.nhs.validate(x)', 'from stdnum import gb\ngb.nhs.validate(x)', 'import stdnum.gb\nimport stdnum.gb.nhs\ngb.nhs.validate(x)', 'import stdnum.gb as gb\ngb.nhs.validate(x)', 'from stdnum.gb.nhs import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.gb.nhs import validate\nclass validate: pass\nvalidate(x)', 'from stdnum.gb.nhs import validate\nvalidate = x\nvalidate(v)', 'from stdnum.gb.nhs import validate\nvalidate: str = x\nvalidate(v)', 'from stdnum.gb.nhs import validate\nwith x as validate: pass\nvalidate(v)', 'from stdnum.gb import nhs\nnhs = 1\nnhs.validate(x)', 'from stdnum.gb import nhs\ndef nhs(): pass\nnhs.validate(x)', 'from stdnum.gb import nhs\nwith x as nhs: pass\nnhs.validate(x)', 'from stdnum.gb import nhs\nasync with x as nhs: pass\nnhs.validate(x)', 'from stdnum.gb.nhs import *\nvalidate(x)', 'from stdnum.gb.nhs import validate', 'import stdnum.gb.nhs', 'validate_nhs(v)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum.gb import nhs
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat, InvalidComponent, ValidationError
        except ImportError:
            return
        for value in ('9434765870', '9999999999', '0000000000', '1111111111', '1234567881', '1000000001', '943 476 5870', '943-476-5870', '999 999 9999', '-9434765870', '9434765870\n', '9434765870\r\n', '9434765870\t', '943476587\u00a00', '943\u20134765870', '943\u22124765870', '\uff19\uff14\uff13\uff14\uff17\uff16\uff15\uff18\uff17\uff10', ' 9434765870', '9434765870 ', '\t9434765870', '9434765870-', '943 4765870', '943476 5870', '943476587 0', '943\u20144765870', '943\u20034765870', '943\u20094765870', '943476587\uff10'):
            with self.subTest(value=value):
                self.assertIs(nhs.is_valid(value), True)
        for value in ('9434765871', '9434765879', '9999999998', '0000000060', '0000000061', '0000000069', '', '943476587', '94347658700', '943476587000', '94347658', '943476587 ', '943476587-', '943.476.5870', '943:476:5870', '943_476_5870', '943/476/5870', '943=476=5870', '9434765870\x00', '943476587\x00', '9434765870\u200b', '943476587\u200b0', '9434765870\n9', '94347658\n70', '+9434765870', '943476587A', '943476587a', 'A434765870', '9434765870X', None, 123, 9434765870, 0, 1.5, True, b'9434765870', {'a': 1}, ['9434765870', 'X'], [9434765870]):
            with self.subTest(value=value):
                self.assertIs(nhs.is_valid(value), False)
        for value in ({'9434765870': 1}, ['9434765870'], ('9434765870',), {'9434765870'}):
            with self.subTest(value=value):
                self.assertIs(nhs.is_valid(value), True)
        for value in ('9434765870', '9999999999', '0000000000', '1111111111', '1234567881', '1000000001'):
            with self.subTest(value=value):
                self.assertEqual(nhs.validate(value), value)
        for value, want in (('943 476 5870', '9434765870'), ('943-476-5870', '9434765870'), ('999 999 9999', '9999999999'), ('-9434765870', '9434765870'), (' 9434765870', '9434765870'), ('9434765870 ', '9434765870'), ('9434765870\n', '9434765870'), ('9434765870\r\n', '9434765870'), ('9434765870\t', '9434765870'), ('\t9434765870', '9434765870'), ('943476587\u00a00', '9434765870'), ('943\u20134765870', '9434765870'), ('943\u20144765870', '9434765870'), ('943\u22124765870', '9434765870'), ('943\u20034765870', '9434765870'), ('943\u20094765870', '9434765870'), ('\uff19\uff14\uff13\uff14\uff17\uff16\uff15\uff18\uff17\uff10', '9434765870'), ('943476587\uff10', '9434765870'), ('9434765870-', '9434765870'), (['9434765870'], '9434765870'), (('9434765870',), '9434765870'), ({'9434765870'}, '9434765870'), ({'9434765870': 1}, '9434765870')):
            with self.subTest(value=value):
                self.assertEqual(nhs.validate(value), want)
        for error, value in ((InvalidChecksum, '9434765871'), (InvalidChecksum, '9434765879'), (InvalidChecksum, '9999999998'), (InvalidChecksum, '0000000060'), (InvalidChecksum, '0000000061'), (InvalidChecksum, '0000000069'), (InvalidFormat, ''), (InvalidFormat, '943476587A'), (InvalidFormat, '943476587a'), (InvalidFormat, 'A434765870'), (InvalidFormat, '9434765870X'), (InvalidFormat, '943.476.5870'), (InvalidFormat, '943:476:5870'), (InvalidFormat, '943_476_5870'), (InvalidFormat, '943/476/5870'), (InvalidFormat, '943=476=5870'), (InvalidFormat, '9434765870\x00'), (InvalidFormat, '943476587\x00'), (InvalidFormat, '9434765870\u200b'), (InvalidFormat, '943476587\u200b0'), (InvalidFormat, '9434765870\n9'), (InvalidFormat, '94347658\n70'), (InvalidFormat, '+9434765870'), (InvalidFormat, None), (InvalidFormat, 123), (InvalidFormat, 9434765870), (InvalidFormat, 0), (InvalidFormat, 1.5), (InvalidFormat, True), (InvalidFormat, b'9434765870'), (InvalidFormat, {'a': 1}), (InvalidFormat, ['9434765870', 'X']), (InvalidFormat, [9434765870]), (InvalidLength, '943476587'), (InvalidLength, '94347658700'), (InvalidLength, '943476587000'), (InvalidLength, '94347658'), (InvalidLength, '943476587 '), (InvalidLength, '943476587-')):
            with self.subTest(value=value):
                self._raises_exact(error, lambda value=value: nhs.validate(value))
        self._raises_exact(TypeError, lambda: nhs.validate('9434765870', validate_check_digits=True))
        self._raises_exact(TypeError, lambda: nhs.is_valid('9434765871', validate_check_digits=False))
        for value, want in (('9434765870', 0), ('9999999999', 0), ('0000000000', 0), ('943476587', 2), ('9434765871', 1), ('', 0), ('1', 1), ('12', 4), ('94347658', 4), (b'9434765870', 0), (['9434765870'], 2)):
            with self.subTest(value=value):
                self.assertEqual(nhs.checksum(value), want)
        self._raises_exact(ValueError, lambda: nhs.checksum('943476587A'))
        self._raises_exact(TypeError, lambda: nhs.checksum(None))
        self._raises_exact(TypeError, lambda: nhs.checksum(123))
        self._raises_exact(TypeError, lambda: nhs.checksum(1.5))
        for value, want in (('9434765870', '943 476 5870'), ('943-476-5870', '943 476 5870'), ('943476587', '943 476 587'), ('94347658700', '943 476 58700'), ('943476587A', '943 476 587A'), ('', '  ')):
            with self.subTest(value=value):
                self.assertEqual(nhs.format(value), want)
        self.assertEqual(nhs.format('9434765870', '-'), '943-476-5870')
        self.assertEqual(nhs.format('9434765870', ''), '9434765870')
        self._raises_exact(InvalidFormat, lambda: nhs.format(None))
        self._raises_exact(InvalidFormat, lambda: nhs.format(123))
        for value, want in (('9434765870', '9434765870'), ('943-476-5870', '9434765870'), ('943 476 5870', '9434765870'), ('943.476.5870', '943.476.5870'), ('943:476:5870', '943:476:5870'), ('943_476_5870', '943_476_5870'), ('943/476/5870', '943/476/5870'), ('943=476=5870', '943=476=5870'), (' 9434765870 ', '9434765870'), ('9434765870\n', '9434765870'), ('9434765870\t', '9434765870'), ('943476587\u00a00', '9434765870'), ('943\u20134765870', '9434765870'), ('\uff19\uff14\uff13\uff14\uff17\uff16\uff15\uff18\uff17\uff10', '9434765870'), ('9434765870\u200b', '9434765870\u200b'), ('9434765870\x00', '9434765870\x00'), ('', ''), (['9434765870'], '9434765870')):
            with self.subTest(value=value):
                self.assertEqual(nhs.compact(value), want)
        self._raises_exact(InvalidFormat, lambda: nhs.compact(None))
        self._raises_exact(InvalidFormat, lambda: nhs.compact(123))
        self._raises_exact(InvalidFormat, lambda: nhs.compact(b'9434765870'))
        for value, deletechars, want in (('9434765870', '', '9434765870'), ('943 476 5870', '', '943 476 5870'), ('943 476 5870', ' -', '9434765870'), ('943-476-5870', ' -', '9434765870'), (' 9434765870 ', '', ' 9434765870 '), ('', '', '')):
            with self.subTest(value=value):
                self.assertEqual(nhs.clean(value, deletechars), want)
        self._raises_exact(InvalidFormat, lambda: nhs.clean(123))
        self.assertFalse(hasattr(nhs, 'calc_check_digit'))
        self.assertFalse(hasattr(nhs, 'get_birth_date'))
        self.assertFalse(hasattr(nhs, 'get_gender'))
        self.assertFalse(hasattr(nhs, 'regexp'))
        self.assertFalse(hasattr(nhs, 'nhs_regexp'))
        self.assertTrue(hasattr(nhs, 'format'))
        self.assertTrue(hasattr(nhs, 'checksum'))
        self.assertTrue(hasattr(nhs, 'clean'))
        self.assertTrue(hasattr(nhs, 'compact'))
        self.assertTrue(hasattr(nhs, 'validate'))
        self.assertTrue(hasattr(nhs, 'is_valid'))
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))
        self.assertTrue(issubclass(InvalidChecksum, ValidationError))
        self.assertTrue(issubclass(InvalidComponent, ValidationError))
        self.assertTrue(issubclass(InvalidFormat, ValidationError))
        self.assertIn('NHS (United Kingdom National Health Service', nhs.__doc__)
        self.assertEqual(nhs.validate('943-476-5870'), '9434765870')
        try:
            from stdnum.gb import utr, vat, sedol, upn
            from stdnum.pt import nif as pt_nif
            from stdnum.fr import nif as fr_nif
            from stdnum.dz import nif as dz_nif
            from stdnum.es import dni, nif, nie, cif, cae, ccc, cups, iban, postal_code, referenciacatastral
            from stdnum.ar import dni as ar_dni
            from stdnum.se import personnummer as pn
            from stdnum.pl import nip, regon, pesel
            from stdnum.br import cpf, cnpj
            from stdnum.it import codicefiscale as cf, iva
            from stdnum.nl import bsn
            from stdnum.mx import curp, rfc
            from stdnum.fr import siren, siret
            from stdnum import luhn, isin, isni, lei, ean, bic, issn, isbn
            from stdnum import iban as std_iban
        except ImportError:
            return
        self.assertEqual(utr.validate('1955839661'), '1955839661')
        self.assertEqual(utr.validate('1234567895'), '1234567895')
        self.assertEqual(utr.validate('9999999999'), '9999999999')
        self._raises_exact(InvalidChecksum, lambda: utr.validate('9434765870'))
        self._raises_exact(InvalidChecksum, lambda: utr.validate('943 476 5870'))
        self.assertIs(utr.is_valid('9434765870'), False)
        self.assertTrue(hasattr(utr, 'calc_check_digit'))
        self.assertEqual(vat.validate('GB980780684'), '980780684')
        self.assertEqual(vat.validate('GB 980 7806 84'), '980780684')
        self._raises_exact(InvalidLength, lambda: vat.validate('9434765870'))
        self._raises_exact(InvalidLength, lambda: vat.validate('9999999999'))
        self.assertIs(vat.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: sedol.validate('9434765870'))
        self.assertIs(sedol.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: upn.validate('9434765870'))
        self.assertIs(upn.is_valid('9434765870'), False)
        self.assertEqual(pt_nif.validate('123456789'), '123456789')
        self._raises_exact(InvalidLength, lambda: pt_nif.validate('9434765870'))
        self.assertIs(pt_nif.is_valid('9434765870'), False)
        self.assertEqual(fr_nif.validate('3023217600053'), '3023217600053')
        self._raises_exact(InvalidComponent, lambda: fr_nif.validate('9434765870'))
        self.assertIs(fr_nif.is_valid('9434765870'), False)
        self.assertEqual(dz_nif.validate('123456789012345'), '123456789012345')
        self._raises_exact(InvalidLength, lambda: dz_nif.validate('9434765870'))
        self.assertIs(dz_nif.is_valid('9434765870'), False)
        self.assertEqual(dni.validate('12345678Z'), '12345678Z')
        self._raises_exact(InvalidLength, lambda: dni.validate('9434765870'))
        self.assertIs(dni.is_valid('9434765870'), False)
        self.assertEqual(nif.validate('12345678Z'), '12345678Z')
        self._raises_exact(InvalidLength, lambda: nif.validate('9434765870'))
        self.assertEqual(nie.validate('X2482300W'), 'X2482300W')
        self._raises_exact(InvalidFormat, lambda: nie.validate('9434765870'))
        self.assertEqual(cif.validate('B64717838'), 'B64717838')
        self._raises_exact(InvalidLength, lambda: cif.validate('9434765870'))
        for mod in (cae, ccc, cups, postal_code, referenciacatastral):
            with self.subTest(mod=mod.__name__):
                self._raises_exact(InvalidLength, lambda mod=mod: mod.validate('9434765870'))
                self.assertIs(mod.is_valid('9434765870'), False)
        self._raises_exact(InvalidChecksum, lambda: iban.validate('9434765870'))
        self.assertIs(iban.is_valid('9434765870'), False)
        self.assertEqual(ar_dni.validate('12345678'), '12345678')
        self.assertEqual(ar_dni.validate('1234567'), '1234567')
        self._raises_exact(InvalidLength, lambda: ar_dni.validate('9434765870'))
        self.assertIs(ar_dni.is_valid('9434765870'), False)
        self.assertEqual(pn.validate('880320-0016'), '880320-0016')
        self._raises_exact(InvalidComponent, lambda: pn.validate('9434765870'))
        self.assertIs(pn.is_valid('9434765870'), False)
        self._raises_exact(InvalidChecksum, lambda: nip.validate('9434765870'))
        self.assertIs(nip.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: regon.validate('9434765870'))
        self.assertIs(regon.is_valid('9434765870'), False)
        self.assertEqual(cpf.validate('11144477735'), '11144477735')
        self._raises_exact(InvalidChecksum, lambda: cpf.validate('11144477736'))
        self._raises_exact(InvalidLength, lambda: cpf.validate('1114447773'))
        self._raises_exact(InvalidLength, lambda: cpf.validate('9434765870'))
        self.assertIs(cpf.is_valid('9434765870'), False)
        self.assertEqual(cpf._calc_check_digits('111444777'), '35')
        self.assertFalse(hasattr(cpf, 'calc_check_digits'))
        self.assertEqual(cnpj.validate('11222333000181'), '11222333000181')
        self._raises_exact(InvalidChecksum, lambda: cnpj.validate('11222333000182'))
        self._raises_exact(InvalidLength, lambda: cnpj.validate('1122233300018'))
        self._raises_exact(InvalidLength, lambda: cnpj.validate('9434765870'))
        self.assertIs(cnpj.is_valid('9434765870'), False)
        self.assertEqual(pesel.validate('44051401359'), '44051401359')
        self._raises_exact(InvalidChecksum, lambda: pesel.validate('44051401358'))
        self._raises_exact(InvalidLength, lambda: pesel.validate('4405140135'))
        self._raises_exact(InvalidLength, lambda: pesel.validate('9434765870'))
        self.assertIs(pesel.is_valid('9434765870'), False)
        self.assertEqual(cf.validate('RCCMNL83S18D969H'), 'RCCMNL83S18D969H')
        self.assertEqual(cf.validate('RSSMRA80A15H501I'), 'RSSMRA80A15H501I')
        self._raises_exact(InvalidLength, lambda: cf.validate('9434765870'))
        self.assertIs(cf.is_valid('9434765870'), False)
        self.assertEqual(bsn.validate('111222333'), '111222333')
        self._raises_exact(InvalidChecksum, lambda: bsn.validate('111222334'))
        self._raises_exact(InvalidLength, lambda: bsn.validate('9434765870'))
        self.assertIs(bsn.is_valid('9434765870'), False)
        self.assertEqual(curp.validate('BOXW310820HNERXN09'), 'BOXW310820HNERXN09')
        self._raises_exact(InvalidLength, lambda: curp.validate('9434765870'))
        self.assertIs(curp.is_valid('9434765870'), False)
        self.assertEqual(rfc.validate('GODE561231GR8'), 'GODE561231GR8')
        self._raises_exact(InvalidFormat, lambda: rfc.validate('9434765870'))
        self.assertIs(rfc.is_valid('9434765870'), False)
        self.assertEqual(iva.validate('07643520567'), '07643520567')
        self._raises_exact(InvalidLength, lambda: iva.validate('9434765870'))
        self.assertIs(iva.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: isin.validate('9434765870'))
        self.assertIs(isin.is_valid('9434765870'), False)
        self.assertEqual(isbn.validate('9434765870'), '9434765870')
        self.assertIs(isbn.is_valid('9434765870'), True)
        self._raises_exact(InvalidChecksum, lambda: isbn.validate('9434765871'))
        self.assertIs(isbn.is_valid('9434765871'), False)
        self.assertEqual(siren.validate('732829320'), '732829320')
        self._raises_exact(InvalidLength, lambda: siren.validate('9434765870'))
        self.assertIs(siren.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: siret.validate('9434765870'))
        self.assertIs(siret.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: isni.validate('9434765870'))
        self.assertIs(isni.is_valid('9434765870'), False)
        self._raises_exact(InvalidChecksum, lambda: lei.validate('9434765870'))
        self.assertIs(lei.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: ean.validate('9434765870'))
        self.assertIs(ean.is_valid('9434765870'), False)
        self._raises_exact(InvalidChecksum, lambda: std_iban.validate('9434765870'))
        self.assertIs(std_iban.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: bic.validate('9434765870'))
        self.assertIs(bic.is_valid('9434765870'), False)
        self._raises_exact(InvalidLength, lambda: issn.validate('9434765870'))
        self.assertIs(issn.is_valid('9434765870'), False)
        self._raises_exact(InvalidChecksum, lambda: luhn.validate('9434765870'))
        self._raises_exact(InvalidChecksum, lambda: luhn.validate('1234567881'))
        self.assertEqual(luhn.validate('9999999999'), '9999999999')
        self.assertEqual(luhn.validate('0000000000'), '0000000000')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from example import ' + name + ' as v\nv(x)'))
                self.assertTrue(evidence('from package import ' + name + '\n' + name + '(x)'))
                self.assertTrue(evidence('x = thing()\nx.' + name + '(v)'))
                self.assertFalse(evidence(name + '(v)'))
                self.assertFalse(evidence('from package import ' + name + '\ndef ' + name + '(x): pass\n' + name + '(v)'))
                self.assertIn(name.replace('_', ' '), YES)
        gap = sorted(set(p.replace(' ', '_') for p in YES) - set(GENERIC_NAMES))
        self.assertEqual(len(gap), 26)
        for name in gap:
            with self.subTest(name=name):
                self.assertFalse(evidence('x.' + name + '(v)'))
        for name in ('nhs', 'is_valid', 'validate', 'compact', 'clean', 'checksum', 'format'):
            with self.subTest(name=name):
                self.assertFalse(evidence(name + '(v)'))
                self.assertFalse(evidence('obj.' + name + '(v)'))
        for name in ('compact', 'clean', 'checksum', 'format'):
            with self.subTest(name=name):
                self.assertFalse(evidence('from stdnum.gb.nhs import ' + name + '\n' + name + '(x)'))
        try:
            import validators
            from validators import ValidationError
        except ImportError:
            validators = None
        if validators is not None:
            self.assertFalse(hasattr(validators, 'nhs'))
            self.assertFalse(hasattr(validators, 'gb_nhs'))
            self.assertIsInstance(validators.es_nif('9434765870'), ValidationError)
            self.assertIs(validators.es_nif('12345678Z'), True)
            self.assertIsInstance(validators.es_nie('9434765870'), ValidationError)
            self.assertFalse(bool(validators.isin('9434765870')))
            self.assertFalse(bool(validators.iban('9434765870')))
        try:
            import idutils
        except ImportError:
            idutils = None
        if idutils is not None:
            self.assertFalse(hasattr(idutils, 'is_nhs'))
            self.assertTrue(idutils.is_isbn('9434765870'))
            self.assertTrue(idutils.is_isbn10('9434765870'))
            self.assertEqual(idutils.is_pmid('9434765870').span(), (0, 10))
            self.assertTrue(idutils.is_viaf('943476587'))
            self.assertFalse(idutils.is_viaf('9434765870'))
            self.assertIsNone(idutils.is_gnd('9434765870'))
            self.assertEqual(idutils.is_gnd('1234567881').span(), (0, 10))
            self.assertEqual(idutils.is_gnd('943-476-5870').span(), (0, 5))
            self.assertIsNone(idutils.is_handle('9434765870'))
            self.assertFalse(idutils.is_rfc3987_iri('9434765870'))
            self.assertFalse(idutils.is_rfc3987_ipath_absolute('9434765870'))
            self.assertIsNone(idutils.is_ror('9434765870'))
            self.assertEqual(idutils.normalize_pid('9434765870', 'nhs'), '9434765870')
            self.assertEqual(idutils.normalize_pid('9434765870', 'gb_nhs'), '9434765870')
            self.assertEqual(idutils.to_url('9434765870', 'nhs'), '')
            self.assertEqual(idutils.to_url('9434765870', 'gb_nhs'), '')
            self.assertEqual(idutils.detect_identifier_schemes('9434765870'), ['isbn'])
            self.assertEqual(idutils.detect_identifier_schemes('9434765871'), ['pmid'])
            self.assertEqual(idutils.detect_identifier_schemes('943476587'), ['pmid'])
            self.assertEqual(idutils.detect_identifier_schemes(''), [])
        try:
            import stdnum.gb.nhs  # noqa: F401
        except ImportError:
            return
        def fresh(code):
            return subprocess.run([sys.executable, '-c', code], capture_output=True, text=True)
        self.assertEqual(fresh('from stdnum import gb\nprint(hasattr(gb, "nhs"))').stdout.strip(), 'False')
        self.assertEqual(fresh('import stdnum.gb\nprint(hasattr(stdnum.gb, "nhs"))').stdout.strip(), 'False')
        self.assertEqual(fresh('import stdnum\nprint(hasattr(stdnum, "gb"))').stdout.strip(), 'False')
        self.assertEqual(fresh('import stdnum.gb.nhs\nprint(hasattr(stdnum.gb.nhs, "validate"))').stdout.strip(), 'True')
        self.assertEqual(fresh('from stdnum import gb\nimport stdnum.gb.nhs\nprint(gb.nhs is stdnum.gb.nhs)').stdout.strip(), 'True')

    def test_not_evidence(self):
        for module, names in (('stdnum.gb.nhs', 'compact clean checksum format calc_check_digit get_birth_date get_gender regexp nhs_regexp'), ('stdnum.gb.utr', 'validate is_valid calc_check_digit'), ('stdnum.gb.vat', 'validate is_valid checksum format'), ('stdnum.gb.sedol', 'validate is_valid calc_check_digit to_isin'), ('stdnum.gb.upn', 'validate is_valid calc_check_digit'), ('stdnum.es.dni', 'validate is_valid'), ('stdnum.es.nif', 'validate is_valid'), ('stdnum.es.nie', 'validate is_valid'), ('stdnum.es.cif', 'validate is_valid'), ('stdnum.es.cae', 'validate is_valid'), ('stdnum.es.ccc', 'validate is_valid'), ('stdnum.es.cups', 'validate is_valid'), ('stdnum.es.iban', 'validate is_valid'), ('stdnum.es.postal_code', 'validate is_valid'), ('stdnum.es.referenciacatastral', 'validate is_valid'), ('stdnum.ar.dni', 'validate is_valid'), ('stdnum.pt.nif', 'validate is_valid'), ('stdnum.fr.nif', 'validate is_valid'), ('stdnum.dz.nif', 'validate is_valid'), ('stdnum.se.personnummer', 'validate is_valid'), ('stdnum.pl.nip', 'validate is_valid'), ('stdnum.pl.regon', 'validate is_valid'), ('stdnum.br.cpf', 'validate is_valid _calc_check_digits'), ('stdnum.br.cpf', 'validate is_valid _calc_check_digits compact format'), ('stdnum.br.cnpj', 'validate is_valid calc_check_digits compact format'), ('stdnum.pl.pesel', 'validate is_valid calc_check_digit compact get_birth_date get_gender'), ('stdnum.it.codicefiscale', 'validate is_valid calc_check_digit compact get_birth_date get_gender'), ('stdnum.nl.bsn', 'validate is_valid checksum compact format'), ('stdnum.mx.curp', 'validate is_valid calc_check_digit compact clean get_birth_date get_gender'), ('stdnum.mx.rfc', 'validate is_valid calc_check_digit format compact'), ('stdnum.isin', 'validate is_valid from_natid'), ('stdnum.isbn', 'validate is_valid'), ('stdnum.fr.siren', 'validate is_valid'), ('stdnum.fr.siret', 'validate is_valid'), ('stdnum.isni', 'validate is_valid'), ('stdnum.lei', 'validate is_valid'), ('stdnum.ean', 'validate is_valid'), ('stdnum.iban', 'validate is_valid'), ('stdnum.bic', 'validate is_valid'), ('stdnum.issn', 'validate is_valid'), ('stdnum.se.orgnr', 'validate is_valid'), ('stdnum.se.vat', 'validate is_valid'), ('stdnum.se.postnummer', 'validate is_valid'), ('stdnum.dk.cpr', 'validate is_valid'), ('stdnum.it.iva', 'validate is_valid'), ('stdnum.luhn', 'validate is_valid calc_check_digit'), ('validators', 'es_nif es_nie isin'), ('idutils', 'is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid'), ('idutils', 'is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid is_ror'), ('re', 'match search fullmatch')):
            for name in names.split():
                with self.subTest(module=module, name=name):
                    self.assertFalse(evidence('import ' + module + ' as x\nx.' + name + '(value)'))
        for source in ('# x.validate_nhs(v)', '"x.validate_nhs(v)"', '"from stdnum.gb.nhs import validate"', 'from stdnum.gb.nhs import compact\ncompact(x)', 'from stdnum.gb.nhs import clean\nclean(x)', 'from stdnum.gb.nhs import checksum\nchecksum(x)', 'from stdnum.gb.nhs import format\nformat(x)', 'from stdnum.gb.nhs import calc_check_digit\ncalc_check_digit(x)', 'from stdnum.gb.nhs import get_birth_date\nget_birth_date(x)', 'from stdnum.gb.nhs import get_gender\nget_gender(x)', 'nhs(x)', 'def validate_nhs(x): pass\nvalidate_nhs(x)', 'len(x) == 10', 'x.isdigit()', 'lookup(x)', 'generate(x)', 'import subprocess\nsubprocess.run([])', 'def broken(:', 'import stdnum.gb.nhs', 'from stdnum.gb.nhs import validate\nvalidate'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            import idutils
        except ImportError:
            idutils = None
        if idutils is not None:
            self.assertEqual(idutils.is_pmid('9434765870').span(), (0, 10))
            self.assertIs(idutils.is_isbn('9434765870'), True)
            self.assertIs(idutils.is_isbn10('9434765870'), True)
            self.assertIs(idutils.is_viaf('943476587'), True)
            self.assertIsNone(idutils.is_gnd('9434765870'))
            self.assertEqual(idutils.is_gnd('1234567881').span(), (0, 10))
            self.assertIsNone(idutils.is_handle('9434765870'))
            self.assertIs(idutils.is_rfc3987_iri('9434765870'), False)
            self.assertIsNone(idutils.is_email('9434765870'))
            self.assertIs(idutils.is_url('9434765870'), False)
            self.assertIs(idutils.is_urn('9434765870'), False)
            self.assertIs(idutils.is_lsid('9434765870'), False)
        try:
            import stdnum.mx  # noqa: F401
        except ImportError:
            pass
        else:
            with self.assertRaises(ModuleNotFoundError):
                __import__('stdnum.mx.vat')
            with self.assertRaises(ModuleNotFoundError):
                __import__('stdnum.mx.vat', fromlist=['validate'])
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'a.py').write_text('from stdnum.gb.nhs import validate')
            (p / 'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])
            (p / 'tests').mkdir()
            (p / 'tests' / 'test_x.py').write_text('from stdnum.gb.nhs import validate\nvalidate(x)')
            result = audit(p)
            self.assertTrue(result['test_evidence'])
            self.assertFalse(result['production_evidence'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'nhs_validation_claim_audit'] + list(args), capture_output=True, text=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/nonexistent/path').returncode, 1)
        self.assertEqual(run('audit', '--fail-on', 'HIGH').returncode, 1)
        self.assertEqual(run('bogus').returncode, 1)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'docs').mkdir()
            (p / 'docs' / 'a.md').write_text('validate nhs')
            self.assertEqual(run('audit', tmp).returncode, 2)
            self.assertEqual(run('audit', tmp, '--ignore', 'docs').returncode, 0)
            self.assertEqual(len(json.loads(run('audit', tmp, '--json').stdout)['findings']), 1)
            self.assertIn('Documents: ', run('audit', tmp, '--verbose').stdout)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'README.md').write_text('validate nhs')
            (p / 'tests').mkdir()
            (p / 'tests' / 'test_x.py').write_text('from stdnum.gb.nhs import validate\nvalidate(x)')
            self.assertEqual(run('audit', tmp, '--fail-on', 'high').returncode, 0)
            self.assertEqual(run('audit', tmp, '--fail-on', 'medium').returncode, 2)
            findings = json.loads(run('audit', tmp, '--json', '--fail-on', 'medium').stdout)['findings']
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]['severity'], 'MEDIUM')
            self.assertEqual(findings[0]['id'], 'documented-nhs-validation-claim-false')
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / 'README.md').write_text('documented no nhs validation claim false')
            (p / 'a.py').write_text('from stdnum.gb.nhs import validate\nvalidate(x)')
            self.assertEqual(run('audit', tmp).returncode, 2)
            findings = json.loads(run('audit', tmp, '--json').stdout)['findings']
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]['severity'], 'HIGH')
            self.assertEqual(findings[0]['id'], 'documented-no-nhs-validation-claim-false')
        script = shutil.which('nhs-validation-claim-audit')
        if script:
            self.assertEqual(subprocess.run([script, '--version'], capture_output=True, text=True).stdout.strip(), '0.1.0')
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(run('audit', str(root)).returncode, 0)
        readme = (root / 'README.md').read_text()
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('the phrase', readme)
        self.assertNotIn('a tool that', readme)


if __name__ == '__main__':
    unittest.main()
