# Data

Data files are downloaded, not committed. Run from the repo root:

```bash
python scripts/download_data.py
```

This fetches Fashion-MNIST into `data/fashion-mnist/`.
In Google Colab the notebooks load the same dataset through
`keras.datasets.fashion_mnist`, which downloads it automatically.
