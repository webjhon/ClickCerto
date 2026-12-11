#!/usr/bin/env python3
"""Valida a versao, o ZIP, o checksum e as referencias publicas do GVTOP."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.6.5"
ARCHIVE = ROOT / "downloads" / f"GVTOP-{VERSION}.zip"
EXPECTED_FILES = {
    "manifest.json", "contentScript.js", "icons.js", "favorites.js",
    "notes.js", "popup.js", "popup.html", "popup.css", "styles.css",
    "assets/gv-16.png", "assets/gv-32.png", "assets/gv-48.png",
    "assets/gv-128.png", "AUTHORS.md", "NOTICE.md", "INSTALL.md",
    "CHANGELOG.md", "README.md",
}


def main():
    assert ARCHIVE.is_file(), "ZIP de release ausente"
    metadata = json.loads((ROOT / "versao.json").read_text(encoding="utf-8"))
    assert metadata["versao"] == VERSION
    assert metadata["arquivo"] == f"downloads/GVTOP-{VERSION}.zip"
    assert metadata["atualizacao_automatica"] is False
    actual_hash = hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()
    checksum_file = (ROOT / "CHECKSUMS.txt").read_text(encoding="utf-8").strip()
    assert checksum_file == f"{actual_hash}  downloads/GVTOP-{VERSION}.zip", "Checksum nao confere"
    with zipfile.ZipFile(ARCHIVE) as z:
        assert set(z.namelist()) == EXPECTED_FILES, "Arquivos inesperados ou faltando no ZIP"
        assert z.testzip() is None, "Arquivo danificado dentro do ZIP"
        manifest = json.loads(z.read("manifest.json"))
        assert manifest["manifest_version"] == 3
        assert manifest["name"] == "GVTOP"
        assert manifest["version"] == VERSION
        script_files = [name for entry in manifest["content_scripts"] for name in entry.get("js", [])]
        assert script_files.index("favorites.js") < script_files.index("contentScript.js")
        assert "gvx_favorite_disciplines_v1" in z.read("favorites.js").decode("utf-8")
        assert "gvx_turma_notes_v1" in z.read("notes.js").decode("utf-8")
        assert f"const VERSION = '{VERSION}';" in z.read("contentScript.js").decode("utf-8")
        assert not any(name.startswith(("docs/", "scripts/", "tests/")) for name in z.namelist())
    for page in ("index.html", "guia.html", "ajuda.html", "atualizar.html", "instalar/01-baixar.html", "instalar/02-extrair.html"):
        text = (ROOT / page).read_text(encoding="utf-8")
        assert "Click-Certo-0.6.4.zip" not in text, f"Link de download antigo em {page}"
    guide = (ROOT / "guia.html").read_text(encoding="utf-8")
    assert 'id="favoritos"' in guide
    assert 'Click Certo' in guide, 'Site/guia deve conservar a identidade Click Certo' and "Minhas favoritas" in guide
    assert "GVTOP-0.6.5.zip" in (ROOT / "atualizar.html").read_text(encoding="utf-8")
    assert "GVTOP-0.6.5.zip" in (ROOT / "instalar/01-baixar.html").read_text(encoding="utf-8")
    print(f"OK: release {VERSION}, 18 arquivos, SHA256 {actual_hash}, guia e links atualizados.")


if __name__ == "__main__":
    main()
