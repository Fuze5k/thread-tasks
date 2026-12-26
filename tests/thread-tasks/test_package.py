import json
from pathlib import Path
import runpy
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins/thread-tasks"


class Package(unittest.TestCase):
    def test_installation(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        entry = next(item for item in catalog["plugins"] if item["name"] == "thread-tasks")
        self.assertEqual(ROOT / entry["source"]["path"], PLUGIN)
        base = json.loads((PLUGIN / "plugin.json").read_text())
        overlay = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
        for field in ("name", "version", "license", "author", "repository"):
            self.assertEqual(base[field], overlay[field])
        self.assertEqual(base["extensions"]["com.openai"]["interface"], overlay["interface"])
        self.assertEqual(overlay["interface"]["category"], entry["category"])
        self.assertTrue((PLUGIN / overlay["interface"]["logo"]).is_file())
        servers = json.loads((PLUGIN / "mcp.json").read_text())["mcpServers"]
        self.assertEqual(list(servers), ["thread_tasks"])
        self.assertEqual(servers["thread_tasks"]["type"], "stdio")
        self.assertEqual(servers["thread_tasks"]["args"], ["-I", "-B", "${PLUGIN_ROOT}/server.py"])

    def test_archive(self):
        build = runpy.run_path(str(Path(__file__).with_name("package_plugin.py")))["build"]
        with tempfile.TemporaryDirectory() as temp:
            archive = build(Path(temp))
            first = archive.read_bytes()
            self.assertEqual(first, build(Path(temp)).read_bytes())
            with ZipFile(archive) as package:
                self.assertIsNone(package.testzip())
                files = sorted(f.relative_to(PLUGIN).as_posix() for f in PLUGIN.rglob("*")
                               if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store")
                self.assertEqual(package.namelist(), files)
                for name in files:
                    if name.endswith(".png"):
                        continue
                    text = package.read(name).decode("utf-8")
                    self.assertNotRegex(text, r"[\u0400-\u04ff]|/Users/|/home/|localhost|127\.0\.0\.1")
