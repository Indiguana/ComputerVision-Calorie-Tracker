# Fruits, Vegetables & Food Calorie Recognizer

**A 2022–2023 high school science fair / research project.** This repo is a
faithful restoration of the original project code, cleaned up for GitHub. It
is not a new or ongoing project — it's preserved here as a record of work
done in the 2022–2023 school year.

## What it does

Uses a deep learning model to recognize a food item from a photo (fruits,
vegetables, or common cooked/Indian dishes), classifies it, and looks up its
calorie content per 100g so a user can log it without manual entry.

**Guiding question:** *Can we use advances in machine learning to monitor
calories consumed and help reduce obesity through smarter, more automatic
tracking?*

## How it works

- **Model:** transfer learning on a frozen `MobileNetV2` backbone
  (ImageNet weights) with two additional dense layers and a softmax output
  over 56 food classes. Trained with the Adam optimizer, categorical
  cross-entropy loss, batch size 32, for 7 epochs, with early stopping and
  TensorBoard logging (`train_model.ipynb`).
- **Dataset:** ~250 images per class across 56 classes — 36 fruits/vegetables
  (originally from a public Kaggle fruit & vegetable dataset) plus 20 cooked
  dishes, including several Indian foods (samosa, dosa, idli, chole bhature,
  pav bhaji, etc.), collected separately by the author.
- **Result:** ~91% accuracy on a held-out test set. Accuracy dropped
  noticeably on lower-resolution (256x256) input images, since training
  images were standardized at 224x224 — a resolution-sensitivity limitation
  noted in the original write-up.
- **App:** a Streamlit interface (`inference.py`) where a user uploads a
  photo; the model predicts the food, and `fetch_calories()` scrapes a Google
  search results snippet for "calories per hundred grams in X" to display an
  estimate.

## Repo contents

- `inference.py` — Streamlit web app (prediction + calorie lookup)
- `train_model.ipynb` — training notebook (data loading, augmentation,
  MobileNetV2 transfer learning, evaluation)
- `prepare_dataset.py` — splits a raw per-class image folder into
  `train/validation/test` subfolders
- `JH.h5` — the trained model weights (56 classes) produced by the notebook
- `upload_images/` — sample images used while testing the app
- `requirements.txt`

## Running it

```
pip install -r requirements.txt
streamlit run inference.py
```

The model file `JH.h5` is already included, so no retraining is required to
try the app. To retrain from scratch, run `train_model.ipynb` against your
own `foodDataSet/{train,validation,test}` folder structure (see
`prepare_dataset.py` for how that structure was built from raw per-class
image folders).

## Notes on this restoration

This project's original code was scattered across old laptop backups and
recovered from there. A few things worth noting:

- The project's poster/abstract described the architecture as "MobileNet-V3."
  The actual training code uses `MobileNetV2` as a frozen feature extractor
  with a small custom classification head — that's what's preserved here,
  since it reflects what was actually trained.
- A calorie lookup based on scraping a Google search results page is
  inherently fragile (Google's HTML/class names can change and break the
  scraper) — that's a known limitation of the original implementation, kept
  as-is for authenticity rather than replaced with a proper nutrition API.
- The project's research write-up was later revised and submitted to the
  *Journal of Emerging Investigators* in 2024, but that later revision
  described features (an LLM-based "healthier alternatives" suggestion) that
  were never implemented in code — this repo reflects only what was actually
  built and run.
