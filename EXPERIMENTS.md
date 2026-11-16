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
| 2 | max_shift 32| better spatial invariance and regularization | `configs/max_shift_32` | 0.1753 | 0.1799 | 0.2304 | 0.1762 | 0.1941 | yes |
| 3 | dropout 0.3 | reduce overfitting via network regularization | `configs/dropout3` | 0.1811 | 0.1852 | 0,2289 | 0.1726 | 0.1946 | no |
| 4 | 16 epoch | more time to learn the heavily augmented data | `configs/epoch16` | 0.1727 | 0.1857 | 0.2256 | 0.1717 | 0.1917 | yes |
| 5 | weight_decay 0.2 | stronger weight penalization and improve model generalization | `configs/weight_decay_2` | 0.1659 | 0.1835 | 0.2255 | 0.1743 | 0.1907 | yes |
| 6 | widths to [16,32,64,128] |  | `configs/widths` | 0.1636 | 0.1772 | 0.2312 | 0.1717 | 0.1905 | yes |
| 7 | image size 512 |  | `configs/image_size_512` | 0.1930 | 0.1993 | 0.2427 | 0.2032 | 0.2128 | no |
| 8 | lr 4e-3 |  | `configs/lr4e-3.yaml` | 0.1731 | 0.1798 | 0.2345 | 0.1767 | 0.1953 | no |
| 9 | ResNet |  |  | 0.1574 | 0.1650 | 0.2190 | 0.1696 | 0.1824 | yes |
|10 |  |  |  |  |  |  |  |  |  |

**Selected submission:** step __, `submissions/<file>.csv`, public RMSE ____,
checkpoint `<path or link>`.
