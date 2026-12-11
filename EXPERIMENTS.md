# Experiment log

It is already at the root of your repository; fill it in as you go.

**What counts as a step.** One change to the data handling, the network, the
training or the prediction, applied on top of the previous step, with the
reason you expected it to help. Another seed, a rerun or the same change twice
is not a step. An ensemble counts once, however many models are in it.

**What counts as an improvement.** The out-of-fold RMSE of the four
`group_strict` folds (the four `*_val.csv` files pooled, `eval_ok` rows) is
lower than the step before. The leaderboard does not count here.

The signature needs at least four steps that improved, in one chain from the
reference to your selected submission. Steps that did not help stay in the
table, marked "no", and the next step builds on the last one that did.

| # | change | why I expected it to help | config | fold 0 | fold 1 | fold 2 | fold 3 | out-of-fold | kept? |
|---|---|---|---|---|---|---|---|---|---|
| 0 | the reference, your own run (about 0.194) | | `configs/reference.yaml` | 0.1736 | 0.1810 | 0.2342 | 0.1816 | 0.1968 | yes |
| 1 | lr 1e-3 (config) | smaller steps, the curves were noisy | `configs/lr1e-3.yaml` | 0.1786 | 0.1935 | 0.2344 | 0.1787 | 0.1992 | no |
| 2 | resnet18 | stronger pretrained representations than a small CNN | `configs/resnet18.yaml` | 0.1313 | 0.1298 | 0.1807 | 0.1440 | 0.1509 | yes |
| 3 | image size 768 | finer visual details preserved | `configs/resnet18_768.yaml` | 0.1282 | 0.1304 | 0.1656 |  0.1377 | 0.1434 | yes |
| 4 | freeze backbone | prevent overfitting and preserve general pretrained features while only training the head | `configs/resnet18_freeze_backbone.yaml` | 0.2036 | 0.1768 | 0.1849 | 0.1796 | 0.1860 | no |
| 5 | pretrained: false | let all layers adapt freely to the target task from scratch | `configs/resnet18_not_pretrained.yaml` | 0.1549 | 0.1807 | 0.2211 | 0.1723 | 0.1862 | no |
| 6 | freeze trunk | adapt the higher-level stage and head without breaking early features | `configs/resnet18_freeze_trunk.yaml` | 0.1449 | 0.1235 | 0.1418 | 0.1279 | 0.1351 | yes |
| 7 | resnet34 | deeper residual capacity than resnet18 | `configs/resnet34.yaml` | 0.1363 | 0.1308 | 0.1357 | 0.1283 | 0.1327 | yes |
| 8 | resnet50 | deeper residual capacity than resnet34 | `configs/resnet50.yaml` | 0.1366 | 0.1302 | 0.1333 | 0.1203 | 0.1295 | yes |
| 9 | convnext_tiny | modern conv blocks and larger receptive fields might capture different spatial patterns than resnet | `configs/convnext_tiny.yaml` | 0.1398 | 0.1312 | 0.1319 | 0.1230 | 0.1308 | no |
| 10 | efficientnet_b0 | lightweight scaling architecture that fits VRAM easily while remaining fast | `configs/efficientnet_b0.yaml` | 0.1495 | 0.1522 | 0.1506 | 0.1596 | 0.1535 | no |


**Selected submission:** step 8, `submissions/resnet50.csv`, public RMSE 0.14856,
checkpoint: https://bmeedu-my.sharepoint.com/:f:/r/personal/szepandras_edu_bme_hu/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50&share=cgrwabfro0AYQ4W%2D0jsIDtkFEgUDrjsyPcS%2DiUU2sY1fyxDAgA.
