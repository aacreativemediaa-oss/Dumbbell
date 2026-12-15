"""Paint realistic muscle textures (public-domain anatomy plate) onto the model, following pose landmarks.
Usage: muscle_overlay.py video pose.json masks.npz anatomy_rgba.png out.mp4 [preview_times...]"""
import sys, json, numpy as np, cv2
video, pj, mz, tex_path, out = sys.argv[1:6]
preview = [float(t) for t in sys.argv[6:]]
W, H = 1080, 1920
P = json.load(open(pj)); fps = P["fps"]
LM = np.array([[[p[0] * W, p[1] * H] for p in f] for f in P["frames"]], np.float32)  # (N,33,2)
# temporal smoothing (centred moving average, 7 frames)
k = 7; pad = np.pad(LM, ((k // 2, k // 2), (0, 0), (0, 0)), mode="edge")
LM = np.stack([pad[i:i + len(LM)].mean(0) for i in range(k)]).mean(0) if False else \
     np.mean([pad[i:i + len(LM)] for i in range(k)], axis=0)
MASK = np.load(mz)["m"]
tex = cv2.imread(tex_path, cv2.IMREAD_UNCHANGED)  # BGRA
def crop(x0, y0, x1, y1, flip=False):
    t = tex[y0:y1, x0:x1].astype(np.float32)
    h, w = t.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    e = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
    feather = np.clip((1.0 - e) / 0.6, 0, 1) ** 1.3    # soft elliptical edge
    t[..., 3] = t[..., 3] / 255.0 * feather
    return t[:, ::-1].copy() if flip else t
TEX = {
    "quadR": crop(318, 790, 470, 1065),            # figure's right thigh -> person's right (landmarks 24/26)
    "quadL": crop(500, 790, 652, 1065),
    "deltR": crop(205, 280, 350, 460),
    "deltL": crop(205, 280, 350, 460, flip=True),
    "core": crop(412, 440, 552, 770),
}
def place(canvas_rgb, canvas_a, t, A, B, width, ext0=0.0, ext1=0.0):
    """Map texture t (top edge -> A, bottom edge -> B) onto the segment A-B with the given width."""
    A = np.asarray(A, np.float32); B = np.asarray(B, np.float32)
    d = B - A; L = np.linalg.norm(d) + 1e-3; u = d / L
    A2 = A - u * L * ext0; B2 = B + u * L * ext1
    n = np.array([-u[1], u[0]], np.float32) * width / 2
    h, w = t.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    dst = np.float32([A2 - n, A2 + n, B2 + n, B2 - n])
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(t, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = warped[..., 3:4]
    canvas_rgb[:] = canvas_rgb * (1 - a) + warped[..., :3] * a
    canvas_a[:] = np.maximum(canvas_a, a[..., 0])

# reveal schedule (seconds): (start, end) for each muscle group
SHOW = {"quad": (1.0, 10.25), "core": (2.6, 10.25), "delt": (4.2, 10.25)}
FADE = 0.3
def level(name, t):
    s, e = SHOW[name]
    if t < s or t > e + FADE: return 0.0
    return min(1.0, (t - s) / FADE) * (1.0 if t <= e else 1 - (t - e) / FADE)

def arm_occluder(lm, sw):
    occ = np.zeros((H, W), np.uint8)
    th = int(max(18, sw * 0.32))
    for a, b, c in [(11, 13, 15), (12, 14, 16)]:
        pts = lm[[a, b, c]].astype(np.int32)
        cv2.polylines(occ, [pts[1:]], False, 255, th)          # forearm
        cv2.circle(occ, tuple(pts[2]), int(sw * 0.38), 255, -1)  # hand + dumbbell
    return cv2.GaussianBlur(occ, (0, 0), 6).astype(np.float32) / 255

def render(fr, i):
    t = i / fps
    lv = {k: level(k, t) for k in SHOW}
    if max(lv.values()) <= 0: return fr
    lm = LM[min(i, len(LM) - 1)]
    sw = np.linalg.norm(lm[11] - lm[12]); hw = np.linalg.norm(lm[23] - lm[24])
    body = cv2.resize(MASK[min(i, len(MASK) - 1)], (W, H)).astype(np.float32) / 255
    body = cv2.GaussianBlur(body, (0, 0), 3)
    occ = arm_occluder(lm, sw)
    out = fr.astype(np.float32)
    layers = []
    if lv["quad"] > 0:
        for side, hip, knee in [("quadR", 24, 26), ("quadL", 23, 25)]:
            layers.append((lv["quad"], TEX[side], lm[hip], lm[knee], max(hw * 0.95, sw * 0.42), 0.0, -0.08, True))
    if lv["core"] > 0:
        ms = (lm[11] + lm[12]) / 2; mh = (lm[23] + lm[24]) / 2
        layers.append((lv["core"], TEX["core"], ms + (mh - ms) * 0.30, mh, sw * 0.46, 0.0, -0.04, True))
    if lv["delt"] > 0:
        for side, sh, el in [("deltR", 12, 14), ("deltL", 11, 13)]:
            A = lm[sh]; B = lm[el]
            d = B - A; L = np.linalg.norm(d)
            B2 = A + d * min(1.0, max(0.42, sw * 0.42 / max(L, 1)))   # upper ~40% of the upper arm
            layers.append((lv["delt"], TEX[side], A, B2, sw * 0.40, 0.25, 0.0, False))
    for lvl, tx, A, B, width, e0, e1, use_occ in layers:
        rgb = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
        place(rgb, a, tx, A, B, width, e0, e1)
        alpha = a * body * lvl * 0.95
        if use_occ: alpha *= (1 - occ)
        # keep the model's own light and shade: blend texture with a touch of the footage luminance
        lum = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None] / 255
        shaded = np.clip(rgb * 1.18, 0, 255) * (0.78 + 0.45 * lum)
        out = out * (1 - alpha[..., None]) + shaded * alpha[..., None]
        # thin pink rim so the worked muscle reads at phone size
        # soft pink glow just outside the muscle so the worked area reads at phone size
        glow = np.clip(cv2.GaussianBlur(alpha, (0, 0), 9) * 1.6 - alpha * 1.2, 0, 1) * 0.55 * lvl
        out = out * (1 - glow[..., None]) + np.array([139, 61, 255], np.float32) * glow[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

cap = cv2.VideoCapture(video)
if preview:
    for t in preview:
        i = int(round(t * fps)); cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, fr = cap.read()
        cv2.imwrite(f"{out}_{t:.2f}.png", render(fr, i))
    sys.exit()
wr = cv2.VideoWriter(out + ".tmp.avi", cv2.VideoWriter_fourcc(*"FFV1"), fps, (W, H))
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    wr.write(render(fr, i)); i += 1
    if i % 120 == 0: print("frame", i, flush=True)
wr.release(); print("done", i)
