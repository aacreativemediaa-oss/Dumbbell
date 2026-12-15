import sys, json, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
video, model, out = sys.argv[1], sys.argv[2], sys.argv[3]
opts = vision.PoseLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path=model),
    running_mode=vision.RunningMode.VIDEO, num_poses=1, output_segmentation_masks=True,
    min_pose_detection_confidence=0.5, min_tracking_confidence=0.5)
lm = vision.PoseLandmarker.create_from_options(opts)
cap = cv2.VideoCapture(video); fps = cap.get(cv2.CAP_PROP_FPS)
L = []; masks = []; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    small = cv2.resize(fr, (540, 960))
    img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(small, cv2.COLOR_BGR2RGB))
    res = lm.detect_for_video(img, int(i * 1000 / fps))
    if res.pose_landmarks:
        L.append([[p.x, p.y, p.z, p.visibility] for p in res.pose_landmarks[0]])
        m = res.segmentation_masks[0].numpy_view()
        masks.append((cv2.resize(m, (270, 480)) * 255).astype(np.uint8))
    else:
        L.append(None); masks.append(np.zeros((480, 270), np.uint8))
    i += 1
    if i % 120 == 0: print("frame", i, flush=True)
json.dump({"fps": fps, "frames": L}, open(out + ".json", "w"))
np.savez_compressed(out + "_masks.npz", m=np.stack(masks))
print("done", i)
