import unittest
from io import BytesIO
from pathlib import Path
from rig.source import verified
from rig.prepare import read_channel


class InputContract(unittest.TestCase):
    def test_archive_rejected_before_decompression(self):
        with self.assertRaises(ValueError):
            verified(Path(__file__))

    def test_malformed_sensors(self):
        for data in [b'1 '*59,b'1 '*60+b'\n2',b'1 '*59+b'nan']:
            with self.assertRaises(ValueError):
                list(read_channel(BytesIO(data),1,1))

    def test_rate_alignment(self):
        row=next(read_channel(BytesIO(b'3 4 '*300),10,1))
        self.assertEqual(row.shape,(60,10))
        self.assertTrue((row.mean(1)==3.5).all())
