# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_plan(self):
        self.assertEqual(run(E)["frames"],2)
    def test_invalid(self):
        self.assertRaises(ValueError,run,dict(E,start=0))
    def test_crc(self):
        from core import png_size;self.assertRaises(ValueError,png_size,b"bad")
    def test_missing(self):
        from core import audit
        with tempfile.TemporaryDirectory() as d:self.assertEqual(audit(E,d)["frames"][0]["status"],"missing")
    def test_valid_png(self):
        from core import png_size
        import struct,zlib
        def chunk(k,b):return struct.pack(">I",len(b))+k+b+struct.pack(">I",zlib.crc32(k+b)&0xffffffff)
        data=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",1,1,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(b"\x00\x00\x00\x00"))+chunk(b"IEND",b"")
        self.assertEqual(png_size(data),(1,1));self.assertRaises(ValueError,png_size,data[:-1])
    def test_corrupt_file(self):
        from core import audit
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"frame-000001.png").write_bytes(b"bad");self.assertEqual(audit(E,d)["frames"][0]["status"],"invalid_png")
    def test_hash(self):
        self.assertRaises(ValueError,run,dict(E,sha256={"1":"bad"}))
    def test_range(self):
        self.assertRaises(ValueError,run,dict(E,end=2000))
