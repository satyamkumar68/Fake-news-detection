[Python projects](https://github.com/satyamkumar68/satyamkumar68/blob/main/LEARNING.md) &nbsp; / &nbsp; Machine learning

# News Classification Demo

Explore how TF-IDF features feed a linear classifier in a Flask app. The [training script](model.py) uses **eight synthetic examples**. Predictions illustrate classification and cannot establish whether an article is true.

## How the demo works

| Step | Implementation |
| --- | --- |
| Train | [model.py](model.py) splits the synthetic examples, fits a vectorizer and trains a Passive Aggressive classifier. |
| Predict | [app.py](app.py) applies the fitted model to submitted text. |
| Search | The app attempts an external search and can display simulated fallback results. Simulated results provide no independent evidence. |

## Run locally

In a fresh Python environment, run the following from the repository root. Regenerate the model artifacts from the included source before starting the app.

```sh
python -m pip install -r requirements.txt
python model.py
python app.py
```

Open [the local Flask application](http://127.0.0.1:5000). Try two fictional headlines that differ by one word. Avoid private inputs because the app may send search queries externally. Keep debug mode local.

## What to investigate next

Inspect which words affected the prediction. With so few examples, even a high score on a tiny test split says little about unseen articles. A meaningful evaluation needs a larger labeled dataset, held-out sources and a comparison with a simple baseline.
