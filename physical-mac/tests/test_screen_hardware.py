"""Regression tests for the host metadata screen. They do not exercise Keccak computation."""
import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'physical-mac'))
from screen_result import hardware

SMOKE=ROOT/'results/runs/51987536319-2/results/physical-mac-kit'


class HardwareScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.host=json.loads((SMOKE/'smoke/01-W8-CPU_ONLY/host.json').read_text())
        cls.build=json.loads((SMOKE/'BUILD.json').read_text())

    def screen(self,**changes):
        host=copy.deepcopy(self.host);host.update(changes)
        hardware(host,{'lock_sha256':self.host['lock']},self.build)

    def rejected(self,key,value):
        with self.subTest(key=key,value=value),self.assertRaisesRegex(ValueError,'review required'):
            self.screen(**{key:value})

    def test_recorded_host_is_accepted(self):
        self.screen()

    def test_negative_cpufamily_is_accepted(self):
        self.screen(**{'hw.cpufamily':'-143893734'}) # reported by a physical Apple M5 Pro

    def test_positive_cpufamily_is_accepted(self):
        self.screen(**{'hw.cpufamily':'458787763'})

    def test_cpufamily_32_bit_limits_are_accepted(self):
        for value in (-2**31,0,2**31-1,2**31,2**32-1):
            with self.subTest(value=value):self.screen(**{'hw.cpufamily':str(value)})

    def test_cpufamily_outside_32_bits_is_rejected(self):
        for value in (-2**31-1,2**32,-2**32,10**10,-10**20):self.rejected('hw.cpufamily',str(value))

    def test_malformed_cpufamily_is_rejected(self):
        for value in ('-','--143893734','- 143893734','-143893734 ','-143893734\n','143893734-','-1438-93734','+143893734','-0x1f','-1.5','\u2212143893734',-143893734):
            self.rejected('hw.cpufamily',value)

    def test_negative_unrelated_fields_are_rejected(self):
        checked=[k for k in self.host if k.startswith('hw.') and k not in ('hw.cpufamily','hw.model')]
        self.assertIn('hw.memsize',checked);self.assertIn('hw.ncpu',checked)
        for key in checked:self.rejected(key,'-1')


if __name__=='__main__':unittest.main()
