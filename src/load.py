#!/usr/bin/env python3
import sys
from pathlib import Path

import pandas as pd


def load_dataframe(file_path: str) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    return pd.read_csv(path)

print("hello world")

def main() -> None:
    default_file = Path(__file__).resolve().parent.parent / "data" / "item_master.csv"
    target_file = sys.argv[1] if len(sys.argv) > 1 else str(default_file)

    df = load_dataframe(target_file)
    print(f"Loaded {len(df)} rows from {target_file}")
    print(df)


if __name__ == "__main__":
    main()
