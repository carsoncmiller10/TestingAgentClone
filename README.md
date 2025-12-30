# Data Pipeline Teaching Tool

A simple, beginner-friendly data processing pipeline. This project is designed to be **easy to understand** - every folder is numbered in the order things happen.

---

## 🎯 What Is This Project All About?

**In plain English:** This project takes messy data files (like CSVs from exports) and cleans them up automatically. But here's the cool part—it uses AI agents to help you do this, and you can teach those agents new tricks over time.

### The Big Picture

Imagine you get a CSV file with 50 columns, but you only need 10 of them. Instead of manually deleting columns in Excel every time, you tell this system "remove these columns" once, and it does it automatically—forever, for any file you throw at it.

### What Are the AI Agents?

This project has **two AI assistants** that work together like a team:

| Agent | Role | Think of it like... |
|-------|------|---------------------|
| **WORKER** | Looks at your data, runs the processor, tells you what's wrong and what could be improved | A **data analyst** who reviews your files and gives recommendations |
| **BUILDER** | Writes the Python code to add new features when the Worker says "I wish I could do X" | A **developer** who builds new tools when you need them |

**The workflow:**
1. You give the **Worker** a file → it processes it and says "Hey, you might want to remove these junk columns"
2. You approve → the **Worker** writes a task for the **Builder**
3. The **Builder** implements the feature → now everyone can use it

This creates a **feedback loop** where the system gets smarter over time based on real data problems.

### What Can It Currently Do?

Right now, the processor has these transformation capabilities:

| Transformation | What It Does | Status |
|----------------|--------------|--------|
| `remove_columns` | Delete columns you don't need | ✅ Working |
| *(more coming)* | As the Builder adds features, they'll appear here | 🔨 In Progress |

### Why Does This Matter?

1. **Repeatability** - Set it up once, run it forever. No more manual Excel work.
2. **Learning Tool** - Watch how AI agents can collaborate to build software
3. **Extensible** - The architecture is designed to grow. Need to rename columns? Merge files? Filter rows? The Builder can add those features.
4. **Simple Structure** - Everything is numbered (`1_code`, `2_data`) so you always know where things are

### How Do I Use It?

**If you're just processing data:** Tell the Worker agent what file you want to process. It will set it up, run it, and show you a profiling report.

**If you want new features:** Tell the Builder agent what capability you need. It will write the Python code to make it happen.

**If you're learning:** Read through this README, look at `1_code/processor.py` to see how transformations work, and try processing a sample file to see it in action.

---

## 📁 How This Project is Organized

```
Testing Agents/
│
├── 1_code/                      ← The Python code that does the work
│   └── processor.py
│
├── 2_data/                      ← All your data sources live here
│   └── _template/               ← Copy this folder for each new data source
│       ├── 1_input/             ← Put your raw CSV here
│       ├── 2_config/            ← Set up your transformations
│       └── 3_output/            ← Processed files appear here
│
├── tasks.md                     ← Task list for improvements
├── requirements.txt             ← Python packages needed
└── README.md                    ← You are here!
```

---

## 🚀 Quick Start (3 Steps)

### Step 1: Install Python packages

Open a terminal and run:

```
pip install -r requirements.txt
```

### Step 2: Set up your data source

1. **Copy** the `2_data/_template` folder
2. **Rename** it to something meaningful (like `sales_data` or `customer_list`)
3. **Drop** your CSV file into the `1_input` folder

Your structure should look like:
```
2_data/
├── _template/          ← Keep this as a template
└── sales_data/         ← Your new data source
    ├── 1_input/
    │   └── my_file.csv    ← Your data goes here
    ├── 2_config/
    │   └── pipeline.yaml  ← Configure transformations here
    └── 3_output/          ← Results will appear here
```

### Step 3: Run the processor

```
python 1_code/processor.py sales_data
```

That's it! Your processed file will appear in `3_output/`.

---

## ⚙️ How to Configure Transformations

Edit the `pipeline.yaml` file in your data source's `2_config/` folder.

### Example: Remove unwanted columns

```yaml
output:
  format: "parquet"

steps:
  - name: "remove_columns"
    columns: ["ColumnA", "ColumnB", "ColumnC"]
```

### Available Transformations

| Name | What it does | How to use |
|------|--------------|------------|
| `remove_columns` | Deletes columns you don't need | `columns: ["Col1", "Col2"]` |

*More transformations coming soon!*

---

## 🔄 How the Pipeline Works

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│   1_input/          2_config/           3_output/               │
│   ┌─────────┐       ┌─────────┐         ┌─────────┐            │
│   │ CSV     │ ───▶  │ YAML    │  ───▶   │ Parquet │            │
│   │ file    │       │ config  │         │ file    │            │
│   └─────────┘       └─────────┘         └─────────┘            │
│                                                                 │
│   Your raw data     What to do          Cleaned data           │
│                     with it                                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

1. **You put** a CSV file in `1_input/`
2. **You configure** what transformations to apply in `2_config/pipeline.yaml`
3. **The processor creates** a cleaned Parquet file in `3_output/`

---

## 📋 Output Formats

The default output is **Parquet** format, which is:
- Smaller file sizes (compressed)
- Faster to read in Python/pandas
- Preserves data types

You can also output CSV if you prefer:

```yaml
output:
  format: "csv"
```

---

## 🤖 AI Agents (Advanced)

This project includes AI agent instructions in `.github/copilot-instructions.md`. 

There are two agents:
- **BUILDER** - Creates new transformation features
- **WORKER** - Processes data and suggests improvements

See the instructions file for details on how to use them.

---

## ❓ Troubleshooting

**"No CSV files found"**
- Make sure your CSV is in the `1_input/` folder of your data source

**"Data source not found"**
- Check that you spelled the folder name correctly when running the command
- The folder should be directly inside `2_data/`

**"Config not found"**
- Make sure there's a `pipeline.yaml` file in the `2_config/` folder

---

## 📝 Adding New Data Sources

Every time you have new data to process:

1. Copy `2_data/_template` → `2_data/your_new_source`
2. Add your CSV to `1_input/`
3. Edit `2_config/pipeline.yaml` if needed
4. Run: `python 1_code/processor.py your_new_source`

That's the whole workflow!
