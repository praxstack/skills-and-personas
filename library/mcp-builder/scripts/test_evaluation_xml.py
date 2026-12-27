import sys
import tempfile
import types
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

anthropic = types.ModuleType("anthropic")
setattr(anthropic, "Anthropic", object)
connections = types.ModuleType("connections")
setattr(connections, "create_connection", None)
sys.modules.setdefault("anthropic", anthropic)
sys.modules.setdefault("connections", connections)

from evaluation import parse_evaluation_file


class ParseEvaluationFileTests(unittest.TestCase):
    def parse_bytes(self, data: bytes):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "evaluation.xml"
            path.write_bytes(data)
            return parse_evaluation_file(path)

    def test_parses_bounded_utf8_xml(self):
        result = self.parse_bytes(
            b"<evaluation><qa_pair><question>q</question><answer>a</answer></qa_pair></evaluation>"
        )
        self.assertEqual(result, [{"question": "q", "answer": "a"}])

    def test_rejects_utf16_input(self):
        with self.assertRaises(UnicodeDecodeError):
            self.parse_bytes("<evaluation/>".encode("utf-16"))

    def test_rejects_dtd_and_entities(self):
        payload = b'<!DOCTYPE evaluation [<!ENTITY x "expanded">]><evaluation>&x;</evaluation>'
        with self.assertRaisesRegex(ValueError, "DTD and entity declarations"):
            self.parse_bytes(payload)

    def test_rejects_oversized_input(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            self.parse_bytes(b" " * (1024 * 1024 + 1))

    def test_malformed_xml_fails_closed(self):
        with self.assertRaises(ET.ParseError):
            self.parse_bytes(b"<evaluation>")


if __name__ == "__main__":
    unittest.main()
