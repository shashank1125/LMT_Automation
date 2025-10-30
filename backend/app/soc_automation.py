import httpx
import time
from typing import List, Tuple, Dict
from pathlib import Path
from PIL import Image

# Map your menu navigation actions to SoC remote codes (update this with actual codes)
ACTION_CODES = {
    'up':    'KEY_UP',
    'down':  'KEY_DOWN',
    'left':  'KEY_LEFT',
    'right': 'KEY_RIGHT',
    'enter': 'KEY_ENTER',
    # Add more if your SoC supports additional commands
}

SOC_CONTROL_ENDPOINT = '/api/remote'  # TODO: Update to real endpoint if needed.


def connect_to_soc(ip_address: str) -> bool:
    """Check if the SoC is reachable via HTTP."""
    try:
        url = f'http://{ip_address}:8080{SOC_CONTROL_ENDPOINT}'
        resp = httpx.get(url, timeout=2.0)
        return resp.is_success
    except Exception:
        return False


def send_action(ip_address: str, action: str):
    """Send a simulated remote control action to the SoC."""
    code = ACTION_CODES.get(action)
    if code is None:
        raise ValueError(f"Action '{action}' not supported.")
    payload = {'command': code}
    url = f'http://{ip_address}:8080{SOC_CONTROL_ENDPOINT}'
    try:
        resp = httpx.post(url, json=payload, timeout=2.0)
        if not resp.is_success:
            print(f"Warning: Action {action} ({code}) failed with status {resp.status_code}")
    except Exception as e:
        print(f"Exception during sending action: {e}")


def traverse_settings_menu(ip_address: str, token_action_map: Dict[str, List[str]], screenshot_dir: Path) -> List[Tuple[str, Path]]:
    """
    Traverse deep menu paths, letting user choose exactly when to capture by placing 'capture' in the Actions.
    Example: ['right', 'down', 'capture', 'enter', 'capture']
    Only triggers screenshot when 'capture' is found in the list.
    """
    results = []
    for token, actions in token_action_map.items():
        print(f"Traversing token '{token}' with actions {actions}")
        for idx, action in enumerate(actions):
            if action == 'capture':
                img_name = f"{token}_{idx}_capture.png"
                img_path = screenshot_dir / img_name
                capture_menu_popup(ip_address, img_path)
                print(f"Explicit CAPTURE at step {idx}: {img_path}")
                results.append((f"{token}|capture|{idx}", img_path))
            else:
                send_action(ip_address, action)
                time.sleep(0.7)  # UI update
                print(f"Sent action: {action}")
    return results


def capture_menu_popup(ip_address: str, save_path: Path) -> Path:
    # TODO: Update '/screenshot' if your SOC API endpoint differs
    url = f"http://{ip_address}/screenshot"
    response = httpx.get(url, timeout=10.0)
    if response.status_code == 200:
        with open(save_path, 'wb') as f:
            f.write(response.content)
        return save_path
    else:
        raise RuntimeError(f"SOC screenshot failed [{response.status_code}]: {response.text}")
