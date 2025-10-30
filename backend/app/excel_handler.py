import pandas as pd
from pathlib import Path
from typing import List, Dict, Optional

def load_excel(file_path: Path) -> pd.DataFrame:
    """Load Excel to DataFrame."""
    return pd.read_excel(file_path)

def get_tokens_from_excel(df: pd.DataFrame) -> List[str]:
    """Extract traversal tokens from Excel file as a list."""
    return df['Token'].tolist()

def get_language_codes(df: pd.DataFrame) -> List[str]:
    """Return the region/language codes from Excel."""
    return [col for col in df.columns if col not in ['Token', 'Menu Name']]

def mark_translation(df: pd.DataFrame, token: str, lang: str, result: str) -> pd.DataFrame:
    """Mark translation QA (OK/NG/NA) for a token-language pair."""
    df.loc[df['Token'] == token, lang] = result
    return df

def save_excel(df: pd.DataFrame, out_path: Path):
    df.to_excel(out_path, index=False)
