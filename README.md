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

## Status

- [x] Step 0: Repository, folders, data download script
- [ ] Step 1: Explore the data (notebook 01)
- [ ] Step 2: ANN baseline
- [ ] Step 3: ANN experiments
- [ ] Step 4: CNN baseline
- [ ] Step 5: CNN experiments
- [ ] Step 6: Final evaluation and conclusions
