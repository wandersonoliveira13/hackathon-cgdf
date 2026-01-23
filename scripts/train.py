import argparse
from joblib import dump

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report

from src.io_utils import read_csv, get_series

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="CSV com texto e label")
    ap.add_argument("--text_col", required=True, help="nome da coluna de texto")
    ap.add_argument("--label_col", required=True, help="nome da coluna de label (0/1)")
    ap.add_argument("--out", default="model.joblib", help="arquivo de saída do modelo")
    args = ap.parse_args()

    df = read_csv(args.data)
    X = get_series(df, args.text_col).tolist()
    y = df[args.label_col].astype(int).values

    # Split robusto (funciona com dataset pequeno e grande)
    n_classes = len(set(y))
    if n_classes < 2:
        raise ValueError("O dataset precisa ter pelo menos 2 classes (0 e 1) na coluna de label.")
    if len(y) < 20:
        # Com poucos dados, usa teste maior e sem estratificar para não quebrar
        X_tr, X_va, y_tr, y_va = train_test_split(X, y, test_size=0.5, random_state=42)
    else:
        X_tr, X_va, y_tr, y_va = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), analyzer="word", min_df=1)),
        ("clf", LogisticRegression(max_iter=2000, class_weight="balanced")),
    ])

    model.fit(X_tr, y_tr)
    pred = model.predict(X_va)
    print(classification_report(y_va, pred, digits=4))

    dump(model, args.out)
    print(f"Modelo salvo em: {args.out}")

if __name__ == "__main__":
    main()
