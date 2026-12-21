# Engineering Log

## 2026-12-09

**Venv.** (used to isolate packages/dependencies)

**Python 3.14 + pandas problem.**
- Symptom: pip.exe blocked, then pandas import failed with "Application Control policy has blocked this file" on pandas._libs.tslibs.period
- Evidence: same error after a clean no-cache reinstall of pandas 3.1.2; numpy, scipy, sklearn, xgboost imported fine
- Workaround: python -m pip instead of pip.exe; pinned pandas<3 (2.3.3)
- Unknown: which policy is responsible (Smart App Control status not yet checked)

**Other lessons.** First pip failure was a network timeout, not Python 3.14.

the Kaggle join page looked stale until the data page refreshed, the data was verified by byte counts matching Kaggle's sizes, and your 2-3 observations about the data.

Unknown resolved (probably): Smart App Control is On (Windows 11 Home), which blocks unsigned or unknown-reputation binaries per file.
Consequence: any new package with compiled files could be blocked on first import. Test imports right after every new install, and if one fails, try another version or build before assuming your code is wrong.

**Staging area.** `git add` puts the current version of a file into the staging area, which holds what will go into the next commit. `git commit` then saves exactly that as a snapshot in local history. `git push` is a separate step that uploads commits to GitHub. The two-step add/commit lets me choose which changes belong together in a commit, instead of committing everything at once.




Dec 9: setup

Python 3.14.5, a venv in C:\dev\SENTINEL, and VS Code with the Python extension
Windows Application Control (Smart App Control is On) blocked pip.exe and the pandas 3.1.2 binary. The workarounds were python -m pip and pinning pandas<3 (2.3.3)
Git setup, five commits, pushed to GitHub, and an empty remote repo so histories don't clash
IEEE-CIS downloaded and checked by byte counts. data/ is ignored, which git check-ignore proved
Staging area: add stages, commit saves locally, push uploads





Dec 10: CLI, Git, rebuild

wc -l gave 590,541 lines (590,540 rows plus the header). My prediction of 976,215 was off because two sample rows were longer than average (the real average is about 1,157 bytes per row)
The header has 394 columns, card1 to card6 sit at positions 6 to 11, and 339 columns contain "V"
Pipe: it sends one command's output into the next command's input
A fast-forward just moves a branch label. A real merge happens when both branches have diverged, and a conflict happens when both changed the same lines
Conflict markers: HEAD (your side) sits above =======, and the other branch sits below
Vim: Esc, then :wq
git reset --hard is safe only for unpushed commits
The venv rebuild from requirements.txt passed the import check (with a warm pip cache)


## 2026-12-11 
-Dec 11 log:

-What I built: a CSV parser (validate in exercises/csv_parser.py) that reads a file, converts types, and records bad rows instead of dropping them.
-Design decisions: a rejected row is kept with row_number, field, value, reason and raw. Why: a fraudulent transaction with a garbled amount must not vanish silently.
-for ... else: else on a loop runs only if the loop was never exited by break
-Testing: 3 tests with python -m pytest. What a test checks, why the expected values are hard-coded, and what the deliberate 4 == 5 failure showed.
-Errors read: the KeyError: 'amount' was a bug in my test, not the parser. What I learned about reading errors bottom-up.
-Git/GitHub: branch, commits, push, first PR, merge, git pull. What Fast-forward meant on the pull.
-Known limitations: a missing column raises KeyError, and validate is a modest name.
-Hours: Not Measured.



## 2026-12-13 
 The test results and values are:
 
    size is:  1000000
    Loop:  0.23980559967458248 NumPy:  0.007198800332844257

    size is:  5000000
    Loop:  1.3659475008025765 NumPy:  0.0447070999071002

    size is:  2500000 
    Loop:  0.6337068006396294 NumPy:  0.01766509935259819

    size is:  500000
    Loop:  0.12146980036050081 NumPy:  0.002802399918437004


the work environment:
    intel 12450H, 16gb ram, windows 11 64-bit 


process: an experiment/program was performed to measure the time taken to add all values using two different methods:
    method 1: a manual loop. the manual loop had to iterate each element and add value. causing an increased time amount as predicted
    method 2: a numpy method 'data.sum()'  it took lesser time amount due to the reason being numpy runs over a compiled code over contiguous memory

claim:
    Summing 0.5M to 5M floats took about 31 to 43 times longer using the manual loop compared to the numpy's data.sum() on my machine, single size per run. 



## 2026-12-14 to 2026-12-16
    ## 2026-12-14 to 2026-12-16 — NumPy and Pandas Fundamentals

    **Hours:** 3 hours (estimate, across all three days).

    **Reason for delay:** Progress was interrupted by Claude token exhaustion, which prevented continuing the planned workflow.

    ### NumPy
    - Practised creating NumPy arrays using `np.array()`.
    - Explored array properties such as `shape` and `dtype`.
    - Practised vectorized operations such as multiplying an array by 2.
    - Learned how aggregation axes work using a 2D array.
    - Predicted both axis outputs before execution:
      - `axis=0` produced `[5, 7, 9]`.
      - `axis=1` produced `[6, 15]`.
    - Used `np.random.default_rng(0)` to generate reproducible random data.
    - Used `.tolist()` to convert NumPy arrays into Python lists.
    - Compared Python loop summation against NumPy's `sum()` using `timeit`.

    ### Pandas Fundamentals
    Practised inspecting datasets using:
    - `read_csv()`
    - `shape`
    - `dtypes`
    - `info()`
    - `describe()`
    - `head()`

    ### Titanic Dataset Analysis
    Loaded the Titanic dataset and performed:
    - Average age calculation.
    - Gender frequency analysis.
    - Conditional filtering for passengers older than 60.
    - Missing-value analysis.
    - Survival-rate aggregation using `groupby()`.
    - DataFrame creation and merging using `merge()`.

    **Measured observations:**
    - Average passenger age: 29.6991.
    - Male passengers: 577.
    - Female passengers: 314.
    - Passengers older than 60: 22.
    - Missing Age values: 177.
    - Missing Cabin values: 687.
    - Missing Embarked values: 2.

    **Survival rates:**

    | Class | Survival rate |
    |---|---:|
    | First | 62.96% |
    | Second | 47.28% |
    | Third | 24.24% |

    **Prediction:** First-class passengers would have the highest survival rate. Prediction was correct.

    ### NumPy Performance Explanation

    **Likely, not measured:** NumPy's performance advantage comes from optimized compiled operations and reduced Python-level iteration overhead.

    The benchmark timings were measured on an Intel i7-12450H, 16 GB RAM, Windows 11 64-bit.



## 2026-12-17 — Backlog Closure and Pandas Exercises

    **Hours:** 1.75 hours (estimate).

    ### Work completed

    **1. Pandas — Titanic analysis**
    - Created and executed `exercises/pandas_questions.py`.
    - Practised mean, value counts, conditional filtering and missing-value analysis.
    - Used `groupby()` to calculate survival rates.
    - Created a supplementary DataFrame and merged it using `Pclass`.

    **2. NumPy**
    - Practised aggregation along `axis=0` and `axis=1`.
    - Predicted both outputs before execution.
    - Verified the predictions:
      - `axis=0`: `[5, 7, 9]`
      - `axis=1`: `[6, 15]`

    **3. Git and GitHub**
    - Created and pushed the `pandas-questions` branch.
    - Opened PR #5 and merged it into `main`.
    - Pulled the merged changes locally.
    - Deleted the feature branch.
    - Verified that `main` was clean and synchronized.

    **4. Documentation**
    - Added the December 14–16 backlog entry.
    - Recorded approximately 3 hours across those three days (estimate).
    - Documented the delay caused by Claude token exhaustion.
    - Added the `Likely, not measured` qualification to the NumPy performance explanation.

    ### Key observations

    - First-class passengers had the highest survival rate (62.96%).
    - Third-class passengers had the lowest survival rate (24.24%).
    - Missing cabin information affected 687 of 891 Titanic records.
    - Learned the importance of distinguishing measured results from inferred explanations.

    ### Git
    - PR #5 merged successfully.
    - Engineering log committed as `a40f4a1`.
    - Changes pushed to GitHub.
    - Final working tree clean on `main`.

## 2026-12-18 — IEEE-CIS Pandas Memory Optimization

**Hours:** Not yet recorded.

### Work completed

**1. Dataset loading and inspection**
- Loaded `data/train_transaction.csv` using Pandas.
- Verified dataset dimensions: 590,540 rows × 394 columns.
- Measured original DataFrame memory consumption using `memory_usage(deep=True)`.
- Recorded original memory usage: **2,062.07 MB**.
- Inspected existing data types:
  - 376 `float64` columns.
  - 4 `int64` columns.
  - 14 `object` columns.

**2. Missing-value analysis**
- Calculated missing-value counts across all 394 columns.
- Identified the 10 columns with the highest number of missing values.
- Observed that several features had over 85% missing values.
- Identified `dist2` as the most incomplete feature, with 552,913 missing values.
- Recognized that high missingness alone is insufficient justification for dropping a feature.

**3. Pandas memory optimization**
- Investigated the precision implications of converting `float64` to `float32`.
- Tested `TransactionAmt` conversion:
  - Maximum absolute error: 0.000375.
  - Mean absolute error: approximately 0.00000143.
  - 263,489 values experienced some precision change.
- Inspected integer column ranges and confirmed all four `int64` columns safely fit within the `int32` range.
- Learned how categorical encoding stores unique values and represents individual rows using integer codes.
- Constructed a dtype mapping for 383 columns:
  - 376 `float64` → `float32`.
  - 4 `int64` → `int32`.
  - `card4`, `card6`, `ProductCD` → `category`.
- Reloaded the dataset using the optimized dtype mapping.

**4. Memory comparison and validation**

| Metric | Original | Optimized |
|---|---:|---:|
| Rows | 590,540 | 590,540 |
| Columns | 394 | 394 |
| Memory | 2,062.07 MB | 1,118.02 MB |

- Memory saved: **944.05 MB**.
- Memory reduction: **45.79%**.
- Verified that the original and optimized DataFrames have identical shapes.
- Confirmed all 590,540 rows were retained.
- Validated that fraud labels remained identical.
- Validated that `card4`, `card6`, and `ProductCD` retained their original values.
- Compared floating-point precision across all 376 converted columns.
- Identified `TransactionAmt` as having the largest observed absolute precision error (0.000375).

**5. Environment**

- Python: 3.14.5
- Pandas: 2.3.3
- OS: Windows 11 (64-bit)

### Key observations

- Downcasting numerical columns and using categorical encoding reduced DataFrame memory consumption by approximately 45.79%.
- `category` is particularly useful for columns containing relatively few unique values.
- Changing numerical precision introduces small errors that should be evaluated against downstream model performance.
- High missing-value percentages do not automatically make features useless.
- Data integrity checks are essential after changing column types.
- Verified that the CSV contains 590,541 lines, including the header, matching the expected 590,540 transaction records.

### Git

- Created the `pandas-ieee` feature branch.
- Completed the implementation and validation of the memory optimization exercise.
- Commit, push and pull request pending.


## 2026-12-19: SQL I (SQLite)

- Hours: about 2 (estimate, not timed)
- Built `data/sample.db` (git-ignored) from the first 1,000 rows of train_transaction.csv, 8 columns, plus a small hand-made `cards` table.
- SQLite chose these types from the pandas dtypes: TransactionAmt = REAL, card4 = TEXT, TransactionID/isFraud/TransactionDT/card1 = INTEGER. My prediction for TransactionAmt was no prediction recorded.
- Wrote 8 queries: SELECT, WHERE, ORDER BY, GROUP BY with COUNT and AVG, HAVING, JOIN.

**Results (environment: Windows 11, Python 3.14.5, sqlite3 from the standard library, first 1,000 rows only)**
- Amount > 100: 351 of 1,000 rows.
- Transactions per ProductCD: C 161, H 98, R 29, S 26, W 686.
- Overall fraud rate: 0.015 (1.5%). Full-file rate is about 3.5% (from memory, not yet measured by me), so the first 1,000 rows are not representative.
- Fraud rate per ProductCD: C 0.0497, H 0.0, R 0.0345, S 0.1154, W 0.0044.
- card4 groups with more than 50 rows: mastercard 334, visa 648.
- JOIN counts added up to 1,000 (Amex 10, Discover 8, Mastercard 334, Visa 648). I did not run the `IS NULL` check, so "no missing card4" is assumed, not verified.
- SQL and pandas matched exactly for overall fraud rate and counts per ProductCD.

**What I learned**
- WHERE vs HAVING: WHERE runs before grouping since no groups exist and aggregate functions cannot be applied. and HAVING runs after grouping and aggregate functions can be aplied.
- A bug I made: query 6 used GROUP BY with `fetchone()`, so I got only group C's rate, not the overall rate. Fix: two separate queries.
- Small groups are noisy: S has 26 rows (about 3 frauds) and Discover has 8 rows, so their rate and average (813) mean little.
- An inner JOIN drops rows with no match. A LEFT JOIN keeps them, which is safer when a transaction must not be lost.
- A branch can't be deleted while I'm standing on it (`git branch -d` error). Switch to main first.

**Open items**
- `check_pandas.py` and `queries.sql` not committed yet.
- `check_dp.py` should be renamed `check_db.py`.
- Schedule is behind by about 3 days (CodeVita on Dec 12, a lost day on Dec 15).



## 2026-12-20: SQL II (SQLite)

- Hours: 2h 20m (timed)
- Loaded `data/titanic.csv` into `data/sample.db` as a `titanic` table (891 rows) and redid five pandas questions in SQL.

**Results (environment: Windows 11, Python 3.14.5, sqlite3 from the standard library)**
- Average age: 29.69911764705882 in SQL, same as pandas. AVG skips NULLs, so the 177 missing ages were ignored in both.
- Sex counts: female 314, male 577.
- Survival rate per class: 0.6296, 0.4728, 0.2424.
- Passengers over 60: 22.
- JOIN with a hand-made `classes` table: First 216, Second 184, Third 491 (total 891, nothing dropped).
- All five matched my Monday pandas answers.
- COUNT(*) vs COUNT(Age): predicted, result:not run yet (Expected 891 and 714: COUNT(column) skips NULLs, COUNT(*) counts rows.).

**Window function**
- `ROW_NUMBER() OVER (PARTITION BY Pclass ORDER BY Fare DESC)` numbers rows within each class without collapsing them, unlike GROUP BY.
- The three passengers tied at 512.3292 got ranks 1, 2, 3, so ROW_NUMBER gives tied rows different numbers.
- PARTITION BY in my words: partition by helps sql seperate the rows into set of related rows based on the Pclass
- Without an outer ORDER BY, which class appears first isn't guaranteed.

**Index**
- Before: `SCAN titanic`. After `CREATE INDEX idx_pclass ON titanic(Pclass)`: `SEARCH titanic USING INDEX idx_pclass (Pclass=?)`.
- Indexes are stored in the .db file, so my first rerun failed with "index already exists". I added `DROP INDEX IF EXISTS` to make the script repeatable.
- No timing at 891 rows, so no speedup claim. Why it should help at 590,540 rows (it avoids reading every row) is the standard explanation, not something I measured.

**Mistakes and lessons**
- My check `COUNT(*) == COUNT(AGE)` with `WHERE Age>60` proved nothing, because the filter already removes NULLs.
- Typed `original` instead of `origin` in `git push`; Git named the bad word.
- `git branch -d` doesn't work while standing on that branch.

**Open items**
- Remove commented-out code in `titanic_queries.py`.
- Schedule is about 3 days behind (CodeVita Dec 12, lost day Dec 15).


## 2026-12-21: Scikit-learn I (Logistic Regression & Evaluation Metrics)

- Hours: Not recorded (add actual timed hours).
- Loaded the breast cancer dataset using `sklearn.datasets.load_breast_cancer(as_frame=True)` and trained a Logistic Regression classifier.
- Used a sequential 70/30 train-test split with `iloc`, resulting in 398 training rows and 171 testing rows.

**Results (environment: Windows 11, Python 3.14.5, scikit-learn; exact scikit-learn version not recorded)**

- Dataset shape: 569 rows × 31 columns.
- Target distribution: class 1 = 357, class 0 = 212.
- Training class-1 proportion: 0.5653 (56.53%).
- Testing class-1 proportion: 0.7719 (77.19%).
- Trained `LogisticRegression(max_iter=5000)`.
- Test accuracy: 0.9356725146 (93.57%), approximately 160 correct predictions out of 171.

**Confusion Matrix, Precision and Recall**

Confusion matrix:
```text
[[ 39   0]
 [ 11 121]]
```

Interpreted as `[[TN, FP], [FN, TP]]`:

- True Negatives: 39
- False Positives: 0
- False Negatives: 11
- True Positives: 121

- Precision: 1.0 (100%).
- Recall: 0.9166666667 (91.67%).
- Manual precision calculation: 121 / (121 + 0) = 1.0.
- Manual recall calculation: 121 / (121 + 11) = 0.9167.
- Predicted that precision would be higher than recall before examining the results.

**Average Precision (PR-AUC)**

- Used `model.predict_proba(X_test)[:, 1]` to obtain class-1 probabilities.
- Calculated Average Precision using `average_precision_score(y_test, probs)`.
- Average Precision: 0.9990279489 (~99.90%).
- Unlike accuracy, Average Precision evaluates precision across different classification thresholds.
- The high AP score indicates excellent ranking performance on this particular test set. It does not mean classification accuracy is 99.90%.

**Observations and mistakes**

- Precision was 100% despite 11 incorrect predictions because all 11 errors were false negatives. There were zero false positives.
- Recall was lower because the model missed 11 actual class-1 observations.
- Learned that precision does not penalise false negatives, whereas recall does.
- Identified that the dataset uses class 0 = malignant and class 1 = benign. Therefore, the current precision and recall measure identification of benign cases.
- The sequential split created a substantial difference in class distribution between training (56.53% class 1) and testing (77.19% class 1).
- This makes the evaluation potentially sensitive to dataset ordering. A stratified random split should be investigated.
- Initially did not understand why precision could be 100% despite classification errors or how changing the classification threshold affects precision and recall.

**Open items**

- Study classification thresholds and `predict_proba()` in depth.
- Experiment with thresholds 0.2, 0.3, 0.5, 0.7 and 0.8.
- Calculate F1-score at different thresholds.
- Understand and plot the Precision-Recall curve.
- Compare Average Precision with ROC-AUC.
- Revisit train-test splitting using `train_test_split` with stratification.
- Complete the conceptual study of precision, recall, confusion matrices and class imbalance.
- Git commit, push and PR for today's work.
- Add actual timed hours to this entry.