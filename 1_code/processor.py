"""
Data Pipeline Processor
Reads CSV files, applies transformations from config, outputs Parquet files.

Usage:
    python processor.py <data_source_name>
    
Example:
    python processor.py my_sales_data
    
This will look for:
    - Input:  2_data/my_sales_data/1_input/*.csv
    - Config: 2_data/my_sales_data/2_config/pipeline.yaml
    - Output: 2_data/my_sales_data/3_output/
"""

import pandas as pd
import yaml
import sys
from pathlib import Path


def load_config(data_source: str) -> dict:
    """Load pipeline configuration from the data source's config folder."""
    # Go up one level from 1_code to project root, then into 2_data
    project_root = Path(__file__).parent.parent
    config_path = project_root / "2_data" / data_source / "2_config" / "pipeline.yaml"
    
    if not config_path.exists():
        raise FileNotFoundError(f"Config not found: {config_path}")
    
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


def find_input_file(input_folder: Path) -> Path:
    """Find the CSV file in the input folder."""
    csv_files = list(input_folder.glob("*.csv"))
    
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in: {input_folder}")
    
    if len(csv_files) > 1:
        print(f"  Warning: Multiple CSV files found, using first one: {csv_files[0].name}")
    
    return csv_files[0]


def process_data_source(data_source: str) -> pd.DataFrame:
    """Process a data source folder."""
    project_root = Path(__file__).parent.parent
    source_folder = project_root / "2_data" / data_source
    
    # Verify the data source folder exists
    if not source_folder.exists():
        raise FileNotFoundError(f"Data source not found: {source_folder}")
    
    # Set up paths
    input_folder = source_folder / "1_input"
    output_folder = source_folder / "3_output"
    
    # Load config
    print(f"Loading config for: {data_source}")
    config = load_config(data_source)
    
    # Find and load input file
    input_file = find_input_file(input_folder)
    print(f"Loading: {input_file.name}")
    df = pd.read_csv(input_file)
    print(f"  Loaded {len(df)} rows, {len(df.columns)} columns")
    
    # Apply transformations
    steps = config.get('steps', [])
    if steps:
        df = apply_transformations(df, steps)
    
    # Create output directory if needed
    output_folder.mkdir(parents=True, exist_ok=True)
    
    # Save output
    output_format = config.get('output', {}).get('format', 'parquet')
    output_file = output_folder / f"{input_file.stem}.{output_format}"
    print(f"Saving: {output_file.name}")
    
    if output_format == 'parquet':
        df.to_parquet(output_file, index=False)
    elif output_format == 'csv':
        df.to_csv(output_file, index=False)
    
    print(f"  Saved {len(df)} rows, {len(df.columns)} columns")
    return df


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python processor.py <data_source_name>")
        print("Example: python processor.py my_sales_data")
        sys.exit(1)
    
    data_source = sys.argv[1]
    process_data_source(data_source)
    print("Processing complete!")


if __name__ == "__main__":
    main()
