
from pathlib import Path
import pandas as pd
from ..utils.config import settings

def read_csv(path: str | Path, **kwargs) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(p)
    return pd.read_csv(p, **kwargs)

def list_logs(dir_path: str | Path | None = None) -> list[Path]:
    base = Path(dir_path or settings.DATA_DIR) / "raw"
    base.mkdir(parents=True, exist_ok=True)
    return sorted([p for p in base.glob("**/*") if p.is_file()])
