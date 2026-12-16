import unittest

from tools.create_id import CreateId
from tools.dispatcher_files import audio_key


class TestCreateId(unittest.TestCase):

    def test_locked_gate(self):
        self.assertEqual(CreateId.get_id('rh_mnh_61'), 2474272070)
        self.assertEqual(CreateId.get_int_id('RH_MNH_61'), '2474272070')
        self.assertEqual(CreateId.get_hex_id('rh_mnh_61'), '0x937a6546')
        self.assertEqual(CreateId.run_command('rh_mnh_61'), [
            '2474272070', '0x937a6546', '"rh_mnh_61"\r\n'
        ])

    def test_audio_ids(self):
        self.assertEqual(CreateId.get_audio_id('nn_hbr2_help1'), '0xAAC5404A')
        self.assertEqual(CreateId.get_audio_id('hello+world'), '0x92D5DF07')
        self.assertEqual(audio_key('unused', 'NN_HBR2_HELP1'), '0xaac5404a')

    def test_location(self):
        self.assertEqual(CreateId.get_id('li01_01_base/Bar'), 2729128783)
        self.assertEqual(CreateId.get_id('LI01_01_BASE/BAR'), 2729128783)
        self.assertEqual(CreateId.get_id('test/x/y'), 3166635136)

    def test_nickname_length(self):
        self.assertEqual(CreateId.get_id(''), 0x80000000)
        self.assertEqual(CreateId.get_id('a' * 255 + 'b'), CreateId.get_id('a' * 255))
