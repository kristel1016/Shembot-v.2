# Person detector experiment results

## Browser deployment comparison

The following figures use the exact TFLite model and MediaPipe inference path
used by the website. Both models were evaluated on the same locked 133-image
test split containing 1,056 annotated people. The operating point is the
website's `0.26` confidence threshold.

| Browser model | Precision | Recall | F1 | Count MAE | AP50 | mAP50-95 | CPU FPS | Decision |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Previous generic bundled model | 38.84% | 15.81% | 22.48% | 5.01 | 15.46% | 5.00% | 13.91 | Replace |
| Custom CCTV model, epoch 23 | 40.89% | 28.69% | 33.72% | 4.20 | 24.49% | 8.18% | 31.68 | Promoted to website |

The promoted detector raises AP50 by 9.03 percentage points, F1 by 11.25
points, and recall by 12.88 points while more than doubling measured CPU
inference speed. These are detector-only results; the website's pose verifier,
duplicate suppression, and temporal confirmation run after detection and are
not included in this table.

## EfficientDet-Lite1 follow-up

The person-only Lite1 candidate trained for 30 epochs on the same 1,072 CCTV
images as Lite0. On 145 separate validation images, a threshold of `0.23`
gave Lite1 the highest recall among thresholds meeting Lite0's `46.55%`
precision target at `0.26`. Both thresholds were then fixed for the 133-image
locked test set.

| Detector | Threshold | Precision | Recall | AP50 | Count MAE | Mean CPU inference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bundled Lite0 | 0.26 | 40.89% | 28.69% | 24.49% | 4.20 | 34.2 ms |
| Lite1, epoch 30 | 0.23 | 44.94% | 37.41% | 35.08% | 2.73 | 60.5 ms |

Lite1 found 92 more annotated people and returned 46 more false-positive
boxes at these thresholds. Its higher precision means a larger fraction of
its boxes were correct. A separate detector-only check of 51 negative images
from `training_data/cctv_hard_negatives_v1/valid` produced false detections on
7 images with Lite0 (10 boxes) and 11 with Lite1 (20 boxes). Native MediaPipe
timings cover detection alone. The checkpoint, TFLite export and
`comparison.json` are in
`training_data/models/cctv_person_efficientdet_lite1_comparison/`.

A local headless Chrome replay fed the 12 labeled milestone scenes to the
camera loop for three seconds each. Both models used the same live confidence
rules, pose verifier and tracker. The offline thresholds in the table apply
only to the detector benchmark above.

| Live replay result | Lite0 | Lite1 |
| --- | ---: | ---: |
| Median browser detector pass | 54.8 ms | 96.5 ms |
| Median time to first nonzero count on the five scenes both models detected | 726 ms | 848 ms |
| Scenes with any nonzero count | 6 / 12 | 5 / 12 |
| Exact counts at three seconds | 1 / 12 | 1 / 12 |
| Live count MAE at three seconds | 7.83 | 7.75 |

Keep Lite0 as the live default. Lite1 improves the offline detector metrics,
while this browser replay showed a slower first count and similar live count
error. The replay used still CCTV images as a camera stream. Phone camera
timing and live precision on the intended deployment scenes still need to be
measured before promoting the candidate. The experiment folder contains
`browser-replay.mjs` and the per-scene `browser-replay.json`.

## Training experiments

All candidate metrics below use the unchanged 133-image CCTV test split. A
candidate must beat the current AP50 baseline and pass the deployment failure
gallery before its TFLite file can replace the browser model.

| Candidate | Training data | AP | AP50 | Decision |
| --- | --- | ---: | ---: | --- |
| CCTV baseline, epoch 23 | CCTV positives | 9.58% | 28.86% | Promoted after browser-runtime test |
| Extended v2, epoch 10 | CCTV + hard negatives + COCO + Open Images | 6.68% | 20.56% | Reject |
| Extended v2, validation-selected epoch 9 | Same as above | 5.93% | 18.69% | Reject |
| Hard-negative v2, epoch 10 | CCTV + 362 hard negatives | 6.09% | 21.94% | Reject |
| Hard-negative v2, epoch 15 | CCTV + 362 hard negatives | 8.11% | 26.28% | Reject; closest candidate |
| Classroom-person v1, epoch 5 | CCTV + 2,586 classroom images | 1.01% | 5.57% | Reject; annotation/domain mismatch |

The broad external datasets reduced performance because their viewpoints and
annotation style differ from the deployment cameras. Hard negatives recovered
most of that loss, but the locked-test result still did not clear the baseline.
The classroom dataset performed worse because it was originally annotated for
nine classroom-behavior classes, often with many overlapping boxes around the
same student. Mapping every behavior box to `person` did not create the
full-body, one-box-per-person annotation style needed by the deployment model.
Its exact browser-runtime evaluation reached only 13.89% precision, 13.26%
recall, and 13.57% F1 at its best tested threshold (`0.18`), so it was not
deployed.

The next training dataset should therefore prioritize exhaustively annotated
frames from the actual phone/laptop deployment scenes, especially low light,
partial bodies, bedding, furniture, posters, screens, and person-shaped
objects. Keep near-duplicate video frames in one source group when splitting.

Generated model directories live outside the repository under
`training_data/models/`. The promoted epoch-23 model is copied to
`lib/mediapipe/models/efficientdet_lite0.tflite`. Do not promote another
candidate unless it passes both the metric and failure-gallery gates.
