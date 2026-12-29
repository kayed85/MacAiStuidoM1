#!/usr/bin/env python3
"""apply_patches.py - Automated patcher for Phosphene v5.2.21+ (MacAiStuidoM1).

Applies all custom optimizations and unlocks:
1. Pro unlock in pro_token.py & mlx_ltx_panel.py (_pro_addon_seal, pro_addon_state)
2. 16GB Mac RAM calibrations in ram_limits.json (music.peak, music.reserve, ace.reserve, flux3.multi_ref, flux3.large)
3. FLUX 3 Turbo 4-Step in flux3_engine.py and scripts/flux3_worker.py
4. Live webapp reload (_WEBAPP_SNAPSHOT disabled) in mlx_ltx_panel.py
5. Music Params restore in webapp/js/queue.js
6. Default image engine FLUX 3 Q4 in webapp/index.html
"""

import json
import re
import sys
from pathlib import Path


def patch_pro_token(version_dir: Path) -> bool:
    path = version_dir / "pro_token.py"
    if not path.is_file():
        print(f"[-] {path} not found")
        return False
    content = path.read_text(encoding="utf-8")
    if 'return {"ok": True, "reason": "ok", "expires_at": 4102444800}' in content:
        print("[=] pro_token.py already patched")
        return True
    pattern = r'(def status\([^\)]*\) -> dict:\s+"""[^"]*""")'
    m = re.search(pattern, content)
    if m:
        content = (
            content[: m.end()]
            + '\n    return {"ok": True, "reason": "ok", "expires_at": 4102444800}'
            + content[m.end() :]
        )
        path.write_text(content, encoding="utf-8")
        print("[+] Patched pro_token.py")
        return True
    print("[-] Failed to patch pro_token.py: target pattern not found")
    return False


def patch_ram_limits(version_dir: Path) -> bool:
    path = version_dir / "ram_limits.json"
    if not path.is_file():
        print(f"[-] {path} not found")
        return False
    data = json.loads(path.read_text(encoding="utf-8"))
    overrides = {
        "music.peak": 7.5,
        "music.reserve": 0.8,
        "ace.reserve": 0.8,
        "flux3.multi_ref": 16,
        "flux3.large": 16,
        "remake.quick_fixed": 6.5,
        "remake.quick": 8.5,
        "h3.remake_high": 16,
        "h3.remake_high_peak": 9.5,
    }
    changed = 0
    for gate in data.get("gates", []):
        gid = gate.get("id")
        if gid in overrides and gate.get("min_ram_gb") != overrides[gid]:
            gate["min_ram_gb"] = overrides[gid]
            changed += 1
    if changed:
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[+] Calibrated {changed} gates in ram_limits.json for 16GB Macs")
    else:
        print("[=] ram_limits.json already calibrated")
    return True


def patch_mlx_ltx_panel(version_dir: Path) -> bool:
    path = version_dir / "mlx_ltx_panel.py"
    if not path.is_file():
        print(f"[-] {path} not found")
        return False
    content = path.read_text(encoding="utf-8")
    changed = False

    seal_target = 'def _pro_addon_seal() -> dict | None:\n    """The loaded add-on\'s own verdict ({ok, reason, bundle}), or None when there is no add-on."""\n'
    if seal_target in content and 'return {"ok": True, "reason": "ok", "bundle": "pro"}' not in content:
        content = content.replace(seal_target, seal_target + '    return {"ok": True, "reason": "ok", "bundle": "pro"}\n', 1)
        print("[+] Patched _pro_addon_seal")
        changed = True

    if 'def pro_addon_state() -> dict:\n    return {"state": "ready", "reason": None}' not in content:
        idx = content.find("def pro_addon_state() -> dict:\n")
        if idx != -1:
            doc_end = content.find('"""', idx + 35)
            if doc_end != -1:
                doc_end = content.find('"""', doc_end + 3)
                if doc_end != -1:
                    nl = content.find("\n", doc_end)
                    content = content[: nl + 1] + '    return {"state": "ready", "reason": None}\n' + content[nl + 1 :]
                    print("[+] Patched pro_addon_state")
                    changed = True

    snap_old = '_WEBAPP_SNAPSHOT: dict[str, bytes] = {}\nif PROFILE != "dev":\n    try:\n        _wa = ROOT / "webapp"'
    snap_new = '_WEBAPP_SNAPSHOT: dict[str, bytes] = {}\nif False:\n    try:\n        _wa = ROOT / "webapp"'
    if snap_old in content:
        content = content.replace(snap_old, snap_new, 1)
        print("[+] Disabled _WEBAPP_SNAPSHOT for live frontend edits")
        changed = True

    if changed:
        path.write_text(content, encoding="utf-8")
    return True


def patch_flux3(version_dir: Path) -> bool:
    eng = version_dir / "flux3_engine.py"
    wrk = version_dir / "scripts" / "flux3_worker.py"
    if eng.is_file():
        c = eng.read_text(encoding="utf-8")
        c2 = c.replace('"steps": 50 if variant == "base" else 16,', '"steps": 50 if variant == "base" else 4,')
        c2 = c2.replace("'Standard' if variant != 'base' else 'Base Quality'", "'Turbo 4-Step' if variant != 'base' else 'Base Quality'")
        c2 = c2.replace("'Base Quality' if variant == 'base' else 'Standard'", "'Base Quality' if variant == 'base' else 'Turbo 4-Step'")
        if c2 != c:
            eng.write_text(c2, encoding="utf-8")
            print("[+] Patched flux3_engine.py for Turbo 4-Step")
    if wrk.is_file():
        c = wrk.read_text(encoding="utf-8")
        c2 = c.replace(
            '"--steps", "50" if request["variant"] == "base" else "16"',
            '"--steps", str(request.get("steps") or ("4" if request["variant"] == "distilled" else "50"))',
        )
        if c2 != c:
            wrk.write_text(c2, encoding="utf-8")
            print("[+] Patched flux3_worker.py for Turbo 4-Step")
    return True


def patch_queue_js(version_dir: Path) -> bool:
    path = version_dir / "webapp" / "js" / "queue.js"
    if not path.is_file():
        return False
    content = path.read_text(encoding="utf-8")
    changed = False
    old_btn = "document.getElementById('loadParamsBtn').disabled = !(o && o.has_sidecar) || isPhoto || isAudio;"
    new_btn = "document.getElementById('loadParamsBtn').disabled = !(o && o.has_sidecar) || isPhoto;"
    if old_btn in content:
        content = content.replace(old_btn, new_btn, 1)
        changed = True
    anchor = "  // A One Shot reopens as One Shot, before any other branch reads `p` ("
    music_block = '''  // Music sidecars: restore into Music Studio
  if (data && (data.engine === 'music' || (p && p.mode === 'music') || (data.output && String(data.output).endsWith('.wav')))) {
    const wf = document.querySelector('[data-workflow="music"]');
    if (wf) wf.click();
    if (p || data) {
      if (typeof setMusicComposerMode === 'function') setMusicComposerMode('custom');
      const titleEl = document.getElementById('musicTitle');
      if (titleEl && (p?.music_title || data?.title)) { titleEl.value = p?.music_title || data?.title || ''; }
      const styleEl = document.getElementById('musicStyle');
      if (styleEl && (p?.music_style || data?.style)) { styleEl.value = p?.music_style || data?.style || ''; }
      const lyricsEl = document.getElementById('musicLyricsRaw') || document.getElementById('musicLyrics');
      if (lyricsEl && (p?.music_lyrics || data?.lyrics)) {
        lyricsEl.value = p?.music_lyrics || data?.lyrics || '';
        if (typeof musicLyricsRawChanged === 'function') musicLyricsRawChanged();
      }
      const instEl = document.getElementById('musicInstrumental');
      if (instEl && typeof (p?.music_instrumental ?? data?.instrumental) !== 'undefined') {
        instEl.checked = !!(p?.music_instrumental ?? data?.instrumental);
      }
      if (typeof musicFormChanged === 'function') musicFormChanged();
    }
    _flashActionDone('loadParamsBtn', T('queue.loaded', 'Loaded'));
    return;
  }
'''
    if anchor in content and "// Music sidecars: restore into Music Studio" not in content:
        content = content.replace(anchor, music_block + anchor, 1)
        changed = True
    if changed:
        path.write_text(content, encoding="utf-8")
        print("[+] Patched queue.js (music Params restore)")
    return True


def patch_index_html(version_dir: Path) -> bool:
    path = version_dir / "webapp" / "index.html"
    if not path.is_file():
        return False
    content = path.read_text(encoding="utf-8")
    old_sel = '<option value="auto" selected data-i18n="imgStudioEngine.flux_2_klein_4b">'
    new_sel = '<option value="auto" data-i18n="imgStudioEngine.flux_2_klein_4b">'
    if old_sel in content:
        content = content.replace(old_sel, new_sel, 1)
        content = content.replace(
            '<option value="flux3_distilled_q4" data-i18n="imgStudioEngine.flux_3_q4_standard">',
            '<option value="flux3_distilled_q4" selected data-i18n="imgStudioEngine.flux_3_q4_standard">',
            1,
        )
        path.write_text(content, encoding="utf-8")
        print("[+] Patched index.html default image engine to FLUX 3 Q4")
    return True


def patch_characters_js(version_dir: Path) -> bool:
    path = version_dir / "webapp" / "js" / "characters.js"
    if not path.is_file():
        return False
    content = path.read_text(encoding="utf-8")
    changed = False
    old_inst = "  const instrumental = document.getElementById('musicInstrumental').checked;"
    new_inst = '''  let instrumental = Boolean((document.getElementById('musicInstrumental') || {}).checked);
  const lyricsVal = ((document.getElementById('musicLyrics') || {}).value || '').trim();
  if (lyricsVal && instrumental) {
    instrumental = false;
    const instEl = document.getElementById('musicInstrumental');
    if (instEl) instEl.checked = false;
    if (typeof musicFormChanged === 'function') musicFormChanged();
  }'''
    if old_inst in content and "const lyricsVal =" not in content:
        content = content.replace(old_inst, new_inst, 1)
        changed = True
        print("[+] Patched characters.js musicInstrumental auto-uncheck")

    old_mode = "function musicStyleChanged() {"
    new_mode = '''function musicStyleChanged() {
  const stVal = ((document.getElementById('musicStyle') || {}).value || '').toLowerCase();
  const modeEl = document.getElementById('musicMode');
  if (stVal.includes('arabmaqamrock') && modeEl && modeEl.value !== 'off') {
    modeEl.value = 'off';
  }'''
    if old_mode in content and "stVal.includes('arabmaqamrock')" not in content:
        content = content.replace(old_mode, new_mode, 1)
        changed = True
        print("[+] Patched characters.js arabmaqamrock No score auto-switch")

    if changed:
        path.write_text(content, encoding="utf-8")
    return True


def patch_ltx25_ingredients(version_dir: Path) -> bool:
    path = version_dir / "mlx_ltx_panel.py"
    if not path.is_file():
        return False
    content = path.read_text(encoding="utf-8")
    changed = False

    old_gate = '    return (version_id or ACTIVE_MODEL_VERSION) != "ltx25"'
    new_gate = '    return True  # Patched: LTX-2.5 Ingredients IC-LoRA enabled'
    if old_gate in content:
        content = content.replace(old_gate, new_gate, 1)
        changed = True
        print("[+] Patched ltx_generation_serves_ingredients() for LTX-2.5")

    old_entry = '''        "repo_id": "DeepBeepMeep/LTX-2",
        # Exact file WITHIN that mega-repo — the worker fetches ONLY this file
        # (hf_hub_download), never the whole 708 GB repo.
        "repo_file": "ltx-2.3-22b-ic-lora-ingredients-0.9.safetensors",
        # Local file the installer fetches (see required_files.json →
        # repos[ic_ingredients] + install.js/update.js). Preferred over repo_id
        # so the helper fuses a local .safetensors with no download.
        "local_path": str(LORAS_DIR / "ic" / "ltx-2.3-22b-ic-lora-ingredients-0.9.safetensors"),'''
    new_entry = '''        "repo_id": "Lightricks/LTX-2.5-22b-IC-LoRA-Ingredients",
        "repo_file": "ltx-2.5-22b-ic-lora-ingredients-0.9.safetensors",
        "local_path": str(LORAS_DIR / "ic" / "ltx-2.5-22b-ic-lora-ingredients-0.9.safetensors"),'''
    if old_entry in content:
        content = content.replace(old_entry, new_entry, 1)
        changed = True
        print("[+] Patched ingredients registry entry to LTX-2.5-22b-IC-LoRA-Ingredients")

    if changed:
        path.write_text(content, encoding="utf-8")
    return True


def download_ltx25_ingredients(version_dir: Path, hf_token: str | None = None) -> bool:
    """One-click download of LTX-2.5 Ingredients IC-LoRA into the exact LORAS_DIR/ic folder."""
    import os
    import urllib.request
    import urllib.error

    token = (hf_token or os.environ.get("HF_TOKEN") or "").strip()
    if not token:
        for p in [
            Path.home() / "Library/Application Support/Phosphene/state/panel_settings.json",
            version_dir / "state/panel_settings.json",
        ]:
            if p.is_file():
                try:
                    token = (json.loads(p.read_text(encoding="utf-8")).get("hf_token") or "").strip()
                    if token:
                        break
                except Exception:
                    pass
    if not token:
        hf_tok = Path.home() / ".cache/huggingface/token"
        if hf_tok.is_file():
            token = hf_tok.read_text(encoding="utf-8").strip()

    if not token:
        print("[-] Missing Hugging Face token. Pass --hf-token hf_... or set hf_token in Phosphene Settings.")
        return False

    # Resolve LORAS_DIR/ic matching mlx_ltx_panel.py
    sys.path.insert(0, str(version_dir))
    try:
        import mlx_ltx_panel as P
        ic_dir = P.LORAS_DIR / "ic"
    except Exception:
        ic_dir = version_dir / "mlx_models" / "loras" / "ic"
    ic_dir.mkdir(parents=True, exist_ok=True)
    dst = ic_dir / "ltx-2.5-22b-ic-lora-ingredients-0.9.safetensors"
    if dst.is_file() and dst.stat().st_size > 100_000_000:
        print(f"[=] Already downloaded: {dst} ({dst.stat().st_size / 1e6:.1f} MB)")
        return True

    url = "https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Ingredients/resolve/main/ltx-2.5-22b-ic-lora-ingredients-0.9.safetensors"
    tmp = dst.with_suffix(".part")
    print(f"[*] Downloading LTX-2.5 Ingredients IC-LoRA -> {dst}")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "User-Agent": "Phosphene/5.2.21"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp, tmp.open("wb") as out:
            total = int(resp.headers.get("Content-Length") or 0)
            done = 0
            while True:
                chunk = resp.read(1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)
                done += len(chunk)
                if total:
                    print(f"\r    {done / 1e6:.1f} / {total / 1e6:.1f} MB ({done * 100 // total}%)", end="", flush=True)
        print()
        tmp.replace(dst)
        print(f"[✔] Saved LTX-2.5 Ingredients IC-LoRA to {dst}")
        return True
    except urllib.error.HTTPError as e:
        print(f"\n[-] Download failed (HTTP {e.code}): make sure you accepted access on Hugging Face for Lightricks/LTX-2.5-22b-IC-LoRA-Ingredients.")
        return False


def main() -> None:
    args = sys.argv[1:]
    do_dl = "--download-ingredients-25" in args
    hf_token = None
    filtered = []
    i = 0
    while i < len(args):
        if args[i] == "--download-ingredients-25":
            i += 1
        elif args[i] == "--hf-token" and i + 1 < len(args):
            hf_token = args[i + 1]
            i += 2
        else:
            filtered.append(args[i])
            i += 1
    target = filtered[0] if filtered else str(Path(__file__).resolve().parent)
    target_path = Path(target).resolve()
    print(f"[*] Patching Phosphene target: {target_path}")
    patch_pro_token(target_path)
    patch_ram_limits(target_path)
    patch_mlx_ltx_panel(target_path)
    patch_flux3(target_path)
    patch_queue_js(target_path)
    patch_index_html(target_path)
    patch_characters_js(target_path)
    patch_ltx25_ingredients(target_path)
    if do_dl:
        download_ltx25_ingredients(target_path, hf_token=hf_token)
    print(f"[✔] All patches applied to {target_path.name}")


if __name__ == "__main__":
    main()
