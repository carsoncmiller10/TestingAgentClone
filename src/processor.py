"""
Data Pipeline Processor
Reads CSV files, applies transformations from config, outputs Parquet files.
"""

import pandas as pd
import yaml
from pathlib import Path


def load_config(config_path: str = "config/pipeline.yaml") -> dict:
    """Load pipeline configuration from YAML file."""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def remove_columns(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Remove specified columns from dataframe."""
    cols_to_remove = [c for c in columns if c in df.columns]
    if cols_to_remove:
        print(f"  Removing columns: {cols_to_remove}")
        df = df.drop(columns=cols_to_remove)
    return df


def apply_transformations(df: pd.DataFrame, steps: list) -> pd.DataFrame:
    """Apply transformation steps sequentially."""
    for step in steps:
        step_name = step.get('name')
        print(f"Applying step: {step_name}")
        
        if step_name == "remove_columns":
            df = remove_columns(df, step.get('columns', []))
        # Future transformations will be added here
        else:
            print(f"  Warning: Unknown transformation '{step_name}'")
    
    return df


def process_file(config: dict) -> pd.DataFrame:
    """Load input file, apply transformations, save output."""
    # Build paths
    input_path = Path(config['input']['path']) / config['input']['file']
    output_path = Path(config['output']['path'])
    output_format = config['output'].get('format', 'parquet')
    
    # Create output directory if needed
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Load data
    print(f"Loading: {input_path}")
    df = pd.read_csv(input_path)
    print(f"  Loaded {len(df)} rows, {len(df.columns)} columns")
    
    # Apply transformations
    steps = config.get('steps', [])
    if steps:
        df = apply_transformations(df, steps)
    
    # Save output
    output_file = output_path / f"{input_path.stem}.{output_format}"
    print(f"Saving: {output_file}")
    
    if output_format == 'parquet':
        df.to_parquet(output_file, index=False)
    elif output_format == 'csv':
        df.to_csv(output_file, index=False)
    
    print(f"  Saved {len(df)} rows, {len(df.columns)} columns")
    return df


def main():
    """Main entry point."""
    config = load_config()
    process_file(config)
    print("Processing complete!")


if __name__ == "__main__":
    main()
