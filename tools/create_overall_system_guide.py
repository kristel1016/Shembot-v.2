from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

from create_final_report_and_presentation_docs import (
    BLUE,
    LIGHT_GREEN,
    LIGHT_YELLOW,
    NAVY,
    REPORTS,
    ROOT,
    TEAL,
    add_bullets,
    add_callout,
    add_caption,
    add_numbered,
    add_picture_if_exists,
    add_table,
    configure_document,
)


OUTPUT = REPORTS / "SHEMBOT_OVERALL_SYSTEM_GUIDE_AND_SCRIPT.docx"


def add_code_block(doc: Document, lines: list[str]) -> None:
    table = doc.add_table(rows=1, cols=1)
    cell = table.cell(0, 0)
    cell.text = ""
    for index, line in enumerate(lines):
        p = cell.paragraphs[0] if index == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(line)
        r.font.name = "Consolas"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor.from_string(NAVY)
    doc.add_paragraph()


def add_script_section(doc: Document, label: str, script: str) -> None:
    table = doc.add_table(rows=1, cols=1)
    table.alignment = 1
    cell = table.cell(0, 0)
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(label + "\n")
    r.bold = True
    r.font.name = "Aptos"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor.from_string(TEAL)
    r = p.add_run(script)
    r.font.name = "Aptos"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor.from_string("202124")
    doc.add_paragraph()


def build_document() -> None:
    doc = Document()
    configure_document(doc, "Overall System Guide")
    doc.core_properties.title = "SHEMBOT v2 Overall System Guide and Defense Script"
    doc.core_properties.subject = "Models, data, training, testing, deployment, and presentation script"
    doc.core_properties.author = "SHEMBOT v2 Team"

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(55)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("COMPUTER VISION FINAL PROJECT")
    r.bold = True
    r.font.name = "Aptos"
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor.from_string(TEAL)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("SHEMBOT v2")
    r.bold = True
    r.font.name = "Aptos Display"
    r.font.size = Pt(34)
    r.font.color.rgb = RGBColor.from_string(NAVY)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Overall System Guide and Defense Script")
    r.bold = True
    r.font.name = "Aptos Display"
    r.font.size = Pt(22)
    r.font.color.rgb = RGBColor.from_string(BLUE)

    p = doc.add_paragraph(
        "System architecture • models • dataset • training • testing • metrics • deployment • demonstration"
    )
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.style = doc.styles["Subtitle"]

    add_table(
        doc,
        ["Item", "Information"],
        [
            ["Course", "CSST 106 — Computer Vision"],
            ["Repository", "https://github.com/kristel1016/Shembot-v.2"],
            ["Live system", "https://kristel1016.github.io/Shembot-v.2/"],
            ["Prepared", "21 November 2026"],
            ["Team", "[Insert the three member names]"],
        ],
        widths=[1.4, 5.3],
    )
    add_callout(
        doc,
        "How to use this document",
        "Use Sections 1–13 as the technical reference. Use Section 14 as the ready-to-read presentation script, Section 15 for the live demonstration, and Section 16 for defense questions. Replace bracketed team fields before submitting or presenting.",
        LIGHT_GREEN,
    )
    doc.add_page_break()

    doc.add_heading("1. System Overview", level=1)
    doc.add_paragraph(
        "SHEMBOT v2 is a mobile-first, browser-based person-detection and room-counting system. It opens a phone or laptop camera, detects only the person class, draws visible boxes and confidence values, stabilizes the count across frames, and presents room-capacity and optional entry/exit information. The public application performs inference locally in the browser. It does not automatically upload or record camera frames."
    )
    add_table(
        doc,
        ["System property", "Implementation"],
        [
            ["Primary purpose", "Estimate the number of visible people in a room and show capacity status."],
            ["Input", "Live RGB camera stream from a phone or laptop; optional images/video in the Python pipeline."],
            ["Output", "Person boxes, confidence, stabilized count, capacity warning, FPS, entry/exit history."],
            ["Deployment", "Static GitHub Pages application using vendored MediaPipe and local model assets."],
            ["Privacy", "On-device inference; no automatic camera-frame upload."],
            ["Target setting", "Controlled classroom, laboratory, office, or small indoor room."],
            ["Not included", "Face recognition, identity tracking, emotion recognition, or safety certification."],
        ],
        widths=[1.6, 5.2],
    )
    add_script_section(
        doc,
        "Short explanation",
        "SHEMBOT is a private on-device people counter. Instead of sending the camera feed to a server, the browser loads the detector and pose models locally. The user can see every accepted box, so the count remains inspectable rather than being presented as an unexplained number.",
    )

    doc.add_heading("2. Problem, Users, and Objectives", level=1)
    doc.add_paragraph(
        "Manual room counting is slow and inconsistent while people move. Cloud analytics can automate counting, but it introduces privacy, connectivity, and operating-cost concerns. SHEMBOT addresses this problem with a visible on-device pipeline that uses existing cameras and a public HTTPS website."
    )
    add_numbered(
        doc,
        [
            "Detect only people from a phone or laptop camera.",
            "Draw visible boxes and show a stable live count and capacity status.",
            "Reduce false and duplicate counts using geometry, pose, overlap, and temporal checks.",
            "Evaluate the detector with source-grouped train, validation, and locked test sets.",
            "Report precision, recall, F1, AP, count error, and speed rather than an unsupported single accuracy value.",
            "Provide a reproducible repository, public demonstration, evaluation command, limitations, and failure evidence.",
        ],
    )

    doc.add_heading("3. Complete System Workflow", level=1)
    add_picture_if_exists(
        doc,
        ROOT / "reports" / "milestone4_workflow.png",
        6.6,
        "Figure 1. End-to-end SHEMBOT workflow from input to visible output.",
    )
    add_table(
        doc,
        ["Stage", "What happens", "Why it is needed"],
        [
            ["1. Camera acquisition", "Request permission, select camera, start video, validate width/height.", "Prevents invalid-frame and divide-by-zero failures."],
            ["2. Orientation and ROI", "Correct rotation/mirroring and apply the selected detection area.", "Aligns boxes with the preview and ignores irrelevant regions."],
            ["3. Resize / crop", "Prepare a full frame and scheduled zoom region, with maximum side near 512 pixels.", "Balances small-person visibility with mobile CPU cost."],
            ["4. Person detector", "Run the compact TFLite model and keep only person proposals.", "Finds candidate people and assigns confidence scores."],
            ["5. Human verification", "Apply box geometry and pose-landmark evidence when available.", "Rejects objects, posters, toys, and isolated body fragments."],
            ["6. Duplicate suppression", "Use NMS, containment, center distance, and cross-scan comparisons.", "Prevents one person from being counted several times."],
            ["7. Temporal tracking", "Associate boxes with tracks, confirm candidates, and hold recent valid tracks briefly.", "Reduces one-frame disappearance and unstable counts."],
            ["8. Application logic", "Update count, capacity, line crossing, history, status, and visible overlays.", "Transforms raw model boxes into a usable monitoring tool."],
        ],
        widths=[1.1, 3.55, 2.25],
        font_size=8.6,
    )

    doc.add_heading("4. Models Used", level=1)
    doc.add_heading("4.1 Deployed browser detector", level=2)
    add_table(
        doc,
        ["Property", "Final browser model"],
        [
            ["Model family", "EfficientDet-Lite-style compact object detector in TFLite format"],
            ["Primary weights", "lib/mediapipe/models/efficientdet_lite0.tflite"],
            ["Fallback weights", "lib/mediapipe/models/efficientdet_lite0_generic.tflite"],
            ["Class", "Person only"],
            ["Training input", "320 × 320 RGB"],
            ["Browser preparation", "Aspect-preserving crop/rotation with maximum side near 512 pixels"],
            ["Reported threshold", "Confidence 0.26"],
            ["Runtime", "MediaPipe Tasks Vision in the browser"],
        ],
        widths=[1.8, 5.0],
    )
    doc.add_paragraph(
        "The custom optimized detector is the primary CPU model. A compatible generic detector is retained as a fallback when the primary MediaPipe path cannot initialize correctly on a device. The fallback improves availability, but its metrics must not be presented as the final custom detector’s metrics."
    )

    doc.add_heading("4.2 Pose verification model", level=2)
    add_table(
        doc,
        ["Property", "Pose verifier"],
        [
            ["Model", "MediaPipe PoseLandmarker Lite"],
            ["Path", "lib/mediapipe/models/pose_landmarker_lite.task"],
            ["Purpose", "Confirm human structure when pose evidence is available"],
            ["Use", "Verification and duplicate association; not the primary detector"],
            ["Limitation", "May fail on small, dark, heavily occluded, or partial people"],
        ],
        widths=[1.8, 5.0],
    )

    doc.add_heading("4.3 Separate Python research model", level=2)
    add_table(
        doc,
        ["Property", "Python baseline/core"],
        [
            ["Model family", "YOLOX anchor-free detector"],
            ["Format", "INT8 ONNX, approximately 8.659 MB"],
            ["Path", "evaluation/models/object_detection_yolox_2022nov_int8.onnx"],
            ["SHA-256", "01a3b0f400b30bc1e45230e991b2e499ab42622485a330021947333fbaf03935"],
            ["Single-scale method", "One 640 × 640 full-frame scan"],
            ["Multi-scale method", "Full frame plus four overlapping crops, geometry filtering, fusion, temporal count stabilization"],
            ["Purpose", "Reproducible Python baseline and condition/failure analysis"],
        ],
        widths=[1.8, 5.0],
    )
    add_callout(
        doc,
        "Important distinction",
        "The public website uses the browser TFLite/MediaPipe pipeline. The Python YOLOX/ONNX results are a separate research baseline. Do not combine their FPS or metric values in one claim.",
        LIGHT_YELLOW,
    )

    doc.add_heading("5. Dataset", level=1)
    doc.add_paragraph(
        "The primary dataset is CCTV Indoor Person Detection v1 from Roboflow Universe, licensed under CC BY 4.0. It contains one object class: person. Annotations are stored as Pascal VOC XML boxes."
    )
    add_table(
        doc,
        ["Split", "Original source groups", "Images", "Person boxes", "Purpose"],
        [
            ["Train", "438", "1,072", "8,332", "Fit model weights and apply augmentation"],
            ["Validation", "61", "145", "1,051", "Select model and thresholds"],
            ["Locked test", "53", "133", "1,056", "Final unbiased report"],
            ["Total", "552", "1,350", "10,439", "One person class"],
        ],
        widths=[1.0, 1.25, 0.8, 1.0, 2.7],
    )
    doc.add_heading("5.1 Leakage prevention", level=2)
    doc.add_paragraph(
        "The public export contains augmented versions of the same original image. The project groups every augmented copy under its original source ID and assigns the entire group to one split. This prevents a brighter, rotated, or cropped copy of a training scene from appearing in validation or test. The 133-image test split was kept locked during model and threshold selection."
    )
    doc.add_heading("5.2 Annotation audit", level=2)
    add_bullets(
        doc,
        [
            "Checked image/XML pairs, class names, malformed boxes, and source grouping.",
            "Clamped 203 coordinates that extended outside image boundaries.",
            "Kept the one-class definition consistent: one complete visible person per box.",
            "Did not remove difficult test images after seeing predictions.",
        ],
    )
    doc.add_heading("5.3 Additional data experiments", level=2)
    doc.add_paragraph(
        "Additional Kaggle, pedestrian, hard-negative, and classroom sources were audited. They were not automatically accepted. A 1,339-image pedestrian VOC combination reduced AP50 from 28.86% to 14.18%. A classroom combination using 2,586 images produced 5.57% AP50 because some labels represented behaviors or overlapping regions rather than one complete person. These failed experiments showed that annotation consistency and deployment similarity matter more than total image count."
    )

    doc.add_heading("6. Preprocessing and Augmentation", level=1)
    add_table(
        doc,
        ["Operation", "Setting / purpose"],
        [
            ["EXIF orientation", "Normalize images before box conversion"],
            ["Source resize", "640 × 640 stretch in the exported dataset"],
            ["Random crop", "0–15%"],
            ["Rotation", "Up to ±15°"],
            ["Brightness", "Up to ±25%"],
            ["Gaussian blur", "0–1.1 pixels"],
            ["Salt-and-pepper noise", "Approximately 1.37%"],
            ["Browser preparation", "Rotation correction and aspect-preserving downscale"],
        ],
        widths=[2.0, 4.8],
    )
    add_picture_if_exists(
        doc,
        ROOT / "evidence" / "preprocessing_comparison.jpg",
        6.4,
        "Figure 2. Preprocessing comparison used to verify the image path.",
    )
    doc.add_paragraph(
        "Augmentation introduces expected variation, but excessive or unrealistic augmentation can reduce performance. The validation split is therefore used to decide whether a preprocessing or augmentation change is helpful."
    )

    doc.add_heading("7. Training Process", level=1)
    add_numbered(
        doc,
        [
            "Audit the raw images and Pascal VOC annotations.",
            "Create source-grouped train, validation, and test manifests.",
            "Prepare EfficientDet-compatible 320 × 320 RGB records and apply controlled augmentations.",
            "Initialize a compact pretrained detector and fine-tune it for the person class.",
            "Evaluate each epoch/candidate on validation data; do not tune on the locked test.",
            "Export the selected candidate to TFLite and verify its MediaPipe browser compatibility.",
            "Run the exact browser-path evaluator, select the operating threshold on validation, and freeze the candidate.",
            "Run the locked test once for final reporting and retain failures as evidence.",
        ],
    )
    add_table(
        doc,
        ["Training component", "Repository location"],
        [
            ["Primary training script", "training/train_efficientdet_lite.py"],
            ["Primary VOC preparation", "training/prepare_voc.py"],
            ["Extended-data preparation", "training/prepare_extended_person_voc.py"],
            ["Classroom preparation", "training/prepare_classroom_person_voc.py"],
            ["Browser-path evaluator", "training/evaluate_browser_tflite.py"],
            ["Experiment log", "training/EXPERIMENT_RESULTS.md"],
            ["Dataset documentation", "reports/DATA_CARD.md"],
        ],
        widths=[2.1, 4.7],
    )
    doc.add_heading("7.1 Candidate experiment summary", level=2)
    add_table(
        doc,
        ["Candidate", "Change", "AP50", "Outcome"],
        [
            ["CCTV epoch 23", "Primary CCTV data", "28.86% in Model Maker", "Promoted after browser testing"],
            ["Extended v2 epoch 10", "Mixed additional sources", "20.56%", "Rejected"],
            ["Hard-negative v2 epoch 15", "Audited non-person negatives", "26.28%", "Rejected; closest candidate"],
            ["Classroom v1 epoch 5", "CCTV + 2,586 classroom images", "5.57%", "Rejected; label/domain mismatch"],
        ],
        widths=[1.7, 2.6, 1.1, 1.5],
    )

    doc.add_heading("8. Testing and Evaluation", level=1)
    doc.add_heading("8.1 Locked-test protocol", level=2)
    add_table(
        doc,
        ["Test item", "Setting"],
        [
            ["Test set", "133 images and 1,056 ground-truth people"],
            ["Split rule", "Grouped by original source; no augmented-source leakage"],
            ["Random seed", "42 for reproducible Python evaluation"],
            ["Detection match", "IoU ≥ 0.50"],
            ["Browser confidence", "0.26"],
            ["Primary metrics", "Precision, recall, F1, AP50, mAP50–95, count MAE, FPS"],
            ["Failure evidence", "Per-image CSV, condition breakdown, failure counts, and annotated gallery"],
        ],
        widths=[1.8, 5.0],
    )
    doc.add_heading("8.2 Metric definitions", level=2)
    add_table(
        doc,
        ["Metric", "Meaning", "Desired direction"],
        [
            ["Precision", "TP ÷ (TP + FP): fraction of predicted people that are correct", "Higher"],
            ["Recall", "TP ÷ (TP + FN): fraction of labeled people that are found", "Higher"],
            ["F1", "Harmonic mean of precision and recall", "Higher"],
            ["IoU", "Predicted/ground-truth overlap: intersection ÷ union", "Higher"],
            ["AP50", "Area under the precision–recall curve at IoU 0.50", "Higher"],
            ["mAP50–95", "Mean AP across IoU 0.50 to 0.95", "Higher"],
            ["Count MAE", "Average absolute difference between predicted and true count", "Lower"],
            ["FPS", "Frames processed per second under the stated benchmark", "Higher, with scope stated"],
        ],
        widths=[1.2, 4.7, 0.9],
    )
    add_callout(
        doc,
        "Why the project does not report one conventional accuracy percentage",
        "Object detection does not have a meaningful fixed number of true-negative background boxes. An image contains an effectively unlimited number of places where no person exists. Precision, recall, F1, AP, IoU, count MAE, and speed are more informative and less misleading.",
        LIGHT_YELLOW,
    )

    doc.add_heading("9. Measured Results", level=1)
    doc.add_heading("9.1 Final browser-detector result", level=2)
    add_table(
        doc,
        ["Precision", "Recall", "F1", "AP50", "mAP50–95", "Count MAE", "CPU FPS"],
        [["40.89%", "28.69%", "33.72%", "24.49%", "8.18%", "4.20", "31.64"]],
        font_size=9,
    )
    doc.add_paragraph(
        "These figures measure the final custom detector through the exact MediaPipe/TFLite browser inference path on the locked test. They exclude camera capture, drawing, pose verification, duplicate suppression, and temporal tracking. The 31.64 FPS result is therefore detector-only CPU speed, not guaranteed end-to-end phone FPS."
    )
    doc.add_heading("9.2 Improvement over the earlier generic browser detector", level=2)
    add_table(
        doc,
        ["Detector", "Precision", "Recall", "F1", "AP50", "mAP50–95", "MAE", "FPS"],
        [
            ["Earlier generic", "38.84%", "15.81%", "22.48%", "15.46%", "5.00%", "5.01", "13.91"],
            ["Final custom", "40.89%", "28.69%", "33.72%", "24.49%", "8.18%", "4.20", "31.64"],
            ["Difference", "+2.05 pp", "+12.88 pp", "+11.24 pp", "+9.03 pp", "+3.18 pp", "−0.81", "+17.73"],
        ],
        font_size=8.1,
    )
    doc.add_heading("9.3 Separate Python pipeline result", level=2)
    add_table(
        doc,
        ["Method", "Precision", "Recall", "F1", "AP50", "mAP50–95", "Count MAE", "CPU FPS"],
        [
            ["Single-scale baseline", "59.84%", "7.20%", "12.85%", "6.19%", "2.83%", "7.0000", "2.25"],
            ["Multi-scale core", "53.08%", "14.68%", "23.00%", "11.66%", "4.73%", "5.8346", "0.44"],
        ],
        font_size=8.1,
    )
    doc.add_paragraph(
        "The multi-scale Python method improves recall, F1, AP, and count error, but it is much slower because it runs the full frame and four overlapping crops. It is useful for controlled evaluation and diagnosis, not smooth live video."
    )
    doc.add_heading("9.4 Condition analysis", level=2)
    add_table(
        doc,
        ["Condition", "Images", "Precision", "Recall", "F1", "Count MAE"],
        [
            ["Dense crowd / occlusion", "36", "56.85%", "13.50%", "21.81%", "13.0278"],
            ["Low light", "13", "41.18%", "8.24%", "13.73%", "5.2308"],
            ["Partial person at edge", "11", "83.33%", "24.39%", "37.74%", "2.6364"],
            ["Small or distant people", "56", "49.04%", "17.71%", "26.02%", "3.4286"],
            ["Standard indoor view", "17", "30.77%", "14.81%", "20.00%", "1.0588"],
        ],
        widths=[2.1, 0.7, 1.0, 0.9, 0.8, 1.2],
    )

    doc.add_heading("10. Browser Postprocessing and Count Stability", level=1)
    doc.add_heading("10.1 Duplicate suppression", level=2)
    doc.add_paragraph(
        "A detector can produce several boxes for the same person: a face box, torso box, full-body box, or separate boxes from full-frame and zoom scans. SHEMBOT applies overlap-based NMS, containment checks, center/proximity comparisons, pose association, and cross-scan merging before a candidate is counted."
    )
    doc.add_heading("10.2 Temporal confirmation", level=2)
    doc.add_paragraph(
        "Accepted boxes are associated with tracks across frames. Strong detector-plus-pose evidence may be confirmed immediately, while uncertain boxes require persistence. A valid track is held for about 2.2 seconds to reduce one-frame flicker. Holding for too long would keep a departed person counted; holding for too little would cause frequent disappearance."
    )
    doc.add_heading("10.3 Reacquisition", level=2)
    doc.add_paragraph(
        "The loop alternates efficient scans with periodic full-frame checks. Faster full-frame reacquisition reduces the time needed to detect a person again after motion, blur, or a low-confidence frame. Invalid zero-dimension camera frames are skipped and retried automatically instead of pausing detection."
    )

    doc.add_heading("11. Application Features", level=1)
    add_bullets(
        doc,
        [
            "Start/stop live camera detection and switch front/rear camera.",
            "Person-only boxes, confidence values, stabilized count, and device FPS indicator.",
            "Maximum room-capacity setting and automatic capacity status.",
            "Selectable detection area to exclude shelves, roads, beds, roofs, and other distractors.",
            "Lighting and camera-quality assistance.",
            "Entry/exit counting line and local history/CSV export.",
            "Local correct/incorrect feedback capture initiated by the user.",
            "Responsive phone and desktop layouts, with readable mirrored labels.",
            "Public static deployment with vendored model and MediaPipe assets.",
        ],
    )

    doc.add_heading("12. Repository Code Map", level=1)
    add_table(
        doc,
        ["Path", "Responsibility"],
        [
            ["index.html", "Application structure, controls, cards, status panels, and camera workspace"],
            ["assets/css/styles.css", "Responsive phone/desktop design and camera/overlay styling"],
            ["src/js/boot.js", "Application startup, asset loading, status, and detector initialization"],
            ["src/js/app.js", "Camera loop, inference, verification, duplicate suppression, tracking, count logic"],
            ["lib/mediapipe/", "Vendored MediaPipe JavaScript, WASM, detector, and pose model assets"],
            ["training/", "Data preparation, training, browser-path evaluation, and experiment logs"],
            ["src/pipeline.py", "Python PersonPipeline preprocessing, inference, postprocessing, and rendering"],
            ["src/run.py", "Image, folder, video, and webcam command-line entry point"],
            ["src/evaluate.py", "Locked-test metrics, condition breakdown, speed, and failure gallery"],
            ["src/gradio_app.py", "Editable Python demonstration interface with cached/warmed model"],
            ["reports/DATA_CARD.md", "Dataset source, license, counts, split, labels, preprocessing, and gaps"],
            ["tests/", "Static smoke tests, artifact checks, camera smoke tests, and test-case records"],
            [".github/workflows/deploy-pages.yml", "GitHub Pages publication workflow"],
        ],
        widths=[2.2, 4.6],
        font_size=8.7,
    )

    doc.add_heading("13. How to Run and Reproduce", level=1)
    doc.add_heading("13.1 Public browser system", level=2)
    doc.add_paragraph(
        "Open the following URL in a current Chrome, Edge, or Safari browser, allow camera access, and select Start camera:"
    )
    add_code_block(doc, ["https://kristel1016.github.io/Shembot-v.2/"])
    doc.add_heading("13.2 Fresh clone and smoke test", level=2)
    add_code_block(
        doc,
        [
            "git clone https://github.com/kristel1016/Shembot-v.2.git",
            "cd Shembot-v.2",
            "node tests/static_smoke.test.mjs",
        ],
    )
    doc.add_heading("13.3 Python application", level=2)
    add_code_block(
        doc,
        [
            "python -m venv .venv",
            r".\.venv\Scripts\Activate.ps1",
            "python -m pip install -r requirements-app.txt",
            "python src/gradio_app.py",
        ],
    )
    doc.add_heading("13.4 Reproduce the locked Python result", level=2)
    add_code_block(
        doc,
        [
            "python src/evaluate.py --split test `",
            "  --weights evaluation/models/object_detection_yolox_2022nov_int8.onnx `",
            "  --output outputs/final",
        ],
    )
    add_callout(
        doc,
        "First-load behavior",
        "A phone may take longer on the first visit because it must download, initialize, and compile local model/WASM assets. Later visits may use the browser cache. Device CPU, memory, browser, battery mode, and an embedded in-app browser can still affect startup and live speed.",
        LIGHT_GREEN,
    )

    doc.add_heading("14. Overall Presentation Script", level=1)
    add_script_section(
        doc,
        "Opening — Member A",
        "Good day. Our project is SHEMBOT v2, a private on-device person-detection and room-counting system. It uses a phone or laptop camera, draws visible person boxes, stabilizes the count, and displays room-capacity information. Camera frames remain inside the browser and are not automatically uploaded."
    )
    add_script_section(
        doc,
        "Problem and objectives — Member A",
        "Manual room counting is slow and inconsistent, while cloud camera analytics introduces privacy and connectivity concerns. Our objectives were to detect only people, display an inspectable count, reduce duplicate and false boxes, evaluate with a source-grouped locked test, and provide a reproducible public demonstration. The system does not recognize faces or identify individuals."
    )
    add_script_section(
        doc,
        "Dataset — Member B",
        "We used the CCTV Indoor Person Detection dataset under CC BY 4.0. It contains 1,350 images and 10,439 person boxes. We divided it into 1,072 training images, 145 validation images, and 133 locked test images. To avoid leakage, all augmented versions of one original source remain in the same split. Validation is used for choices; the test set is used only for the final report."
    )
    add_script_section(
        doc,
        "Models and pipeline — Member B",
        "The public browser uses a compact custom TFLite person detector through MediaPipe. A generic detector remains only as a compatibility fallback. A lightweight pose model verifies human structure when possible. After detection, the system applies person filtering, geometry and pose checks, duplicate suppression, and temporal tracking before updating the count. The separate Python baseline uses an INT8 YOLOX ONNX model for reproducible research evaluation."
    )
    add_script_section(
        doc,
        "Training and testing — Member B",
        "We trained compact EfficientDet candidates using the source-grouped training set and selected candidates using validation evidence. We rejected several larger combined datasets because inconsistent labels and domain mismatch reduced AP50. The final browser detector was evaluated through the same MediaPipe inference path used by the website on 133 locked images containing 1,056 people."
    )
    add_script_section(
        doc,
        "Results — Member C",
        "The final detector achieved 40.89 percent precision, 28.69 percent recall, 33.72 percent F1, 24.49 percent AP50, 8.18 percent mAP50 to 95, a count MAE of 4.20, and 31.64 detector-only CPU FPS. Compared with the earlier generic browser detector, F1 improved by 11.24 percentage points, recall by 12.88 points, and AP50 by 9.03 points. Count error also decreased."
    )
    add_script_section(
        doc,
        "Metric explanation — Member C",
        "We do not call one metric accuracy because object detection has no meaningful fixed number of true-negative background boxes. Precision measures false-positive behavior, recall measures missed people, F1 balances them, AP evaluates performance across confidence, IoU measures box overlap, count MAE measures occupancy error, and FPS measures speed."
    )
    add_script_section(
        doc,
        "Limitations and conclusion — Member A",
        "The prototype works best with a stationary camera, front lighting, visible upper bodies, limited overlap, and people large enough in the frame. Low light, distance, dense crowds, posters, body fragments, and device differences remain limitations. SHEMBOT is therefore a working and measurable classroom prototype, not yet a production or safety-certified counter. Future work will collect deployment-specific classroom or laboratory data, audit complete-person labels, tune on validation, benchmark annotated videos, freeze one candidate, and run the locked test once."
    )

    doc.add_heading("15. Four-Minute Live Demonstration Script", level=1)
    add_table(
        doc,
        ["Time", "Action", "Narration", "Backup"],
        [
            ["Before", "Open direct HTTPS site, grant permission, warm detector.", "Do this before the timer.", "Use current Chrome/Safari, not an embedded Messenger browser."],
            ["0:00–0:40", "Show one well-lit person.", "The green box is an accepted person; the top number is the stabilized count.", "Use a prepared screenshot."],
            ["0:40–1:30", "Add a second person with limited overlap.", "The new count appears after verification and track confirmation.", "Replay the backup recording."],
            ["1:30–2:15", "Show camera switch and detection area.", "The ROI excludes persistent distractors and reduces unnecessary processing.", "Describe controls without switching if the camera is unstable."],
            ["2:15–3:00", "Show a difficult low-light/distance case.", "This demonstrates a measured limitation rather than a hidden failure.", "Use the saved failure gallery."],
            ["3:00–4:00", "Accept a teacher input.", "Predict the effect, test it, and explain the result using lighting, scale, occlusion, or domain shift.", "Use the Python or recorded demo if hardware fails."],
        ],
        widths=[0.8, 1.75, 3.25, 1.35],
        font_size=8.3,
    )
    doc.add_heading("Demonstration checklist", level=2)
    add_bullets(
        doc,
        [
            "Charge the phone/laptop, disable battery saver, and close camera-using applications.",
            "Use a direct current browser and test the exact live URL before class.",
            "Clean the lens and use front lighting; avoid posters or screens showing people.",
            "Prepare one easy scene, one difficult scene, screenshots, and a backup recording.",
            "Assign one driver; the other members narrate and watch the time.",
        ],
    )

    doc.add_heading("16. Defense Questions and Answers", level=1)
    qa = [
        (
            "What is the system’s accuracy?",
            "We do not use one conventional accuracy value for object detection. The final detector has 40.89% precision, 28.69% recall, 33.72% F1, 24.49% AP50, and 8.18% mAP50–95 on the locked test. Count MAE is 4.20.",
        ),
        (
            "What is IoU and what threshold did you use?",
            "IoU is the intersection area divided by the union area of the predicted and ground-truth boxes. We use IoU 0.50 for TP/FP/FN matching and AP50. mAP50–95 averages stricter thresholds from 0.50 to 0.95.",
        ),
        (
            "What happens if confidence is lowered from 0.26 to 0.20?",
            "More weak boxes will be accepted, so recall will usually increase, but false positives will also increase and precision may decrease. The correct threshold must be selected on validation data rather than one demonstration scene.",
        ),
        (
            "Why does one person sometimes have multiple boxes?",
            "The detector may respond to the face, torso, full body, or the same person at multiple scan scales. NMS, containment, center distance, pose association, and temporal tracks merge many duplicates, but difficult close-up or partial-body cases can still survive.",
        ),
        (
            "Why does detection disappear and return?",
            "Confidence changes with motion, blur, pose, lighting, and scale. A frame can fall below the threshold. The 2.2-second track hold reduces flicker, while periodic full-frame reacquisition finds the person again. A longer hold would create stale counts after the person leaves.",
        ),
        (
            "Why is the phone slower to load?",
            "The first visit must download and initialize local models and WebAssembly. Phones also have less CPU, memory, and cooling than laptops. Embedded social-media browsers can behave differently, so the direct system browser is the supported demonstration path.",
        ),
        (
            "Why did more training data make some candidates worse?",
            "Some added datasets used different camera domains, incomplete boxes, or behavior-region labels instead of complete person boxes. The model then learned an inconsistent target. Annotation quality and deployment match are more important than raw image count.",
        ),
        (
            "What would change at night or twice the distance?",
            "Performance would normally decrease. Night scenes reduce contrast and twice the distance gives fewer pixels per person. The measured low-light recall of 8.24% and small/distant F1 of 26.02% support this prediction.",
        ),
        (
            "What is the role of validation versus test?",
            "Validation is used to choose models, confidence thresholds, NMS, and preprocessing. The locked test is reserved for the final estimate. Repeatedly changing the system after viewing test results would overfit the test set.",
        ),
        (
            "Is 31.64 FPS the live phone speed?",
            "No. It is detector-only CPU speed in the browser-path evaluator. Live speed also includes camera capture, conversion, pose, duplicate suppression, tracking, and rendering, and it varies by device.",
        ),
        (
            "What is needed for real deployment?",
            "Deployment-specific labeled data, a complete annotation audit, source-grouped validation and locked testing, annotated video stability metrics, device qualification, consent and privacy procedures, monitoring, failure alerts, and a manual fallback.",
        ),
    ]
    for question, answer in qa:
        p = doc.add_paragraph()
        r = p.add_run("Q: " + question)
        r.bold = True
        r.font.color.rgb = RGBColor.from_string(BLUE)
        p = doc.add_paragraph("A: " + answer)
        p.paragraph_format.left_indent = Inches(0.2)

    doc.add_heading("17. Known Limitations and Future Work", level=1)
    add_picture_if_exists(
        doc,
        ROOT / "reports" / "milestone4_limitations_examples.jpg",
        6.5,
        "Figure 3. Representative difficult cases retained in the evaluation evidence.",
    )
    add_table(
        doc,
        ["Limitation", "Cause", "Planned improvement"],
        [
            ["Low-light misses", "Reduced contrast and weak pose landmarks", "Collect low-light target-camera positives; use controlled exposure/lighting"],
            ["Small/distant misses", "Too few person pixels", "Target-camera distant examples; efficient zoom schedule; higher effective resolution"],
            ["Dense-crowd undercount", "Occlusion and overlapping bodies", "Crowd-specific labels, occlusion augmentation, tracking evaluation"],
            ["Object/poster false positive", "Person-like shapes or images", "Hard negatives and end-to-end temporal/pose validation"],
            ["Duplicate body boxes", "Part/full-body and multi-scale proposals", "Tune containment/NMS and train consistent complete-person boxes"],
            ["Device startup/runtime failure", "WASM/model compatibility and limited resources", "Device matrix, fallback model, cold-start measurement"],
        ],
        widths=[1.55, 2.4, 2.85],
        font_size=8.5,
    )
    add_numbered(
        doc,
        [
            "Collect and label deployment-specific classroom/laboratory positives and negatives.",
            "Audit every annotation and keep source scenes grouped.",
            "Train a compact detector from general person weights.",
            "Select model and thresholds using validation only.",
            "Improve duplicate and temporal filters using an annotated video benchmark.",
            "Optimize inference speed and cold-start behavior per device.",
            "Freeze the candidate, then run the locked test once.",
            "Compare with the present metrics and document both improvements and regressions.",
        ],
    )

    doc.add_heading("18. Final Summary", level=1)
    doc.add_paragraph(
        "SHEMBOT v2 is a complete, demonstrable computer-vision pipeline: it has an input, model inference, human verification, duplicate and temporal postprocessing, visible output, dataset documentation, training code, reproducible tests, failure analysis, and public deployment. The final custom browser detector is measurably better than the earlier generic detector, particularly in recall, F1, AP50, count error, and detector-only speed. Its absolute recall and difficult-condition results show that it is not yet production-ready. The most valuable next step is not a random larger dataset, but accurately labeled images and videos from the intended classroom or laboratory setup."
    )
    add_callout(
        doc,
        "One-sentence defense answer",
        "SHEMBOT is a privacy-preserving browser people counter whose final compact detector improved the baseline on a locked source-grouped test set, while the documented low-light, distance, crowd, and domain-shift failures define the work still required for real deployment.",
        LIGHT_GREEN,
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build_document()
