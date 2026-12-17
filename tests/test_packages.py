import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build import ROOT, build, package_files
from mock_release import simulate


class Packages(unittest.TestCase):
    def test_build_keeps_canonical_skill_bytes_and_excludes_host_code(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            info = build(output=output)
            self.assertEqual(len(info["packages"]), 3)
            for package in info["packages"]:
                with ZipFile(output / package["file"]) as archive:
                    manifest = json.loads(archive.read("manifest.json"))
                    self.assertNotIn("plugin.json", archive.namelist())
                    self.assertFalse(any(".github/" in name for name in archive.namelist()))
                    for skill in manifest.get("agentSkills", []):
                        folder = skill["folder"]
                        source = ROOT / "plugins" / folder.split("/")[-1] / folder / "SKILL.md"
                        self.assertEqual(archive.read(folder + "/SKILL.md"), source.read_bytes())
                    for name, size in (("color.png", 192), ("outline.png", 32)):
                        self.assertEqual(int.from_bytes(archive.read(name)[16:20], "big"), size)
            self.assertFalse(simulate(output)["promotionAuthorized"])
            artifact = output / info["packages"][0]["file"]
            original = artifact.read_bytes()
            build(output=output)
            self.assertEqual(artifact.read_bytes(), original)
            artifact.write_bytes(original + b"changed")
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                simulate(output)

    def test_rejects_bad_references_and_version_drift(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            shutil.copytree(ROOT / "m365", root / "m365")
            shutil.copytree(ROOT / "plugins/clear-writing", root / "plugins/clear-writing")
            wrapper = root / "m365/clear-writing"
            manifest_file = wrapper / "manifest.json"
            manifest = json.loads(manifest_file.read_text())
            manifest["agentSkills"][0]["folder"] = "../outside"
            manifest_file.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "Unexpected canonical"):
                package_files(root, wrapper)
            manifest["agentSkills"][0]["folder"] = "skills/clear-writing"
            manifest["version"] = "9.0.0"
            manifest_file.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "Version mismatch"):
                package_files(root, wrapper)

    def test_mock_rejects_artifact_path_escape(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            (output / "build-info.json").write_text(json.dumps({
                "packages": [{"file": "../outside.zip"}]
            }))
            with self.assertRaisesRegex(ValueError, "Unsafe package path"):
                simulate(output)


if __name__ == "__main__":
    unittest.main()
