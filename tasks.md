# Task Backlog

Tasks for the Builder agent to implement. Worker agent adds suggestions here when approved by user.

---

## Open Tasks

*No open tasks*

---

## Completed Tasks

*None yet*

---

## Confessionals

### Confessional: WORKER Agent - December 30, 2025

**What I tried:** When given a file path to process (`T:\Research\...\PY2025_WKSH1_PUF_20241024.csv`), I only analyzed the file in memory and produced a profiling report. I then asked the user what they wanted to do next instead of taking action.

**Why it was wrong:** The Worker agent should automatically execute the full processing workflow when given a data file, not stop halfway and ask for permission. The user expected a complete first-pass processing to be done, not just analysis with questions.

**Missing context:** The Worker agent instructions do not include the complete standard operating procedure for processing a new data file. The instructions should explicitly state that when given a source file to process, the Worker must:

1. **Copy the source file** to `data/input/` folder
2. **Create the configuration file** at `config/pipeline.yaml` with the source file settings
3. **Run the processor** to do a first-pass conversion to parquet in `data/output/`
4. **Then present the profiling report** along with confirmation that the file has been set up and processed

**Recommended fix:** Update `.github/copilot-instructions.md` to add a "Standard File Processing Workflow" section under the WORKER Agent that explicitly documents these steps as automatic actions (not optional). The Worker should complete all setup and processing before presenting results to the user. Only transformation recommendations should require user approval before action.
