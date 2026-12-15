# Computer Vision Tasks: ANN, CNN and VGG

Section make-up / bonus tasks by **Salah Abdeldaim**.

## Tasks

1. **Task 1 - ANN:** Build and train an Artificial Neural Network on a ready
   dataset, run experiments to improve the results, and explain the effect
   of every step.
2. **Task 2 - CNN / VGG:** Build a CNN (and, time permitting, a VGG16
   transfer-learning model) with the best results we can reach, documenting
   every experiment.

## Plan

Both tasks use **Fashion-MNIST** (60,000 training + 10,000 test grayscale
images, 28x28, 10 clothing classes) so the ANN-vs-CNN comparison is fair.
VGG16 transfer learning on CIFAR-10 is an optional extra if time allows.

Experiment rule: change **one thing at a time**, choose the best model by
validation accuracy, and touch the test set only once at the end.

## Repository structure

```text
notebooks/   Step-by-step notebooks (the deliverables)
src/         Shared helper code
scripts/     Data download script
data/        Downloaded data (not committed to git)
results/     Experiment log (one row per experiment)
figures/     Training curves and confusion matrices
models/      Saved best models (not committed to git)
docs/        Step-by-step plan and notes
```

## How to run

Training runs on **Google Colab** (free T4 GPU), not on a personal laptop:

1. Open the notebook in Colab.
2. Runtime -> Change runtime type -> T4 GPU.
3. Run the cells in order.

Locally, the data can be fetched with:

```bash
python scripts/download_data.py            # Fashion-MNIST
python scripts/download_data.py --cifar    # + CIFAR-10 (for the VGG extra)
```

## Results

| Task | Best model | Validation accuracy | Test accuracy |
|---|---|---|---|
| 1 - ANN | Flatten -> Dense 128 -> Dense 64, Adam lr 0.0005 | 0.9022 | 0.8857 |
| 2 - CNN | Conv 64-128-256 + global average pooling, dropout 0.3, Adam lr 0.001 | 0.9358 | 0.9192 |

Same dataset, same 55k/5k/10k split, test set used once at the end of
each task. The CNN beats the ANN by 3.35 test points because it
preserves the spatial structure of the image instead of flattening it.
Weakest class in both tasks is Shirt (F1 0.69 ANN -> 0.77 CNN),
confused with T-shirt/top, Pullover and Coat.

Full experiment tables and conclusions are inside the notebooks;
`results/experiments.csv` logs every run.

## Status

- [x] Step 0: Repository, folders, data download script
- [x] Step 1: Explore the data (notebook 01)
- [x] Step 2: ANN baseline
- [x] Step 3: ANN experiments
- [x] Step 4: CNN baseline
- [x] Step 5: CNN experiments
- [x] Step 6: Final evaluation and conclusions
