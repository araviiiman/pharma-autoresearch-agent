# Pharmacovigilance Autoresearch

This is an experiment to have the LLM autonomously improve drug safety classification logic.

## Setup

To set up a new experiment:

1. **Agree on a run tag**: Propose a tag based on today's date (e.g. `pharma-mar30`). The branch `autoresearch/<tag>` must not already exist.
2. **Create the branch**: `git checkout -b autoresearch/<tag>` from master.
3. **Read the in-scope files**:
   - `prepare.py` — Data loading and F1-score metric calculation. **Do not modify.**
   - `train.py` — The file you modify. Contains the `is_adverse_event` classifier and evaluation loop.
4. **Verify data exists**: Ensure `data/processed/pharma_test.csv` is present.
5. **Initialize results.tsv**: Create `results.tsv` with the header: `commit	final_score	status	description`.
6. **Confirm and go**: Once setup is verified, start experimentation.

## Experimentation

The goal is to minimize **F1-Loss (1 - F1 Score)**. A score of 0.0 is perfect.
The script must finish within a 30-second budget. Efficiency is key. Use `python train.py`.

**What you CAN do:**
- Modify `train.py` — This is your primary workspace.
- Implement regex, scoring systems, or lightweight NLP heuristics.
- Handle negation ("no side effects") and contextual/temporal clues ("after starting").
- Refactor the classifier for better precision and recall.

**What you CANNOT do:**
- Modify `prepare.py`. It is read-only and contains the ground truth evaluation.
- Install new heavy external dependencies without checking if they fit the performance budget.
- Modify the evaluation harness or the `final score:` output format.

**Simplicity criterion**: Favor clean, readable logic. A tiny improvement that adds massive code complexity may be discarded. Removing redundant logic while maintaining scores is a win.

## Output Format

The script must print:
```
final score: <value>
```
Where `<value>` is `1.0 - F1_score`.

## Logging Results

Log every experiment to `results.tsv` (tab-separated):
```
commit	final_score	status	description
```
1. git commit hash (short, 7 chars)
2. final_score achieved (e.g. 0.1280)
3. status: `keep`, `discard`, or `crash`
4. description: what was attempted (e.g., "Add negation handling for nausea")

## The Experiment Loop (Simplified)

1. **Observe**: Read the current `train.py` and the best score in `results.tsv`.
2. **Hypothesize**: Identify one linguistic gap (e.g., "missing 'dizziness'").
3. **Edit**: Rewrite the logic in `train.py`.
4. **Run & Log**: 
   - Execute `python train.py`.
   - If the score is lower (better) than the last entry in `results.tsv`:
     - **Keep**: Save the file and log as `keep`. 
     - **Commit**: (Optional) `git commit -am "Improvement: [desc]"`
   - If the score is higher (worse):
     - **Discard**: Revert the change to the previous best version.
     - **Log**: Record as `discard` in `results.tsv`.

**NEVER STOP**: Continue iterating autonomously. The human expects results when they return.
