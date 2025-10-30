from pathlib import Path
from app.excel_handler import load_excel, get_tokens_from_excel, get_language_codes, mark_translation, save_excel
from app.soc_automation import connect_to_soc, traverse_settings_menu
import os

def run_automation(excel_path: Path, soc_ip: str, output_excel: Path, screenshot_dir: Path):
    df = load_excel(excel_path)
    tokens = get_tokens_from_excel(df)
    languages = get_language_codes(df)

    if not connect_to_soc(soc_ip):
        raise RuntimeError('Failed to connect to SoC device')

    for lang in languages:
        lang_dir = screenshot_dir / lang
        os.makedirs(lang_dir, exist_ok=True)
        print(f"--- Traversing for language {lang}, storing screenshots in {lang_dir}")
        for idx, token in enumerate(tokens):
            # EXCEL must contain the steps column (e.g. Actions); fallback to sample here for demo
            if 'Actions' in df.columns:
                actions_raw = df.at[idx, 'Actions']
                if isinstance(actions_raw, str):
                    actions = [a.strip() for a in actions_raw.split(',')]
                else:
                    actions = []
            else:
                # DEMO: you can add lots of steps here for nested menus
                actions = ['right', 'down', 'enter']  # Fallback sample
                # TODO: add more custom actions per token for testing submenus
                # if token == 'Network_Settings': actions = [...]
            # You can edit/add more step lists here for deep nested tokens
            # Example: actions = ['right', 'down', ..., 'enter']
            traverse_settings_menu(soc_ip, {token: actions}, lang_dir)
            # TODO: mark translation OK/NG/NA in Excel here if implementing auto-QA
    save_excel(df, output_excel)
