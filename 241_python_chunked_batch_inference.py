import argparse
from pathlib import Path
import pandas as pd
import joblib

def run_inference(input_csv, model_path, output_csv, target_column=None, chunk_size=10000):
    model = joblib.load(model_path)
    output_path = Path(output_csv)
    if output_path.exists():
        output_path.unlink()
    total, first_chunk = 0, True

    for number, chunk in enumerate(pd.read_csv(input_csv, chunksize=chunk_size), start=1):
        features = chunk.drop(columns=[target_column], errors="ignore")
        predictions = model.predict(features)
        result = pd.DataFrame({
            "source_row": chunk.index,
            "prediction": predictions
        })
        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(features)
            if probabilities.ndim == 2 and probabilities.shape[1] == 2:
                result["positive_class_probability"] = probabilities[:, 1]
        result.to_csv(output_path, mode="w" if first_chunk else "a",
                      header=first_chunk, index=False)
        first_chunk = False
        total += len(chunk)
        print(f"Processed chunk {number}: {len(chunk)} rows")

    print(f"Finished: {total} rows saved to {output_path.resolve()}")

def main():
    parser = argparse.ArgumentParser(description="Chunked CSV model inference")
    parser.add_argument("--input", required=True)
    parser.add_argument("--model", required=True, help="Path to a joblib model")
    parser.add_argument("--output", default="predictions.csv")
    parser.add_argument("--target-column", default=None)
    parser.add_argument("--chunk-size", type=int, default=10000)
    args = parser.parse_args()
    if args.chunk_size < 1:
        parser.error("--chunk-size must be positive")
    run_inference(args.input, args.model, args.output, args.target_column, args.chunk_size)

if __name__ == "__main__":
    main()
