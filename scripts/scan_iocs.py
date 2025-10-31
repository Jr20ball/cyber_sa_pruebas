
#!/usr/bin/env python
"""Escanea ficheros en data/raw en busca de IOCs simples y saca un reporte por pantalla."""
from pathlib import Path
from app.security.ioc import extract_iocs
from app.utils.config import settings

def main():
    base = Path(settings.DATA_DIR) / "raw"
    hits = {}
    for f in sorted(base.glob("**/*")):
        if f.is_file():
            try:
                text = f.read_text(errors="ignore")
            except Exception:
                continue
            iocs = extract_iocs(text)
            if any(iocs.values()):
                hits[str(f)] = iocs

    if not hits:
        print("Sin IOCs encontrados.")
        return

    for file, iocs in hits.items():
        print(f"== {file} ==")
        for kind, values in iocs.items():
            if values:
                print(f"  - {kind}: {', '.join(values[:10])}")
        print()

if __name__ == "__main__":
    main()
