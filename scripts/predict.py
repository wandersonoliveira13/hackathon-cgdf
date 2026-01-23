import argparse
import pandas as pd
from joblib import load

from src.io_utils import read_csv, get_series
from src.rules import rule_hit

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="CSV de entrada")
    ap.add_argument("--text_col", required=True, help="nome da coluna de texto")
    ap.add_argument("--model", required=True, help="caminho do modelo .joblib")
    ap.add_argument("--output", required=True, help="CSV de saída")
    args = ap.parse_args()

    df = read_csv(args.input)
    texts = get_series(df, args.text_col).tolist()

    model = load(args.model)
    proba = model.predict_proba(texts)[:, 1]

    # decisão inicial por threshold padrão 0.5
    pred = (proba >= 0.5).astype(int)

    # regra forte para reduzir falsos negativos (se bateu CPF/email/telefone, força positivo)
    rule_hits = [rule_hit(t) for t in texts]
    pred = [1 if (p == 1 or rh == 1) else 0 for p, rh in zip(pred, rule_hits)]

    out = pd.DataFrame({
        "prediction": pred,
        "score": proba,
        "rule_hit": rule_hits,
    })
    out.to_csv(args.output, index=False)
    print(f"Saída salva em: {args.output}")

if __name__ == "__main__":
    main()
