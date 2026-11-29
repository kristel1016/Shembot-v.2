"""Create expanded slide content and speaker notes for the Milestone 4 presentation."""

from __future__ import annotations

import json
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "outputs" / "milestone4_final" / "metrics.json"
DESTINATION = ROOT / "reports" / "MILESTONE_4_PPT_CONTENT_AND_SPEAKER_NOTES.docx"
BLUE = "2455C3"
DARK_BLUE = "173D8F"
LIGHT_BLUE = "EAF0FC"
LIGHT_GREEN = "E7F8F0"
LIGHT_YELLOW = "FFF5D9"
GRAY = "666A73"


def shade(cell, fill: str) -> None:
    properties = cell._tc.get_or_add_tcPr()
    element = properties.find(qn("w:shd"))
    if element is None:
        element = OxmlElement("w:shd")
        properties.append(element)
    element.set(qn("w:fill"), fill)


def set_cell(cell, text: str, *, bold: bool = False, fill: str | None = None, size: float = 9) -> None:
    cell.text = ""
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    if fill:
        shade(cell, fill)
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(str(text))
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.bold = bold


def title(document: Document, text: str, subtitle: str | None = None) -> None:
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(3)
    run = paragraph.add_run(text)
    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(20)
    run.font.color.rgb = RGBColor.from_string(BLUE)
    if subtitle:
        paragraph = document.add_paragraph()
        paragraph.paragraph_format.space_after = Pt(8)
        run = paragraph.add_run(subtitle)
        run.font.name = "Arial"
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor.from_string(GRAY)


def heading(document: Document, text: str, *, color: str = BLUE, size: float = 12.5) -> None:
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(5)
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.keep_with_next = True
    run = paragraph.add_run(text)
    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)


def body(document: Document, text: str, *, italic: bool = False) -> None:
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(4)
    paragraph.paragraph_format.line_spacing = 1.08
    run = paragraph.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(9.4)
    run.italic = italic


def bullet(document: Document, text: str) -> None:
    paragraph = document.add_paragraph(style="List Bullet")
    paragraph.paragraph_format.left_indent = Inches(0.25)
    paragraph.paragraph_format.first_line_indent = Inches(-0.12)
    paragraph.paragraph_format.space_after = Pt(1.5)
    run = paragraph.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(9.2)


def callout(document: Document, label: str, text: str, fill: str = LIGHT_GREEN) -> None:
    table = document.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    cell = table.cell(0, 0)
    shade(cell, fill)
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(f"{label}: ")
    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(9)
    run = paragraph.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(9)


def table(document: Document, headers: list[str], rows: list[list[str]]) -> None:
    item = document.add_table(rows=1, cols=len(headers))
    item.style = "Table Grid"
    item.alignment = WD_TABLE_ALIGNMENT.CENTER
    for index, value in enumerate(headers):
        set_cell(item.cell(0, index), value, bold=True, fill=LIGHT_BLUE, size=8.5)
    for values in rows:
        cells = item.add_row().cells
        for index, value in enumerate(values):
            set_cell(cells[index], value, size=8.2)


def new_slide(document: Document, number: int, slide_title: str, purpose: str) -> None:
    if number > 1:
        document.add_section(WD_SECTION.NEW_PAGE)
    title(document, f"Slide {number}: {slide_title}", purpose)


def on_slide(document: Document, items: list[str]) -> None:
    heading(document, "Suggested text to place on the slide")
    for item in items:
        bullet(document, item)


def notes(document: Document, paragraphs: list[str]) -> None:
    heading(document, "Expanded presenter notes")
    for paragraph in paragraphs:
        body(document, paragraph)


def visual(document: Document, recommendation: str) -> None:
    callout(document, "Recommended visual", recommendation, LIGHT_BLUE)


def create_document() -> None:
    payload = json.loads(METRICS.read_text(encoding="utf-8"))
    baseline = next(item for item in payload["methods"] if item["method"] == "baseline_single_scale")
    core = next(item for item in payload["methods"] if item["method"] == "core_multiscale")

    document = Document()
    section = document.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.6)
    section.left_margin = Inches(0.7)
    section.right_margin = Inches(0.7)

    header = section.header.paragraphs[0]
    header.text = "CSST 106 — Computer Vision Final Project | SHEMBOT v2"
    header.runs[0].font.name = "Arial"
    header.runs[0].font.size = Pt(8)
    header.runs[0].font.color.rgb = RGBColor.from_string(GRAY)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer_run = footer.add_run("Milestone 4 presentation content and speaker notes")
    footer_run.font.name = "Arial"
    footer_run.font.size = Pt(8)
    footer_run.font.color.rgb = RGBColor.from_string(GRAY)

    title(document, "SHEMBOT v2 — Expanded PowerPoint Content and Speaker Notes",
          "Milestone 4: Application, Evaluation, and Documentation | Editable presentation guide")
    body(document, "This document contains longer explanations for the presentation. Keep the actual slides concise: use the suggested slide text, then use the expanded notes while presenting. Twelve slide options are supplied; the checkpoint requires at least eight slides.")
    callout(document, "Important metric note", "The percentages shown beside live boxes are detector confidence scores. They are not overall system accuracy. Use the locked-test precision, recall, F1, AP, and MAE values in this document when discussing measured performance.", LIGHT_YELLOW)

    heading(document, "Recommended presentation flow")
    table(document, ["Part", "Slides", "Suggested time"], [
        ["Problem and objectives", "1–3", "1.5 minutes"],
        ["Data and method", "4–6", "2.0 minutes"],
        ["Results and examples", "7–9", "2.5 minutes"],
        ["Limitations, demo, next steps", "10–12", "2.0 minutes"],
    ])

    new_slide(document, 1, "Title and project identity", "Introduce the project and establish its privacy-first purpose.")
    on_slide(document, [
        "SHEMBOT v2: On-device Person Detection and Counting",
        "Milestone 4 — Application, Evaluation, and Documentation",
        "Team members, course/section, and presentation date",
        "Live site: https://kristel1016.github.io/Shembot-v.2/",
    ])
    notes(document, [
        "SHEMBOT is a computer-vision system that detects and counts people from a phone, laptop, or fixed camera. Its intended use is room monitoring and capacity awareness without requiring camera frames to be uploaded to an external server.",
        "For Milestone 4, the project is no longer only a model or command-line experiment. It now includes a usable interface, reproducible evaluation, planned test cases, condition-level analysis, documentation, presentation slides, and a backup demonstration.",
    ])
    visual(document, "Use the SHEMBOT logo and one clean screenshot of the live interface. Avoid placing a full results table on the title slide.")

    new_slide(document, 2, "Problem and motivation", "Explain why a person-counting system is needed and why the problem is difficult.")
    on_slide(document, [
        "Manual counting is inconsistent and difficult to maintain continuously.",
        "General detectors can mistake objects or body parts for separate people.",
        "Crowding, distance, low light, occlusion, and camera motion reduce reliability.",
        "Cloud processing creates privacy and connectivity concerns.",
    ])
    notes(document, [
        "The main problem is not simply drawing a box around an obvious person. A practical counter must avoid increasing the count when the same person produces overlapping boxes, when only an arm or leg is visible, or when furniture and decorations resemble a human shape.",
        "The user tests showed several concrete problems: duplicate boxes on one person, boxes around bedding or household objects, missed distant people, and unstable detections that disappear after a frame. These observations shaped the post-processing and the need for a clear limitations section.",
        "On-device processing is important because camera frames can remain on the user's device. It also allows the prototype to operate without maintaining a separate cloud inference server, although the device's speed and memory become part of the design constraints.",
    ])
    visual(document, "Use a three-column problem graphic: false duplicate, missed distant person, and false object detection. Add a privacy icon for local processing.")

    new_slide(document, 3, "Objectives and scope", "State what the project is expected to accomplish at this checkpoint.")
    on_slide(document, [
        "Detect only the person class and display confidence for each accepted box.",
        "Produce a stable live count and configurable room-capacity status.",
        "Provide camera switching, detection area, and local entry/exit tools.",
        "Evaluate the method on a frozen test split and report failures honestly.",
        "Keep frames private and process them on the user's device.",
    ])
    notes(document, [
        "The functional objective is a visible end-to-end result: raw camera or image input should become an annotated output without manual intermediate steps. The interface must expose the main features rather than requiring users to edit source code or run separate scripts for every function.",
        "The evaluation objective is equally important. A high confidence label on one frame does not prove that the complete system is accurate. Therefore, the project reports precision, recall, F1, AP50, mAP50–95, count mean absolute error, processing time, and condition-specific behavior on a fixed test set.",
        "This checkpoint does not claim production readiness. The scope is an 80% working application with reproducible evidence and a clearly defined remaining plan.",
    ])
    visual(document, "Show five objective icons: person box, people count, controls, evaluation chart, and privacy shield.")

    new_slide(document, 4, "Dataset and split strategy", "Describe the primary dataset, secondary data experiments, and leakage prevention.")
    on_slide(document, [
        "Primary dataset: CCTV Indoor Person Detection v1 (Roboflow, CC BY 4.0).",
        "1,350 images and 10,439 annotated person boxes.",
        "Train: 1,072 images | Validation: 145 | Locked test: 133.",
        "Source-grouped split prevents augmented versions of one scene from leaking across splits.",
        "Kaggle datasets were audited as secondary data; weaker or incomplete labels were not deployed.",
    ])
    table(document, ["Split", "Source groups", "Images", "Person boxes"], [
        ["Train", "438", "1,072", "8,332"],
        ["Validation", "61", "145", "1,051"],
        ["Locked test", "53", "133", "1,056"],
        ["Total", "552", "1,350", "10,439"],
    ])
    notes(document, [
        "The primary evaluation data contains one class: person. It was exported in Pascal VOC format and audited so that image and annotation pairs are complete. Out-of-bounds coordinates were clamped to valid image boundaries.",
        "The split is grouped by the original source, not only by filename. This matters because the export contains augmented versions of images. If a rotated or brightness-adjusted copy of a training scene appeared in the test set, the reported result would be overly optimistic.",
        "The team also examined Kaggle data. The Human Detection archive mainly provides classification images rather than boxes, while one pedestrian video set does not exhaustively label every person. Another 1,339-image VOC pedestrian set was tested in a combined experiment, but its domain shift reduced locked-test AP50 from 0.2886 to 0.1418. It was therefore not selected as the deployed checkpoint. This explains how two data sources were explored without claiming that every downloaded image was suitable for training.",
    ])
    visual(document, "Use a train/validation/test split diagram and a small note: 'Test set untouched during tuning.'")

    new_slide(document, 5, "Methodology and preprocessing", "Explain how input becomes model-ready data and why multi-scale processing is used.")
    on_slide(document, [
        "Input: uploaded image, camera frame, video, or webcam.",
        "Preprocess: orientation handling, resize, color conversion, and normalization.",
        "Inference: YOLOX person proposals on the full frame plus overlapping crops.",
        "Postprocess: person filtering, geometry checks, NMS, containment suppression, and fusion.",
        "Output: annotated boxes, confidence, count, processing time, and FPS.",
    ])
    notes(document, [
        "The evaluated Python pipeline separates preprocessing, inference, post-processing, and rendering. Keeping these stages separate makes the code testable and makes it possible to identify whether an error is caused by image preparation, the detector, or duplicate filtering.",
        "The baseline performs one full-frame scan. The core method adds overlapping crops so that small or distant people occupy more pixels before inference. The resulting candidates are mapped back to the original image, filtered by geometry, and merged using non-maximum suppression and containment-aware duplicate removal.",
        "Multi-scale processing improves recall, but it performs more inference work. This creates the main accuracy-versus-speed trade-off shown in the results slide.",
    ])
    visual(document, "Insert reports/milestone4_workflow.png. Animate the five stages only if presentation software and time allow.")

    new_slide(document, 6, "Application and implemented features", "Show that the main method is integrated into a usable interface.")
    on_slide(document, [
        "Mobile-first live browser application with on-device processing.",
        "Editable Gradio interface for upload, webcam, and clipboard inputs.",
        "Visible boxes, confidence, live count, capacity status, time, and FPS.",
        "Camera switching, detection-area control, entry/exit counting, and local CSV history.",
        "The Python model is cached and warmed once instead of reloading per request.",
    ])
    notes(document, [
        "There are two application paths and they should be described separately. The public GitHub Pages interface uses the browser camera with MediaPipe-based detection and verification. The Gradio application wraps the exact Python pipeline used by run.py and evaluate.py, making the evaluated method easy to demonstrate using uploads or a webcam.",
        "Caching the model is a specific Milestone 4 requirement. Loading a neural-network model for every image would add unnecessary delay and create inconsistent timing. The Gradio get_pipeline function uses a one-item cache, and the model is warmed before the interface begins serving requests.",
        "Privacy is maintained in the public browser interface because frames are processed locally. Incorrect examples are saved only when the user explicitly requests a local download.",
    ])
    visual(document, "Use one interface screenshot with numbered callouts for count, boxes, confidence, camera switch, ROI, and capacity status.")

    new_slide(document, 7, "Experiments: baseline versus current method", "Present the main quantitative comparison and explain the trade-off.")
    on_slide(document, [
        f"Core F1 increased from {baseline['f1']:.4f} to {core['f1']:.4f}.",
        f"Recall increased from {baseline['recall']:.4f} to {core['recall']:.4f}.",
        f"AP50 increased from {baseline['ap50']:.4f} to {core['ap50']:.4f}.",
        f"Count MAE improved from {baseline['count_mae']:.4f} to {core['count_mae']:.4f}.",
        f"CPU speed decreased from {baseline['mean_fps']:.2f} FPS to {core['mean_fps']:.2f} FPS.",
    ])
    table(document, ["Method", "Precision", "Recall", "F1", "AP50", "mAP50–95", "MAE", "FPS"], [
        ["Single-scale baseline", f"{baseline['precision']:.4f}", f"{baseline['recall']:.4f}", f"{baseline['f1']:.4f}", f"{baseline['ap50']:.4f}", f"{baseline['map50_95']:.4f}", f"{baseline['count_mae']:.4f}", f"{baseline['mean_fps']:.2f}"],
        ["Multi-scale core", f"{core['precision']:.4f}", f"{core['recall']:.4f}", f"{core['f1']:.4f}", f"{core['ap50']:.4f}", f"{core['map50_95']:.4f}", f"{core['count_mae']:.4f}", f"{core['mean_fps']:.2f}"],
    ])
    notes(document, [
        "The multi-scale core finds more of the annotated people, which raises recall, F1, AP50, and mAP50–95. It also lowers the average absolute counting error by about 1.17 people per image. Precision decreases because the additional crop proposals also produce more false positives.",
        "The speed result must be stated honestly: the deterministic CPU evaluation excludes one warm-up inference, uses a fixed single-thread OpenCV setting, and averages 0.44 FPS for the multi-scale method. This is suitable for reproducible image evaluation and low-rate monitoring, but it is not smooth real-time CPU video.",
        "Checkpoint 4 keeps the same detector weights and thresholds as the previous reproducible checkpoint. The main progress is the interface, fixed metadata, test plan, condition breakdown, failure analysis, and documentation—not an unsupported claim of a newly trained high-accuracy model.",
    ])
    callout(document, "How to explain the metrics", "Precision asks how many predicted boxes were correct. Recall asks how many real people were found. F1 balances precision and recall. AP measures detection quality across confidence thresholds. MAE measures the average count error.", LIGHT_YELLOW)
    visual(document, "Use a grouped bar chart for F1, AP50, and recall, plus a separate speed callout. Do not call box confidence 'accuracy.'")

    new_slide(document, 8, "Performance by condition", "Show where the system performs better or worse.")
    on_slide(document, [
        "Dense crowd/occlusion: largest count MAE (13.03).",
        "Low light: lowest recall (0.0824).",
        "Partial people at frame edge: highest condition F1 (0.3774).",
        "Small/distant people: F1 0.2602 and MAE 3.43.",
        "Lighting, scale, and overlap are stronger causes than motion alone.",
    ])
    table(document, ["Condition", "Images", "Precision", "Recall", "F1", "Count MAE"], [
        [item["condition"], str(item["images"]), f"{item['precision']:.4f}", f"{item['recall']:.4f}", f"{item['f1']:.4f}", f"{item['count_mae']:.4f}"]
        for item in payload["condition_breakdown"]
    ])
    notes(document, [
        "Breaking results down by condition is more useful than presenting only one overall number. Dense scenes contain many overlapping and very small people, so even a modest per-person miss rate creates a large count error. Low light reduces contrast and fine detail, which lowers detector confidence and recall.",
        "The condition labels are assigned deterministically from image measurements and annotations: mean brightness, blur/detail, ground-truth count, smallest annotated person area, and whether a person touches the frame boundary. This makes the breakdown reproducible rather than subjective.",
        "The results suggest concrete improvements: collect low-light phone data, include small people at realistic distances, add occluded-body examples, and use hard negatives for household objects and printed people.",
    ])
    visual(document, "Use a horizontal bar chart of count MAE by condition. Highlight dense crowds and low light in warning colors.")

    new_slide(document, 9, "Test cases and sample outputs", "Demonstrate that easy and difficult cases were planned and recorded.")
    on_slide(document, [
        "12 fixed cases selected from the locked test split.",
        "10 cases are hard/edge cases: low light, crowding, small people, or frame-edge crops.",
        "Expected and actual counts plus TP/FP/FN are recorded.",
        "2 of 12 selected cases achieved the exact count; incorrect localization is still noted.",
        "Failed examples remain in the presentation as evidence and are not hidden.",
    ])
    notes(document, [
        "The test-case document separates count correctness from localization correctness. A predicted count can equal the annotated count while still containing one false positive and one missed person. For this reason, TP, FP, and FN are shown beside the count result.",
        "The low pass rate in this intentionally difficult subset is a limitation, not a formatting error. The purpose of the cases is to stress the system under conditions already seen in user testing. Showing failures supports the improvement plan and avoids selecting only known-good demo images.",
        "During the live demonstration, run the cases in the written order, then accept a teacher-provided image without changing the threshold. Afterward, run evaluate.py to confirm that the printed metrics match the report.",
    ])
    visual(document, "Use a 2×2 collage: correct-looking output, low-light miss, crowded scene, and object/body-part false positive. Include expected versus actual under each image.")

    new_slide(document, 10, "Limitations and operating conditions", "State the safe use conditions and what the system cannot yet guarantee.")
    on_slide(document, [
        "Recommended: stationary camera, clean lens, even front lighting, and visible upper bodies.",
        "Use a detection area to exclude posters, mirrors, shelves, roads, or unrelated spaces.",
        "Known failures: dark scenes, severe overlap, tiny/distant people, partial bodies, and human-like objects.",
        "Python multi-scale CPU processing is not real-time at 0.44 FPS.",
        "The current checkpoint is not ready for safety-critical or fully autonomous deployment.",
    ])
    notes(document, [
        "The camera should be mounted high enough to see the occupied space but not so far away that every person becomes only a few pixels wide. A stable viewpoint and even lighting improve both detector confidence and temporal stability.",
        "The detection-area control is an important practical feature. If the application only needs to monitor a doorway or room section, excluding static distractions can reduce false positives without changing the model.",
        "Printed photographs, mirrors, mannequins, dolls, piles of clothing, bedding, furniture, vehicles, pets, and isolated body regions should be included as hard-negative training examples. These are directly related to the false detections observed during testing.",
    ])
    visual(document, "Insert reports/milestone4_limitations_examples.jpg and place short cause labels over the four examples.")

    new_slide(document, 11, "Live demonstration plan", "Show exactly how the team will prove that the application and evaluation work.")
    on_slide(document, [
        "1. Open the public HTTPS site or start the Gradio interface.",
        "2. Demonstrate camera/upload input, person boxes, confidence, count, and timing.",
        "3. Run planned normal and hard cases, followed by a teacher-provided input.",
        "4. Run evaluate.py from the cp4-80 tag and compare the result with the report.",
        "5. Use the backup MP4 only if live camera or network access fails.",
    ])
    notes(document, [
        "Before presenting, confirm camera permission, HTTPS access, rear/front camera switching, and the current device's performance. Keep the test images locally available so that the demonstration is not dependent on downloading files during class.",
        "The exact reproducibility command is: python src/evaluate.py --split test --weights evaluation/models/object_detection_yolox_2022nov_int8.onnx --output outputs/milestone4_final. The expected current F1 is 0.229970 and count MAE is 5.834586.",
        "The technical backup video presents the workflow, metrics, and limitations. A narrated end-to-end screen recording should still be made for the final submission.",
    ])
    visual(document, "Use a five-step demo timeline with a checkmark beside each completed step.")

    new_slide(document, 12, "Remaining work and conclusion", "End with an honest summary of progress and the planned path to the final system.")
    on_slide(document, [
        "Collect at least 300 phone-specific hard negatives and partial-body positives.",
        "Train and tune using train/validation only; rerun the locked test after freezing the candidate.",
        "Optimize crop scheduling and benchmark mobile/laptop speed.",
        "Complete narrated demo, final report, references, and repository audit.",
        "Milestone 4 delivers the full application and evidence package, but recall and speed remain priorities.",
    ])
    notes(document, [
        "The next training set should match the actual deployment environment. More public CCTV images alone are unlikely to correct phone-camera object false positives. Data should include the real distances, angles, rooms, lighting, partial bodies, and confusing objects observed during user testing.",
        "Thresholds and post-processing must be selected using validation data only. The locked test should be rerun only after the new candidate is fixed, otherwise repeated test-driven tuning would make the final metrics unreliable.",
        "The main conclusion is that SHEMBOT has reached an integrated, demonstrable checkpoint with reproducible evidence. The results show measurable improvement over the single-scale baseline, but they also clearly identify the remaining limitations instead of overstating accuracy.",
    ])
    callout(document, "Closing statement", "SHEMBOT demonstrates a complete privacy-first person-counting workflow. The next step is deployment-specific data collection and optimization so that improved recall does not bring back duplicate or object false positives.", LIGHT_GREEN)
    visual(document, "Finish with a simple progress graphic: Application ✓, Evaluation ✓, Documentation ✓, Deployment-specific retraining → Next.")

    document.add_section(WD_SECTION.NEW_PAGE)
    title(document, "Appendix: Useful facts for questions", "Short answers the presenters can use during the question-and-answer portion")
    qa = [
        ("What is the system's accuracy?", "Object detection does not have one useful accuracy number because true negatives are not well-defined. Report precision 0.5308, recall 0.1468, F1 0.2300, AP50 0.1166, mAP50–95 0.0473, and count MAE 5.8346 on the locked test."),
        ("What does the percentage on the box mean?", "It is the model's confidence for that individual prediction, not the overall accuracy of the system."),
        ("Why is recall low?", "Many annotated people are small, distant, dark, or heavily occluded. The current generic model and input resolution miss these cases."),
        ("Why use multi-scale inference?", "Overlapping crops enlarge small people before inference, improving recall and AP. It also increases false proposals and CPU processing time."),
        ("Why were not all Kaggle images used?", "Some archives lack bounding boxes or exhaustive labels. A combined VOC experiment also reduced AP50 on the locked target-domain test, so it was not deployed."),
        ("Are frames uploaded?", "The public browser application performs inference locally. The app does not automatically upload camera frames or feedback samples."),
        ("What is needed to improve precision?", "Deployment-specific hard negatives, correct whole-person annotations, stricter duplicate/body-part verification, and validation-based threshold tuning."),
        ("What is needed to improve recall?", "More close, distant, low-light, and occluded positive samples; improved input resolution or a stronger detector; and efficient multi-scale processing."),
    ]
    table(document, ["Possible question", "Suggested answer"], [[question, answer] for question, answer in qa])

    heading(document, "Repository and evidence links")
    for item in (
        "Repository: https://github.com/kristel1016/Shembot-v.2",
        "Checkpoint tag: https://github.com/kristel1016/Shembot-v.2/tree/cp4-80",
        "Live site: https://kristel1016.github.io/Shembot-v.2/",
        "Primary data source: https://universe.roboflow.com/yolo-k9iku/cctv-indoor-person-detection-bi2vp",
        "Detailed metrics: outputs/milestone4_final/metrics.json",
        "Test record: tests/milestone4_test_cases.csv",
        "Limitations: docs/LIMITATIONS.md",
    ):
        bullet(document, item)

    document.save(DESTINATION)
    print(f"Created {DESTINATION}")


if __name__ == "__main__":
    create_document()
