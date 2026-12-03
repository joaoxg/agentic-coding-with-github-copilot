import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("01_transcribe.py")
spec = importlib.util.spec_from_file_location("transcribe_script", SCRIPT)
transcribe_script = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transcribe_script)


class TranscribeTests(unittest.TestCase):
    def test_reads_bounded_chunks(self):
        class BoundedSource(io.BytesIO):
            def read(self, size=-1):
                if size != transcribe_script.CHUNK_SIZE:
                    raise AssertionError("read must use the fixed chunk size")
                return super().read(size)

        data = b"T" * (transcribe_script.CHUNK_SIZE + 1) + b"t\r\n"
        destination = io.BytesIO()
        transcribe_script.transcribe(BoundedSource(data), destination)
        self.assertEqual(destination.getvalue(), data.replace(b"T", b"U"))

    def test_cli_preserves_plain_text_and_empty_files(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "dna.txt"
            destination = Path(directory) / "rna.txt"
            for data in (b"ATt\r\nT\n", b"", b"T" * (65536 + 2)):
                with self.subTest(length=len(data)):
                    source.write_bytes(data)
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), str(source), str(destination)],
                        capture_output=True,
                        check=False,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(destination.read_bytes(), data.replace(b"T", b"U"))

    def test_same_file_is_not_truncated(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "dna.txt"
            alias = Path(directory) / "alias.txt"
            source.write_bytes(b"ATT")
            alias.hardlink_to(source)
            for output in (source, alias):
                with self.subTest(output=output):
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), str(source), str(output)],
                        capture_output=True,
                        check=False,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(source.read_bytes(), b"ATT")

    def test_missing_input_does_not_overwrite_output(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "missing.txt"
            destination = Path(directory) / "existing.txt"
            destination.write_bytes(b"keep")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(source), str(destination)],
                capture_output=True,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(destination.read_bytes(), b"keep")


if __name__ == "__main__":
    unittest.main()
