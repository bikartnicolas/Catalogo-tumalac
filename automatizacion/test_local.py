import tempfile, unittest
from pathlib import Path
from unittest.mock import MagicMock
import actualizar as app


class Safety(unittest.TestCase):
    def test_drive(self):
        old = app.INITIAL
        new = dict(old, id="nuevo", name="nuevo.pdf")

        def metadata(m):
            return dict(
                m, parents=[app.FOLDER], trashed=False, mimeType="application/pdf"
            )

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            f = MagicMock()
            f.get.return_value.execute.return_value = dict(
                metadata(new), md5Checksum="incorrecto"
            )
            with self.assertRaises(ValueError):
                app.finish(f, root, old, new)
            f.update.assert_not_called()
            f.get.return_value.execute.side_effect = [metadata(new), metadata(old)]
            (root / "pendiente.json").touch()
            app.finish(f, root, old, new)
            f.update.assert_called_once_with(
                fileId=old["id"], body={"trashed": True}, fields="trashed"
            )
            self.assertTrue((root / "ultimo.json").exists())

    def test_centavos(self):
        self.assertEqual(app.money("1.235"), "1.24")
        self.assertEqual(len(app.codes), 1013)


if __name__ == "__main__":
    unittest.main()
