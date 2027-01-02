"""/storyboard family routes — moved out of the chain (slice 4).

Bodies are verbatim from mlx_ltx_panel.py's do_GET/do_POST chains except
the two mechanical renames the move forces: `self` -> `h`, and panel
globals -> `P.<name>`. See panel/routes_stats.py for the pattern and
panel/__init__.py for why P is assigned rather than imported.
"""
from __future__ import annotations

from urllib.parse import parse_qs

from panel.routes import get, get_when, post, post_when

P = None  # the running mlx_ltx_panel module; assigned at wiring time


# ---- Storyboard reads ------------------------------------------
@get("/storyboard/list")
def get_storyboard_list(h, parsed) -> None:
    h._json({"ok": True, "boards": P._sb_all_summaries()})


# The finished films, for the screen that shows them. Reads the folder
# the assemblers write into; makes nothing, changes nothing.
@get("/storyboard/films")
def get_storyboard_films(h, parsed) -> None:
    bid = (P.parse_qs(parsed.query).get("id") or [""])[0].strip()
    try:
        board = P.storyboard.load_storyboard(P.STATE_DIR, bid)
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 404)
        return
    d = P._sb_film_dir(board)
    h._json({"ok": True, "dir": str(d),
                "dir_short": P._sb_display_path(d),
                "films": P._sb_films(board)})


@get("/storyboard/get")
def get_storyboard_get(h, parsed) -> None:
    bid = (P.parse_qs(parsed.query).get("id") or [""])[0].strip()
    try:
        board = P.storyboard.load_storyboard(P.STATE_DIR, bid)
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 404)
        return
    # Reconcile job ids -> shot status BEFORE replying, and save if the
    # queue told us something the board didn't know. This is what makes
    # a panel restart mid-render invisible to the user.
    try:
        if P._sb_reconcile(board):
            P.storyboard.save_storyboard(P.STATE_DIR, board)
    except Exception:
        pass
    h._json(P._sb_payload(board))


# ====== the Editor's media pool — bring your own file =============
# "You cannot upload your own images and insert them into the
# timeline." The pool could show everything the panel MADE and nothing
# the user already had, which for a title card, a logo or a phone clip
# meant re-rendering something that was already on disk.
#
# WHERE THE BYTES LAND IS THE WHOLE DESIGN. An image goes into
# UPLOADS/library/manual/, which `list_outputs` already walks — so it
# appears in the Images source on the next refresh and STAYS there
# across restarts, with no second listing to keep in sync. A video
# goes into UPLOADS/timeline/, which `_sbe_pool_path_ok` already
# accepts, and is listed by the route below: the gallery scans
# OUTPUT/*.mp4 only, and dropping somebody's phone clip in among the
# renders would put a file the panel never made into the one folder
# that means "the panel made this".
@post("/storyboard/edit/upload")
def post_storyboard_edit_upload(h, path, qs, ctype) -> None:
    # The chain arm carried this condition; its failure fell
    # through to the chain end, which answers 404.
    if not (ctype.startswith("multipart/form-data")):
        h.send_error(404)
        return
    # 320 MB. `_parse_multipart_form` reads the body into memory, so
    # this is a real ceiling and not a formality — big enough for any
    # clip somebody drags in, small enough that two at once cannot
    # take the panel down.
    SBE_UPLOAD_MAX = 320 * 1024 * 1024
    SBE_UPLOAD_IMAGE = {".png", ".jpg", ".jpeg", ".webp"}
    SBE_UPLOAD_VIDEO = {".mp4", ".mov", ".m4v", ".webm"}
    try:
        clen = int(h.headers.get("Content-Length") or "0")
    except ValueError:
        clen = 0
    if clen <= 0:
        h._json({"ok": False, "error": "Content-Length required"}, 411)
        return
    if clen > SBE_UPLOAD_MAX:
        h._json({"ok": False,
                    "error": f"that file is larger than "
                             f"{SBE_UPLOAD_MAX // (1024 * 1024)} MB"}, 413)
        return
    try:
        form = P._parse_multipart_form(h.rfile, ctype, clen)
        fld = form["file"] if "file" in form else None
        if fld is None or not getattr(fld, "filename", None):
            h._json({"ok": False, "error": "no file"}, 400)
            return
        out = P._sbe_accept_upload(str(fld.filename), fld.file.read(),
                                 images=SBE_UPLOAD_IMAGE,
                                 videos=SBE_UPLOAD_VIDEO)
    except Exception as exc:                                # noqa: BLE001
        out = {"ok": False, "error": f"upload failed: {exc}",
               "status": 500}
    h._json({k: v for k, v in out.items() if k != "status"},
               200 if out.get("ok") else int(out.get("status") or 400))


# ====== the Editor's audio tracks — where a sound comes from ========
# The Sound source of the media pool: the film's own `audio/` folder and
# every sound file at the top of the outputs. A read; it makes nothing.
@get("/storyboard/edit/sounds")
def get_storyboard_edit_sounds(h, parsed) -> None:
    bid = (P.parse_qs(parsed.query).get("id") or [""])[0].strip()
    try:
        board = P.storyboard.load_storyboard(P.STATE_DIR, bid)
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 404)
        return
    h._json({"ok": True, "sounds": P._sbe_list_sounds(board),
             "dir": str(P._sbe_sound_dir(board))})


# One file → a sound an audio track can hold: probed for its length, and
# brought into the film's `audio/` folder when it lives anywhere the preview
# cannot play it from. The strip itself is placed by the client, which owns
# the arrangement, and saved like every other edit.
@post("/storyboard/edit/add-sound")
def post_storyboard_edit_add_sound(h, path, qs, ctype) -> None:
    _rb = h._read_form_body()
    if _rb is None:
        return
    _body, form = _rb

    def f(name: str) -> str:
        v = form.get(name) or [""]
        return str(v[0] if isinstance(v, list) else v).strip()

    try:
        board = P.storyboard.load_storyboard(P.STATE_DIR, f("id"))
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 404)
        return
    try:
        out = P._sbe_add_sound(board, f("path"))
    except Exception as exc:                                # noqa: BLE001
        out = {"ok": False, "status": 500, "error": f"could not add that sound: {exc}"}
    h._json({k: v for k, v in out.items() if k != "status"},
            200 if out.get("ok") else int(out.get("status") or 400))


# ====== Room tone — a generated bed under the whole film ============
# The picker's rows and the numbers the Room tone card needs. Read-only.
@get("/storyboard/edit/room-tone")
def get_storyboard_edit_room_tone(h, parsed) -> None:
    import room_tone as rt                                  # noqa: PLC0415
    h._json({"ok": True, "variants": rt.variants(),
             "default_variant": rt.DEFAULT_VARIANT,
             "default_level": rt.DEFAULT_LEVEL,
             "level_min": rt.LEVEL_MIN, "level_max": rt.LEVEL_MAX,
             "ref_lufs": rt.REF_LUFS,
             "auto": bool(P.get_settings().get("room_tone_auto", False))})


# Make (or reuse) one bed. The client sends the timeline it is showing —
# `clips` as JSON `[{path, start, end}]` and `film_len` — because a room tone
# "from this film" must be made from the cut on screen, saved or not. The
# track itself is placed by the client, like every other sound.
@post("/storyboard/edit/room-tone")
def post_storyboard_edit_room_tone(h, path, qs, ctype) -> None:
    import json as _json                                    # noqa: PLC0415
    _rb = h._read_form_body()
    if _rb is None:
        return
    _body, form = _rb

    def f(name: str) -> str:
        v = form.get(name) or [""]
        return str(v[0] if isinstance(v, list) else v).strip()

    try:
        board = P.storyboard.load_storyboard(P.STATE_DIR, f("id"))
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 404)
        return
    try:
        clips = _json.loads(f("clips") or "[]")
        if not isinstance(clips, list):
            raise ValueError("clips must be a list")
        seed = int(f("seed") or 1)
        film_len = float(f("film_len") or 0.0)
    except (ValueError, TypeError) as exc:
        h._json({"ok": False, "error": f"bad room tone request: {exc}"}, 400)
        return
    try:
        out = P._sbe_room_tone(board, variant=f("variant") or "film", seed=seed,
                               film_len=film_len, clips=clips)
    except Exception as exc:                                # noqa: BLE001
        out = {"ok": False, "status": 500,
               "error": f"could not make the room tone: {exc}"}
    h._json({k: v for k, v in out.items() if k != "status"},
            200 if out.get("ok") else int(out.get("status") or 400))


# ====== Storyboard — plan a film, then shoot it ====================
# Sits with the /queue/* cluster on purpose: every one of these routes
# ends up going through the SAME make_job -> STATE["queue"] contract
# above, and none of them has a private execution path.
@post_when(lambda p: p.startswith("/storyboard/"))
def post_storyboard_write(h, path, qs, ctype) -> None:
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, form = _rb
    # 5.0.40: the LTX licence screen before a film starts rendering
    # (model_licences.py; the page turns the 451 into the screen).
    _lic = P.storyboard_licence_refusal(path[len("/storyboard/"):], form)
    if _lic:
        h._json(_lic, 451); return
    h._storyboard_post(path[len("/storyboard/"):], body, form)


# ====== An agent's cut -> a film in the Editor ======================
# ONE CALL for what used to take about twenty: a JSON cut spec (clips with
# in/out points and film positions, the soundtrack, overlays, levels — see
# `storyboard_editor.edit_from_cut`) becomes a new film, saved, with its
# proxies and overlay previews building so it plays at once. `wait: true`
# answers only once that preparation is done. The answer carries the new
# film's id, the notes (a clip slowed to fill its slot, a hole) and
# `editor_url`, which opens it in the Editor.
@post("/storyboard/edit/import")
def post_storyboard_edit_import(h, path, qs, ctype) -> None:
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, _form = _rb
    try:
        payload = P.json.loads(body or "{}")
    except ValueError as exc:
        h._json({"ok": False, "error": f"bad JSON: {exc}"}, 400)
        return
    if not isinstance(payload, dict):
        h._json({"ok": False, "error": "the cut must be a JSON object"}, 400)
        return
    # The spec itself, or `{"cut": spec, "wait": true}`.
    spec = payload.get("cut") if isinstance(payload.get("cut"), dict) else payload
    wait = bool(payload.get("wait"))
    try:
        out = P._sbe_import_cut(spec, wait=wait)
    except Exception as exc:                                # noqa: BLE001
        out = {"ok": False, "status": 500, "error": f"could not import that cut: {exc}"}
    h._json({k: v for k, v in out.items() if k != "status"},
            200 if out.get("ok") else int(out.get("status") or 400))


# The overlay lane's previews, on demand: an overlay placed by hand (or a
# film opened before its previews existed) asks for them here. Builds what
# is missing for the film's SAVED overlays plus the one `path` it names,
# synchronously (seconds, not minutes: 64 s of 720p ProRes took 5.5 s), and
# answers the pointer map the editor reads.
@post("/storyboard/edit/overlay-preview")
def post_storyboard_edit_overlay_preview(h, path, qs, ctype) -> None:
    _rb = h._read_form_body()
    if _rb is None:
        return
    _body, form = _rb

    def f(name: str) -> str:
        v = form.get(name) or [""]
        return str(v[0] if isinstance(v, list) else v).strip()

    bid = f("id")
    try:
        P.storyboard.load_storyboard(P.STATE_DIR, bid)
        sedit = P._sbe_import()
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 404)
        return
    bdir = P._sbe_board_dir(bid)
    try:
        ovs = list((sedit.load_edit(bdir) or {}).get("overlays") or [])
    except Exception:                                       # noqa: BLE001
        ovs = []
    extra = f("path")
    # An unsaved overlay is built only if it is one of the panel's own files
    # (the same containment every timeline path gets); the saved ones are
    # the document's and are built regardless.
    if extra and P._sbe_pool_path_ok(extra):
        ovs.append({"path": extra, "kind": "video"})
    built = P._sbe_overlay_previews_now(bdir, ovs, sedit)
    h._json({"ok": True, "previews": P._sbe_overlay_preview_map(bdir, ovs, sedit),
             "built": built["built"], "failed": built["failed"]})


# ====== OpenTV Featured Templates & Director Skills =================
@get("/storyboard/opentv-templates")
def get_storyboard_opentv_templates(h, parsed) -> None:
    try:
        import opentv_templates
        data = opentv_templates.load_featured_templates()
        skills = opentv_templates.list_director_skills()
        prompt_templates = opentv_templates.load_prompt_templates()
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 500)
        return
    h._json({
        "ok": True,
        "featured_cases": data.get("featured_cases") or [],
        "community_templates": data.get("community_templates") or [],
        "categories": data.get("categories") or [],
        "skills": skills,
        "prompt_templates": prompt_templates,
    })


@get("/storyboard/opentv-media")
def get_storyboard_opentv_media(h, parsed) -> None:
    import mimetypes
    from pathlib import Path
    rel = (P.parse_qs(parsed.query).get("file") or [""])[0].strip().lstrip("/")
    if not rel or ".." in rel:
        h.send_error(400)
        return
    base = (Path(__file__).resolve().parent.parent / "opentv_library").resolve()
    target = (base / rel).resolve()
    if base not in target.parents or not target.is_file():
        h.send_error(404)
        return
    ctype, _ = mimetypes.guess_type(str(target))
    data = target.read_bytes()
    h.send_response(200)
    h.send_header("Content-Type", ctype or "application/octet-stream")
    h.send_header("Content-Length", str(len(data)))
    h.send_header("Cache-Control", "public, max-age=3600")
    h.end_headers()
    h.wfile.write(data)


# ====== Saved Node Workflows ========================================
def _wf_path():
    return P.STATE_DIR / "workflows.json"


def _wf_load_all() -> list[dict]:
    import json
    p = _wf_path()
    if not p.is_file():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def _wf_save_all(items: list[dict]) -> None:
    import json, os, tempfile
    P.STATE_DIR.mkdir(parents=True, exist_ok=True)
    target = _wf_path()
    fd, tmp = tempfile.mkstemp(dir=str(P.STATE_DIR), prefix=".wf-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(items, fh, indent=2, ensure_ascii=False)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


@get("/workflows/list")
def get_workflows_list(h, parsed) -> None:
    h._json({"ok": True, "workflows": _wf_load_all()})


@post("/workflows/save")
def post_workflows_save(h, path, qs, ctype) -> None:
    import json, time, uuid
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, form = _rb
    try:
        payload = json.loads(body) if body.strip().startswith("{") else {}
    except Exception:
        payload = {}
    if not payload and form:
        raw = form.get("workflow", [""])
        raw = raw[0] if isinstance(raw, list) else raw
        try:
            payload = json.loads(raw)
        except Exception:
            payload = {}
    name = str(payload.get("name") or "").strip()
    if not name:
        h._json({"ok": False, "error": "اسم الـ Workflow مطلوب"}, 400)
        return
    nodes = payload.get("nodes") or []
    if not isinstance(nodes, list):
        nodes = []
    wid = str(payload.get("id") or "").strip() or f"wf_{uuid.uuid4().hex[:8]}"
    now = int(time.time())
    entry = {
        "id": wid,
        "name": name,
        "description": str(payload.get("description") or "").strip(),
        "engine": str(payload.get("engine") or "ltx").strip().lower(),
        "aspect": str(payload.get("aspect") or "9:16").strip(),
        "nodes": nodes,
        "updated_at": now,
    }
    items = _wf_load_all()
    idx = next((i for i, x in enumerate(items) if x.get("id") == wid), None)
    if idx is not None:
        entry["created_at"] = items[idx].get("created_at", now)
        items[idx] = entry
    else:
        entry["created_at"] = now
        items.insert(0, entry)
    _wf_save_all(items)
    h._json({"ok": True, "workflow": entry, "workflows": items})


@post("/workflows/delete")
def post_workflows_delete(h, path, qs, ctype) -> None:
    _rb = h._read_form_body()
    if _rb is None:
        return
    _body, form = _rb
    wid = form.get("id", [""])
    wid = str(wid[0] if isinstance(wid, list) else wid).strip()
    items = [x for x in _wf_load_all() if x.get("id") != wid]
    _wf_save_all(items)
    h._json({"ok": True, "workflows": items})


@post("/workflows/to-storyboard")
def post_workflows_to_storyboard(h, path, qs, ctype) -> None:
    import json
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, form = _rb
    try:
        payload = json.loads(body) if body.strip().startswith("{") else {}
    except Exception:
        payload = {}
    wid = str(payload.get("id") or "").strip()
    wf = next((x for x in _wf_load_all() if x.get("id") == wid), None) if wid else None
    if wf is None:
        wf = payload
    name = str(wf.get("name") or "Workflow Film").strip()
    nodes = [n for n in (wf.get("nodes") or []) if isinstance(n, dict) and str(n.get("prompt") or "").strip()]
    if not nodes:
        h._json({"ok": False, "error": "أضف عقدة واحدة على الأقل تحتوي على وصف (Prompt)."}, 400)
        return
    req_engine = str(wf.get("engine") or "ltx").lower()
    h3_ok = P._sb_h3_available()
    engine_mode = "h3" if (req_engine == "h3" and h3_ok) else ("ltx" if req_engine == "ltx" else "auto")
    shot_engine = "h3" if engine_mode == "h3" else "ltx"
    aspect = str(wf.get("aspect") or "9:16")
    cap = P._sb_max_dim()
    policy = P.storyboard.default_policy()
    if aspect == "9:16":
        dw, dh = P.storyboard.fit_canvas(448, 640, cap)
        fw, fh = P.storyboard.fit_canvas(576, 1024, cap)
    elif aspect == "1:1":
        dw, dh = P.storyboard.fit_canvas(512, 512, cap)
        fw, fh = P.storyboard.fit_canvas(768, 768, cap)
    else:
        dw, dh = P.storyboard.fit_canvas(policy["draft"]["width"], policy["draft"]["height"], cap)
        fw, fh = P.storyboard.fit_canvas(policy["final"]["width"], policy["final"]["height"], cap)
    policy["draft"]["width"], policy["draft"]["height"] = dw, dh
    policy["final"]["width"], policy["final"]["height"] = fw, fh
    shots = []
    ref_image = str(payload.get("ref_image") or "").strip()
    if ref_image and not P.Path(ref_image).is_file():
        ref_image = ""
    cid = str(payload.get("character_id") or "").strip()
    for i, n in enumerate(nodes, start=1):
        s = {
            "uid": P.storyboard.new_shot_uid(),
            "n": i,
            "mode": "character" if (cid and shot_engine == "ltx") else "text",
            "prompt": str(n.get("prompt") or "").strip(),
            "duration_s": int(n.get("duration_s") or 5),
            "engine": shot_engine,
        }
        if cid and shot_engine == "ltx":
            s["character_id"] = cid
            s["trigger"] = cid
        if ref_image:
            s["still"] = ref_image
            s["still_source"] = "user"
            s["refs"] = [ref_image]
        shots.append(s)
    bid = P._sb_new_id(name)
    board = P.storyboard.new_storyboard(bid, name, shots=shots, policy=policy)
    board["engine_mode"] = engine_mode
    board["concept"] = str(wf.get("description") or name)
    board["anchor_stills"] = True
    board = P._sb_normalize(board)
    P.storyboard.save_storyboard(P.STATE_DIR, board)
    h._json({"ok": True, "id": board["id"], "payload": P._sb_payload(board)})


@post("/storyboard/opentv-upload-ref")
def post_storyboard_opentv_upload_ref(h, path, qs, ctype) -> None:
    """Save a user-uploaded product/character reference image into OUTPUT/opentv_refs."""
    import base64, json, re, uuid
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, _form = _rb
    try:
        payload = json.loads(body) if body.strip().startswith("{") else {}
    except Exception:
        payload = {}
    data_url = str(payload.get("data_url") or "").strip()
    m = re.match(r"^data:image/(png|jpeg|jpg|webp);base64,(.+)$", data_url, re.IGNORECASE | re.DOTALL)
    if not m:
        h._json({"ok": False, "error": "صيغة الصورة غير مدعومة (PNG/JPG/WEBP فقط)."}, 400)
        return
    ext = m.group(1).lower().replace("jpeg", "jpg")
    try:
        raw = base64.b64decode(m.group(2))
    except Exception:
        h._json({"ok": False, "error": "تعذر قراءة بيانات الصورة."}, 400)
        return
    out_dir = P.OUTPUT / "opentv_refs"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"ref_{uuid.uuid4().hex[:10]}.{ext}"
    target.write_bytes(raw)
    h._json({"ok": True, "path": str(target)})


@post("/prompt/rewrite-shots")
def post_prompt_rewrite_shots(h, path, qs, ctype) -> None:
    """Use the local Gemma Prompt Helper to apply an Arabic/English edit across template/workflow shots."""
    import json
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, _form = _rb
    try:
        payload = json.loads(body) if body.strip().startswith("{") else {}
    except Exception:
        payload = {}
    instruction = str(payload.get("instruction") or "").strip()
    skill_id = str(payload.get("skill_id") or "").strip()
    engine = str(payload.get("engine") or "ltx").strip().lower()
    has_ref = bool(payload.get("has_ref"))
    shots = [str(s or "").strip() for s in (payload.get("shots") or []) if str(s or "").strip()]
    mode = str(payload.get("mode") or "t2v").lower()
    if mode not in ("t2v", "i2v"):
        mode = "t2v"
    if not instruction and has_ref:
        instruction = "Feature the exact product or character from the attached reference image as the main subject"
    if not instruction:
        h._json({"ok": False, "error": "اكتب الفكرة أو ارفع صورة مرجعية أولاً."}, 400)
        return
    playbook = ""
    if skill_id:
        try:
            import opentv_templates
            playbook = opentv_templates.get_skill_playbook(skill_id, max_chars=900)
        except Exception:
            playbook = ""
    if playbook and len(shots) <= 1:
        shots = [
            f"Shot 1 (Opening Hook — 0-3s): Medium shot, eye-catching start of: {instruction}",
            f"Shot 2 (Macro / Detail Close-Up — 3-7s): Tight close-up focusing on the product/subject texture and details for: {instruction}",
            f"Shot 3 (Action / Lifestyle Angle — 7-12s): Different camera angle (side tracking or over-the-shoulder) showing movement and use for: {instruction}",
            f"Shot 4 (Hero Closing Reveal — 12-15s): Confident hero framing toward camera, final showcase and ending for: {instruction}",
        ]
    elif not shots:
        shots = [instruction]
    if P.enhance_model_missing():
        h._json(P.gemma3_refusal("Prompt Helper", "its language model, Gemma 3", P.GEMMA), 409)
        return
    if not P._GPU_LOCK.acquire(timeout=3.0):
        reason = P.current_render_busy_reason()
        h._json({"ok": False, "error": f"{reason} جرب مرة أخرى بعد انتهاء الرندر."}, 409)
        return
    P.gpu_gate_mark("enhance")
    out_shots = []
    try:
        if playbook:
            # Translate/expand user concept ONCE so character, outfit, and product stay identical
            res = P.HELPER.run({
                "action": "enhance_prompt",
                "id": f"rw-{int(P.time.time() * 1000)}-base",
                "params": {
                    "prompt": instruction,
                    "mode": mode,
                    "seed": 10,
                    "aspect": str(payload.get("aspect") or ""),
                    "preserve_tokens": [],
                    "translate": True,
                    "lora_notes": [],
                },
            }, timeout=P.PROMPT_ENHANCE_TIMEOUT)
            base = ((res.get("enhanced") or "").strip() if isinstance(res, dict) else "") or instruction
            req_aspect = str(payload.get("aspect") or "9:16").strip()
            asp_hint = "Vertical 9:16 framing, full uncropped composition" if req_aspect == "9:16" else ("Square 1:1 framing, centered composition" if req_aspect == "1:1" else "Widescreen 16:9 cinematic framing")
            if engine == "h3":
                out_shots = [
                    f"Shot 1 (Opening Hook · 0-3s · H3): {asp_hint}. Medium shot, natural expressive motion and eye contact. {base}",
                    f"Shot 2 (Product Macro · 3-7s · H3): {asp_hint}. Tight close-up focusing ONLY on the product in hand — crisp material texture, stitching, and natural light, gentle pan.",
                    f"Shot 3 (Lifestyle Tracking · 7-12s · H3): {asp_hint}. Smooth side-tracking shot from a different angle, same person in same outfit walking naturally with the product.",
                    f"Shot 4 (Hero Reveal · 12-15s · H3): {asp_hint}. Front-facing close-up, natural facial expression and clear lip-synced delivery while holding the product in foreground. {base}",
                ]
            else:
                out_shots = [
                    f"Shot 1 (Opening Hook · 0-3s · LTX): {asp_hint}. Dynamic medium opening shot, deliberate smooth motion, crisp lighting. {base}",
                    f"Shot 2 (Product Macro · 3-7s · LTX): {asp_hint}. Tight macro close-up focusing ONLY on the product/handbag in hand — crisp material texture, stitching, and details under warm natural sunlight, shallow depth of field, slow smooth camera pan.",
                    f"Shot 3 (Lifestyle Tracking · 7-12s · LTX): {asp_hint}. Smooth side-tracking medium shot from a different angle as the exact same person in the same outfit moves naturally through the same setting while showcasing the product.",
                    f"Shot 4 (Hero Reveal · 12-15s · LTX): {asp_hint}. Confident front-facing close-up toward camera, holding the product clearly in foreground with warm rim light to deliver the final line. {base}",
                ]
        else:
            res = P.HELPER.run({
                "action": "enhance_prompt",
                "id": f"rw-{int(P.time.time() * 1000)}-base",
                "params": {
                    "prompt": instruction,
                    "mode": mode,
                    "seed": 10,
                    "aspect": str(payload.get("aspect") or ""),
                    "preserve_tokens": [],
                    "translate": True,
                    "lora_notes": [],
                },
            }, timeout=P.PROMPT_ENHANCE_TIMEOUT)
            base = ((res.get("enhanced") or "").strip() if isinstance(res, dict) else "") or instruction
            req_aspect = str(payload.get("aspect") or "9:16").strip()
            asp_hint = "Vertical 9:16 framing" if req_aspect == "9:16" else ("Square 1:1 framing" if req_aspect == "1:1" else "Widescreen 16:9 framing")
            if len(shots) <= 1:
                out_shots = [f"{asp_hint}. {base}"]
            else:
                beat_roles = [
                    "Opening establishing angle",
                    "Close-up detail angle",
                    "Dynamic tracking / side angle",
                    "Hero closing reveal angle",
                ]
                out_shots = [
                    f"Shot {idx + 1} ({beat_roles[idx % len(beat_roles)]}): {asp_hint}. {base}"
                    for idx in range(len(shots[:8]))
                ]
    except Exception as exc:
        h._json({"ok": False, "error": str(exc)}, 500)
        return
    finally:
        P.gpu_gate_unmark()
        P._GPU_LOCK.release()
    h._json({"ok": True, "shots": out_shots})


# ====== Free Local FFmpeg Color Grade & .cube LUT Studio =============
_FREE_GRADE_FILTERS = {
    "clean_natural": "eq=contrast=1.06:saturation=0.95:gamma=0.98,unsharp=3:3:0.35",
    "teal_orange": "colorbalance=rs=-0.06:gs=-0.01:bs=0.08:rm=0.05:gm=0.01:bm=-0.05:rh=0.08:gh=0.02:bh=-0.08,eq=contrast=1.08:saturation=1.12",
    "golden_hour": "colorbalance=rs=0.06:gs=0.02:bs=-0.06:rm=0.09:gm=0.03:bm=-0.08:rh=0.10:gh=0.04:bh=-0.10,eq=contrast=1.05:saturation=1.10:brightness=0.02",
    "cool_night": "colorbalance=rs=-0.08:gs=-0.01:bs=0.10:rm=-0.06:gm=0.0:bm=0.08:rh=-0.04:gh=0.01:bh=0.06,eq=contrast=1.10:saturation=0.92",
    "vintage_35mm": "curves=r='0/0.04 0.5/0.52 1/0.94':g='0/0.03 0.5/0.50 1/0.92':b='0/0.06 0.5/0.48 1/0.88',eq=saturation=0.90:contrast=1.04,noise=alls=7:allf=t+u",
    "noir": "hue=s=0,eq=contrast=1.22:brightness=-0.02,unsharp=3:3:0.4",
}


@get("/editor/free-grade-videos")
def get_editor_free_grade_videos(h, parsed) -> None:
    videos = []
    try:
        files = sorted(P.OUTPUT.glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
        for p in files[:40]:
            videos.append({"name": p.name, "path": str(p)})
    except Exception:
        pass
    h._json({"ok": True, "videos": videos})


@post("/editor/free-grade")
def post_editor_free_grade(h, path, qs, ctype) -> None:
    """Apply a cinematic FFmpeg color preset or uploaded .cube LUT to any output video."""
    import base64, json, shutil, subprocess, uuid
    _rb = h._read_form_body()
    if _rb is None:
        return
    body, _form = _rb
    try:
        payload = json.loads(body) if body.strip().startswith("{") else {}
    except Exception:
        payload = {}
    vpath = P.Path(str(payload.get("video_path") or "").strip())
    if not vpath.is_file():
        h._json({"ok": False, "error": "اختر ملف فيديو صالحاً أولاً."}, 400)
        return
    preset = str(payload.get("preset") or "teal_orange").strip().lower()
    cube_b64 = str(payload.get("cube_b64") or "").strip()

    ffmpeg = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
    if not P.Path(ffmpeg).is_file():
        h._json({"ok": False, "error": "لم يتم العثور على ffmpeg على الجهاز."}, 500)
        return

    tmp_cube = None
    try:
        if preset == "cube" and cube_b64:
            if "," in cube_b64 and cube_b64.startswith("data:"):
                cube_b64 = cube_b64.split(",", 1)[1]
            raw_cube = base64.b64decode(cube_b64)
            tmp_dir = P.STATE_DIR / "tmp_luts"
            tmp_dir.mkdir(parents=True, exist_ok=True)
            tmp_cube = tmp_dir / f"lut_{uuid.uuid4().hex[:8]}.cube"
            tmp_cube.write_bytes(raw_cube)
            safe_cube = str(tmp_cube).replace("'", "\\'")
            vf = f"lut3d=file='{safe_cube}'"
        else:
            vf = _FREE_GRADE_FILTERS.get(preset)
            if not vf:
                h._json({"ok": False, "error": f"فلتر غير معروف: {preset}"}, 400)
                return

        out_name = f"{vpath.stem}_grade_{preset}_{uuid.uuid4().hex[:4]}.mp4"
        out_path = P.OUTPUT / out_name
        cmd = [
            ffmpeg, "-y", "-i", str(vpath),
            "-vf", vf,
            "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart",
            str(out_path),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if res.returncode != 0 or not out_path.is_file():
            h._json({"ok": False, "error": (res.stderr or "فشل التلوين عبر ffmpeg")[-300:]}, 500)
            return
        h._json({"ok": True, "path": str(out_path), "name": out_name, "url": f"/output/{out_name}"})
    finally:
        if tmp_cube and tmp_cube.is_file():
            try:
                tmp_cube.unlink()
            except OSError:
                pass


@post("/storyboard/opentv-create")
def post_storyboard_opentv_create(h, path, qs, ctype) -> None:
    _rb = h._read_form_body()
    if _rb is None:
        return
    _body, form = _rb

    def f(name: str, default: str = "") -> str:
        v = form.get(name, default)
        if isinstance(v, list):
            v = v[0] if v else default
        return (v or "").strip() or default

    tid = f("template_id")
    if not tid:
        h._json({"ok": False, "error": "template_id is required"}, 400)
        return

    try:
        import opentv_templates
        data = opentv_templates.load_featured_templates()
    except Exception as exc:                                # noqa: BLE001
        h._json({"ok": False, "error": str(exc)}, 500)
        return

    tpl = None
    for item in (data.get("featured_cases") or []) + (data.get("community_templates") or []):
        if item.get("id") == tid:
            tpl = item
            break
    cat = None
    if tpl is None:
        for c in (data.get("categories") or []):
            if c.get("id") == tid:
                cat = c
                break
    skill = None
    if tpl is None and cat is None:
        for s in opentv_templates.list_director_skills():
            if s.get("id") == tid:
                skill = s
                break
    ptpl = None
    if tpl is None and cat is None and skill is None:
        for p in opentv_templates.load_prompt_templates():
            if p.get("id") == tid:
                ptpl = p
                break
    if tpl is None and cat is None and skill is None and ptpl is None:
        h._json({"ok": False, "error": f"Unknown OpenTV template: {tid}"}, 404)
        return

    req_engine = f("engine", "auto").lower()
    h3_ok = P._sb_h3_available()
    if req_engine == "h3" and h3_ok:
        engine_mode = "h3"
    elif req_engine == "ltx":
        engine_mode = "ltx"
    else:
        engine_mode = "auto"
    shot_engine = "h3" if engine_mode == "h3" else "ltx"

    style = f("style", "")
    cid = f("character_id", "")
    wardrobe = f("wardrobe", "")

    src = tpl or cat or skill or ptpl
    title = src.get("title") or src.get("titleEn") or src.get("name") or tid
    subtitle = src.get("subtitle") or src.get("summaryEn") or src.get("summary") or ""
    aspect = (tpl or {}).get("aspect_ratio") or (ptpl or {}).get("aspect") or ""
    if not aspect and skill is not None:
        ratios = skill.get("aspectRatios") or []
        aspect = ratios[0] if ratios else "9:16"
    if not aspect and ((tpl or {}).get("category") in ("short-drama", "comic-drama") or (cat and cat.get("id") in ("short-drama", "comic-drama", "commercial"))):
        aspect = "9:16"

    cap = P._sb_max_dim()
    policy = P.storyboard.default_policy()
    if aspect == "9:16":
        dw, dh = P.storyboard.fit_canvas(448, 640, cap)
        fw, fh = P.storyboard.fit_canvas(576, 1024, cap)
    elif aspect == "1:1":
        dw, dh = P.storyboard.fit_canvas(512, 512, cap)
        fw, fh = P.storyboard.fit_canvas(768, 768, cap)
    else:
        dw, dh = P.storyboard.fit_canvas(policy["draft"]["width"], policy["draft"]["height"], cap)
        fw, fh = P.storyboard.fit_canvas(policy["final"]["width"], policy["final"]["height"], cap)
    policy["draft"]["width"], policy["draft"]["height"] = dw, dh
    policy["final"]["width"], policy["final"]["height"] = fw, fh

    raw_prompts = list((tpl or {}).get("prompts") or [])
    if cat is not None:
        beats = list(cat.get("structure") or [])
        raw_prompts = [f"{title} — {b}: cinematic framing, expressive lighting, smooth camera motion" for b in beats]
    elif skill is not None:
        s_title = skill.get("titleEn") or title
        s_sum = skill.get("summaryEn") or ""
        raw_prompts = [
            f"Opening hook shot ({s_title}): {s_sum}, dramatic lighting, crisp subject focus",
            f"Main hero shot ({s_title}): smooth cinematic camera movement, rich detail, natural motion",
            f"Closing reveal shot ({s_title}): clean composition, warm rim light",
        ]
    elif ptpl is not None:
        raw_p = str(ptpl.get("prompt") or ptpl.get("summary") or title).strip()
        lines = [ln.strip() for ln in raw_p.splitlines() if ln.strip().startswith(("Scene:", "Shot ", "[Shot", "Clip "))]
        if len(lines) >= 2:
            raw_prompts = lines[:6]
        else:
            raw_prompts = [raw_p]

    # If the first entry is a CJK logline followed by English shot prompts, keep the shot prompts
    if len(raw_prompts) > 1 and any(ord(ch) > 0x4E00 for ch in raw_prompts[0]) and any(all(ord(c) < 128 for c in p) for p in raw_prompts[1:]):
        shot_prompts = [p for p in raw_prompts[1:] if p.strip()]
    else:
        shot_prompts = [p for p in raw_prompts if p.strip()]

    if not shot_prompts:
        shot_prompts = [f"{title}: establishing cinematic shot"]

    shots = []
    for idx, ptxt in enumerate(shot_prompts, start=1):
        full_prompt = f"{ptxt}, {style}" if style else ptxt
        if wardrobe:
            full_prompt = f"{full_prompt}, wearing {wardrobe}"
        s = {
            "uid": P.storyboard.new_shot_uid(),
            "n": idx,
            "mode": "character" if (cid and shot_engine == "ltx") else "text",
            "prompt": full_prompt,
            "duration_s": 5,
            "engine": shot_engine,
        }
        if cid and shot_engine == "ltx":
            s["character_id"] = cid
            s["trigger"] = cid
        shots.append(s)

    bid = P._sb_new_id(title)
    board = P.storyboard.new_storyboard(bid, title, shots=shots, policy=policy)
    board["engine_mode"] = engine_mode
    board["concept"] = subtitle or title
    board["opentv_template_id"] = tid
    board["anchor_stills"] = True
    board = P._sb_normalize(board)
    P.storyboard.save_storyboard(P.STATE_DIR, board)
    h._json({"ok": True, "id": board["id"], "payload": P._sb_payload(board)})
