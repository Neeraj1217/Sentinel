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

## 2026-12-22
**Hours:** 2 hours (estimate).

**Focus:** Reviewing and consolidating Scikit-learn concepts from December 21.

**Reason for the pause:** I did not have a sufficiently clear understanding of the operations and evaluation concepts used during the December 21 Logistic Regression experiment. Rather than moving immediately to another task, I spent time revisiting the previous work and understanding the operations performed.

**Key takeaway:** Completing an implementation without understanding the underlying operations is not meaningful progress. I prioritized conceptual clarity before proceeding to the next experiment.



## 2026-12-23

**Focus:** IEEE-CIS Transaction EDA
**Project:** SENTINEL  
**Task:** Exploratory Data Analysis (EDA) on IEEE-CIS Fraud Detection Dataset  
**Dataset:** `data/train_transaction.csv`  
**Environment:** Python 3.14.5 | Pandas 2.3.3 | Windows 11  
**Status:** Completed

---

## 1. Objective

Perform exploratory data analysis on the IEEE-CIS Fraud Detection dataset to understand:

- The distribution of legitimate and fraudulent transactions.
- Overall fraud percentage and class imbalance.
- Daily transaction volume and its fluctuations.
- Daily fraudulent transaction counts and fraud percentages.
- The relationship between daily transaction volume and fraud rate.

The analysis was performed using Pandas and Matplotlib.

## 2. Initial Predictions

Before running the analysis, I made the following predictions:

1. Daily transaction volume would remain relatively consistent, with some fluctuations potentially caused by external factors.
2. The daily fraud percentage would remain relatively consistent around 3.5%.
3. Weekends would have higher transaction volumes than weekdays.

These predictions were recorded before examining the results.

## 3. Dataset Overview

Loaded the dataset using only the following columns:

- `TransactionID`
- `isFraud`
- `TransactionDT`

Used `usecols` in `pd.read_csv()` to avoid loading unnecessary columns during this initial analysis.

**Dataset measurements:**

| Metric | Value |
|---|---:|
| Rows | 590,540 |
| Columns loaded | 3 |
| Memory usage | 13.52 MB |
| Total transactions | 590,540 |

The resulting DataFrame shape was `(590540, 3)`.

## 4. Fraud Distribution Analysis

Calculated the total number of fraudulent and legitimate transactions.

| Transaction Type | Count | Percentage |
|---|---:|---:|
| Legitimate (0) | 569,877 | 96.501% |
| Fraudulent (1) | 20,663 | 3.499% |
| **Total** | **590,540** | **100%** |

**Overall fraud rate:** 3.499%

Used:
- Boolean conditions and `.sum()` to count fraudulent and legitimate transactions.
- `.mean()` on the binary `isFraud` column to calculate the fraud rate.
- `.value_counts()` to examine class distribution.
- `.value_counts(normalize=True)` to calculate normalized proportions.

**Observation:**

The dataset is significantly imbalanced. Legitimate transactions account for approximately 96.5% of the observations, while fraudulent transactions account for approximately 3.5%.

This imbalance is important when developing fraud detection models because accuracy alone may be misleading.

## 5. Transaction Time Analysis

Examined the `TransactionDT` column using `.describe()`, `.min()`, and `.max()`.

| Metric | Value |
|---|---:|
| Minimum | 86,400 seconds |
| Maximum | 15,811,131 seconds |
| Duration | Approximately 182 days |

Since `TransactionDT` represents elapsed seconds, created a relative day column:

`df["day"] = df["TransactionDT"] // 86400`

**Results:**

- Unique days: 182
- First day: Day 1
- Last day: Day 182

These are relative elapsed-time buckets, not calendar dates.

## 6. Daily Transaction Volume Analysis

Grouped transactions by the derived `day` column using `groupby()` and `.size()`.

### Statistical Summary

| Metric | Value |
|---|---:|
| Number of days | 182 |
| Mean | 3,244.73 |
| Standard deviation | 827.19 |
| Minimum | 2,048 |
| 25th percentile | 2,786.75 |
| Median | 3,049.50 |
| 75th percentile | 3,399.75 |
| Maximum | 6,852 |

**Lowest transaction volume:**
- Day 136
- 2,048 transactions

**Highest transaction volume:**
- Day 22
- 6,852 transactions

### Visualization Observations

Created a line plot using Matplotlib to visualize daily transaction volume.

Observations:

1. Transaction volume was noticeably higher and more volatile during the initial 25 days.
2. After Day 25, daily transaction volume was generally lower, mostly fluctuating between approximately 2,500 and 3,500.
3. Additional spikes appeared around Days 92 and 124.
4. The maximum transaction volume occurred on Day 22.

**Prediction evaluation:**

My prediction that daily transaction volume would remain relatively consistent was incorrect.

The dataset exhibits considerable variation in daily transaction volume.

## 7. Daily Fraud Analysis

Grouped the dataset by `day` and calculated:

- Total transactions per day.
- Fraudulent transactions per day.
- Daily fraud rate.

Used Pandas `groupby()` and `agg()`.

### Statistical Summary

| Metric | Value |
|---|---:|
| Mean daily transactions | 3,244.73 |
| Mean daily fraudulent transactions | 113.53 |
| Mean daily fraud rate | 3.605% |
| Standard deviation of daily fraud rate | 0.998 percentage points |
| Minimum daily fraud rate | 1.097% |
| Maximum daily fraud rate | 6.994% |

**Highest fraud percentage:**
- Day 59
- 6.994%

**Lowest fraud percentage:**
- Day 25
- 1.097%

### Selected Day Comparison

| Day | Total Transactions | Fraudulent Transactions | Fraud Rate |
|---|---:|---:|---:|
| 22 | 6,852 | 147 | 2.145% |
| 25 | 5,742 | 63 | 1.097% |
| 59 | 2,402 | 168 | 6.994% |

### Visualization Observations

Created a line plot to visualize daily fraud percentages.

Observations:

1. Fraud rates fluctuated considerably across the 182 days.
2. The initial days generally exhibited lower fraud percentages.
3. Fraud rates became more volatile during the subsequent period.
4. Day 59 recorded the highest fraud percentage at approximately 6.99%.
5. The lowest fraud percentage occurred on Day 25 at approximately 1.10%.

**Prediction evaluation:**

My prediction that daily fraud percentages would remain relatively consistent around 3.5% was incorrect.

Although the overall fraud rate is approximately 3.5%, individual daily fraud rates vary considerably.

**Additional observation:**

The mean daily fraud rate (3.605%) differs from the overall fraud rate (3.499%).

This happens because the mean daily rate gives every day equal weight, whereas the overall fraud rate considers every transaction equally.

## 8. Transaction Volume vs. Fraud Rate Correlation

Investigated whether daily transaction volume and daily fraud percentage were linearly associated.

Calculated the Pearson correlation coefficient between:

- `daily_transactions`
- `daily_fraud["fraud_rate"]`

**Result:**

Correlation coefficient = **-0.417981**

### Interpretation

The result indicates a moderate negative linear association between daily transaction volume and daily fraud rate.

This suggests that:

- Higher daily transaction volumes tend to be associated with lower fraud percentages.
- Lower daily transaction volumes tend to be associated with higher fraud percentages.

However, this does not establish that increasing transaction volume causes fraud rates to decrease.

Correlation does not imply causation.

## 9. Limitations

The analysis has several limitations:

1. **Daily aggregation:** The original dataset contains 590,540 transactions, but the correlation analysis uses only 182 daily observations.

2. **Correlation versus causation:** The negative correlation does not establish a causal relationship between transaction volume and fraud rate.

3. **Equal weighting:** Each day receives equal weight in the correlation calculation, regardless of the number of transactions on that day.

4. **Calendar mapping:** `TransactionDT` represents elapsed time rather than directly providing calendar dates. Therefore, the prediction about weekends having higher transaction volumes could not be verified.

5. **Unexplained patterns:** The observed spikes and fluctuations have not been investigated sufficiently to establish their underlying causes.

## 10. Key Learnings

Through this exercise, I practiced:

- Loading selected columns from a large CSV using `usecols`.
- Measuring DataFrame memory usage.
- Calculating class distributions and fraud percentages.
- Using Boolean indexing and aggregation.
- Understanding the behavior of `.mean()` on binary columns.
- Working with `value_counts()` and normalized distributions.
- Understanding elapsed-time data and creating relative day buckets.
- Using `groupby()`, `.size()`, and `.agg()` for time-based aggregation.
- Calculating daily fraud rates.
- Visualizing time-series patterns using Matplotlib.
- Calculating and interpreting Pearson correlation.
- Distinguishing correlation from causation.
- Comparing initial hypotheses against actual experimental results.

## 11. Final Conclusion

The IEEE-CIS dataset contains 590,540 transactions, of which approximately 3.499% are fraudulent.

Daily transaction volume and daily fraud percentages both exhibit considerable variation across the 182-day observation period.

The Pearson correlation coefficient of -0.418 indicates a moderate negative linear association between daily transaction volume and fraud rate.

The initial predictions about consistent transaction volume and consistent daily fraud percentages were not supported by the observations.

The weekend-related prediction remains unverified because the dataset's elapsed-time values have not been mapped to actual calendar dates.

This exercise establishes an initial understanding of the dataset and provides a foundation for more detailed fraud analysis and feature engineering.



## 2026-12-24
**Focus:** Proxy Entity Analysis & ADR-001
**Time spent:** 2.5 hours  
**Branch:** `proxy-entity`  
**Dataset:** IEEE-CIS `train_transaction.csv`  
**Environment:** Python 3.14.5, Pandas 2.3.3, Windows 11

### 1. Objective

Investigate whether `card1 + addr1 + P_emaildomain` can serve as a useful proxy entity for grouping transactions.

Evaluate the impact of missing attributes on proxy uniqueness and frequency distributions.

### 2. Pre-experiment Predictions

| Metric | Prediction | Actual |
|---|---:|---:|
| Unique proxies / total transactions | ~30% | 15.30% |
| Singleton proxies / unique proxies | ≥50% | 48.37% |
| Transactions with at least one missing attribute | ~20% | 26.73% |
| Incomplete proxies among top 100 | ~10% | 41% |

**Confidence in predictions:** Approximately 20%.

### 3. Missing Value Analysis

Total transactions: 590,540

| Attribute | Missing values |
|---|---:|
| card1 | 0 |
| addr1 | 65,706 |
| P_emaildomain | 94,456 |

Missing attributes per transaction:

| Missing attributes | Transactions |
|---|---:|
| 0 | 432,668 |
| 1 | 155,582 |
| 2 | 2,290 |

Transactions with at least one missing attribute: 157,872 (26.73%).

### 4. Proxy Construction

Created composite proxies using:

`card1 + addr1 + P_emaildomain`

Missing values were replaced with the sentinel value `MISSING`.

A separate `missing_count` column was maintained to distinguish complete and incomplete proxies.

Results:

- Total unique proxies: 90,375
- Singleton proxies: 43,718
- Singleton percentage: 48.37%
- Maximum proxy frequency: 4,015

### 5. Complete vs Incomplete Proxy Analysis

| Metric | Complete | Incomplete |
|---|---:|---:|
| Transactions | 432,668 | 157,872 |
| Unique proxies | 73,407 | 16,968 |
| Singleton proxies | 36,502 | 7,216 |
| Singleton percentage | 49.73% | 42.53% |
| Maximum frequency | 2,242 | 4,015 |

Additional observations:

- Incomplete proxies represent 18.77% of all unique proxies.
- 6 out of the 10 most frequent proxies were incomplete.
- 41 out of the 100 most frequent proxies were incomplete (41%).

Incomplete proxies are disproportionately represented among high-frequency groups.

However, this is an observed association, not proof that missingness causes collisions.

### 6. Engineering Decision

Created `docs/ADR-001-data-strategy.md`.

Evaluated three approaches:

- Option A: Exclude incomplete records.
- Option B: Sentinel-based proxy construction.
- Option C: Partial proxy construction.

**Selected Option B for initial implementation.**

Incomplete proxies will be retained but distinguished from complete proxies during subsequent analysis and feature engineering.

This decision may be revised after evaluating downstream model performance.

### 7. Key Learnings

1. Composite identifiers can group transactions but cannot establish verified customer identity.
2. Missing attributes can reduce proxy distinctiveness.
3. High proxy frequency does not imply high entity-identification reliability.
4. Entity identification and fraud prediction are separate problems.
5. Missingness itself may contain useful information for fraud detection.

### 8. Limitations and Future Work

- No actual customer identities are available to validate proxy accuracy.
- No fraud-rate comparison between complete and incomplete proxies has been performed yet.
- No predictive model evaluation has been conducted.
- Further investigation is needed to determine whether proxy-based features improve fraud detection.

### 9. Execution

Executed `exercises/proxy_entity.py`.

Measured results using Pandas value counts, grouping and missing-value analysis.

**Git status:**
- Changes committed and pushed.
- Changes merged into `main`.
- Local and remote feature branches deleted.
- `main` synchronized with `origin/main`.


## 2026-12-26 — Proxy Fraud Rate Analysis

### 1. Objective

Investigate whether proxy completeness and frequency are associated with different fraud rates.

Additionally, examine the fraud rates of the ten most frequently occurring proxies.

Used the existing composite proxy:

`card1 + addr1 + P_emaildomain`

The `isFraud` column was included to calculate transaction-level fraud rates.

### 2. Pre-experiment Predictions

Dataset baseline fraud rate: 3.499%.

Recorded the following predictions before calculating the fraud rates:

1. Incomplete proxies would have a higher fraud rate than complete proxies.
2. Singleton proxies would have a lower fraud rate than repeat proxies.
3. The top 10 most frequent proxies would have a higher fraud rate than the dataset baseline.

All three predictions were directionally correct.

### 3. Complete vs Incomplete Proxy Fraud Analysis

| Group | Transactions | Fraudulent Transactions | Fraud Rate |
|---|---:|---:|---:|
| Complete | 432,668 | 10,434 | 2.4115% |
| Incomplete | 157,872 | 10,229 | 6.4793% |

Incomplete proxies had a substantially higher observed fraud rate than complete proxies.

### 4. Singleton vs Repeat Proxy Fraud Analysis

| Group | Transactions | Fraudulent Transactions | Fraud Rate |
|---|---:|---:|---:|
| Singleton | 43,718 | 1,167 | 2.6694% |
| Repeat | 546,822 | 19,496 | 3.5653% |

Repeat proxies had a higher observed fraud rate than singleton proxies.

### 5. Top 10 Most Frequent Proxy Fraud Analysis

Calculated individual fraud rates for the ten most frequent proxies.

| Proxy | Transactions | Fraudulent | Fraud Rate |
|---|---:|---:|---:|
| 15885_MISSING_hotmail.com | 4,015 | 81 | 2.0174% |
| 15885_MISSING_gmail.com | 3,840 | 281 | 7.3177% |
| 17188_299.0_gmail.com | 2,242 | 40 | 1.7841% |
| 12695_325.0_gmail.com | 2,047 | 119 | 5.8134% |
| 9500_204.0_gmail.com | 1,953 | 65 | 3.3282% |
| 3154_MISSING_hotmail.com | 1,894 | 63 | 3.3263% |
| 9633_MISSING_gmail.com | 1,758 | 470 | 26.7349% |
| 3154_MISSING_gmail.com | 1,543 | 164 | 10.6286% |
| 12839_264.0_gmail.com | 1,476 | 19 | 1.2873% |
| 15775_330.0_MISSING | 1,453 | 0 | 0.0000% |

**Combined top 10 results:**

- Transactions: 22,221
- Fraudulent transactions: 1,302
- Combined fraud rate: 5.8593%
- Dataset baseline: 3.499%

The combined fraud rate was higher than the dataset baseline.

However, individual proxy fraud rates varied considerably, ranging from 0% to approximately 26.73%.

### 6. Key Observations

1. Incomplete proxies had a considerably higher fraud rate than complete proxies.
2. Repeat proxies had a higher fraud rate than singleton proxies.
3. The ten most frequent proxies had a combined fraud rate above the dataset baseline.
4. High-frequency proxies did not consistently exhibit high fraud rates.
5. Missingness and proxy frequency may contain useful information for fraud detection.

### 7. Engineering Assessment and Limitations

The experiment provides evidence of associations between proxy characteristics and observed fraud rates.

Proxy completeness, frequency and individual proxy identities are potential candidates for fraud-detection features.

However:

- These comparisons are descriptive and do not establish predictive performance.
- Missingness does not necessarily cause fraud.
- A frequently occurring proxy is not necessarily fraudulent.
- No model evaluation has been performed to establish whether these features improve fraud detection.

**Temporal leakage consideration:**

Proxy frequency must be calculated using only information available before the transaction being evaluated.

Using frequencies calculated across the entire dataset would introduce future information into the model.

Further validation is required before using these features in a predictive model.

### 8. Execution

Executed `exercises/proxy_entity.py`.

Command used:

```powershell
& 'c:\dev\SENTINEL\venv\Scripts\python.exe' 'c:\dev\SENTINEL\exercises\proxy_entity.py'
```

Used Pandas for filtering, grouping, aggregation and fraud-rate calculations.


## 2026-12-27: Identity merge

- Hours: about 17 minutes for the analysis (timed). Wrap-up (PR, log) not included.
- Branch: `identity-merge`, script `exercises/identity_merge.py`

**Environment:** Windows 11, Python 3.14.5, pandas 2.3.3, full `train_identity.csv` and 3 columns of `train_transaction.csv` (`TransactionID`, `isFraud`, `TransactionDT`).

**Predictions (before running)**
- Identity file has fewer rows than transactions: yes, I predicted fewer. Result: correct.
- `TransactionID` is the join key: predicted yes. Result: correct.
- Rows after the merge: predicted 590,540. Result: correct.
- Number of `both`: predicted: Could not predict. Result: 144,233.
- Fraud rate with vs without identity: Result: see below.

**Results (command: `trans.merge(ident, on="TransactionID", how="left", indicator=True)`)**
- Identity file shape: (144,233, 41), so 40 identity columns plus `TransactionID`.
- `TransactionID` unique in the identity file: True.
- Rows before merge: 590,540. After: 590,540.
- `_merge` counts: both = 144,233, left_only = 446,307, right_only = 0.
- Share of transactions with an identity row: about 24.4% (144,233 / 590,540).
- Fraud rate, with identity: 0.07847 (7.85%). Without identity: 0.020939 (2.09%).
- Command for rates: `merged.groupby("_merge", observed=True)["isFraud"].mean()`

**What I learned**
- A left join kept all 590,540 rows because `TransactionID` is unique on the right side, so each transaction matches at most one identity row. If it repeated, the row count would have grown. (Correction: I first thought the join "removed duplicates". It did not.)
- `right_only = 0` means every identity row matched a transaction.
- Having identity data is linked to a higher fraud rate (about 3.7 times, my arithmetic). I don't know why. It could be how the data was collected.
- `_merge` is a label about how I built the table, not a feature. I should not use it as a model input. Whether a "has identity" flag could exist at scoring time in a live system is a question for later (training/serving skew).

**Mistakes and notes**
- Nothing.

**Open items**
- Commit, push, PR and merge for `identity-merge`: done
- Friday's PR cleanup: done
- Saturday's proxy fraud rates (complete vs incomplete, singleton vs repeat): done
- Next: Monday Dec 28, missing share per column (top 20) and a leakage-suspects list.


## 2026-12-28: Missing values and leakage suspects

- Hours: 26 minutes (timed).
- Branch: `missing-values`, script `exercises/missing_values.py`

**Environment:** Windows 11, Python 3.14.5, pandas 2.3.3, full `train_transaction.csv` and `train_identity.csv`.

**Predictions (before running)**
- Not recorded for this experiment.

**Results (command: `trans.merge(ident, on="TransactionID", how="left")`)**
- Merged dataset shape: (590,540, 434).
- Total columns: 434.
- Columns with zero missing values: 20.

**Top 20 columns by missing-value share**

| Rank | Column | Missing share |
|---:|---|---:|
| 1 | id_24 | 99.1962% |
| 2 | id_25 | 99.1310% |
| 3 | id_07 | 99.1271% |
| 4 | id_08 | 99.1271% |
| 5 | id_21 | 99.1264% |
| 6 | id_26 | 99.1257% |
| 7 | id_27 | 99.1247% |
| 8 | id_23 | 99.1247% |
| 9 | id_22 | 99.1247% |
| 10 | dist2 | 93.6284% |
| 11 | D7 | 93.4099% |
| 12 | id_18 | 92.3607% |
| 13 | D13 | 89.5093% |
| 14 | D14 | 89.4695% |
| 15 | D12 | 89.0410% |
| 16 | id_04 | 88.7689% |
| 17 | id_03 | 88.7689% |
| 18 | D6 | 87.6068% |
| 19 | id_33 | 87.5895% |
| 20 | id_09 | 87.3123% |

**What I learned**
- The columns with the highest missing-value shares are predominantly identity-related (`id_*`) features.
- The most-missing column, `id_24`, is missing in approximately 99.2% of transactions.
- Transaction-related columns such as `dist2`, `D7`, `D12`, `D13` and `D14` also have substantial missingness.
- Only 20 of the 434 columns have no missing values.
- Missingness itself may contain useful information for fraud detection, but this needs to be tested rather than assumed.

**Leakage suspects (not verified)**

Reviewed the available IEEE-CIS dataset descriptions before identifying potential concerns.

| Feature/group | Reason for investigation |
|---|---|
| `TransactionID` | Unique transaction identifier; could encourage memorization or expose dataset ordering patterns. |
| `TransactionDT` | Contains temporal information. Random train-validation splitting could produce unrealistic validation results by mixing earlier and later transactions. |
| `C1–C14` | Count-related features; exact calculation windows and information availability need investigation. |
| `D1–D15` | Time-delta features; reference events and availability at scoring time need investigation. |
| `M1–M9` | Match-related features; need to establish when the matching information becomes available. |
| `V1–V339` | Engineered features with undisclosed individual definitions and construction details. |
| `id_01–id_38` | Identity-related features; individual definitions and scoring-time availability need further investigation. |
| `isFraud` | Actual prediction target. Must be excluded from model input features. |

These are suspects, not verified leakage.

**Important distinction:** An identifier, anonymized feature or temporal feature is not automatically leakage. A feature becomes problematic when it contains information unavailable at prediction time or information derived from the outcome. Further investigation is required.

**Mistakes and notes**
- Pre-experiment predictions were not recorded.
- The dataset documentation provides broad feature descriptions but does not disclose enough detail to establish the exact construction and availability of every engineered feature.
- No actual leakage has been confirmed in this experiment.

**Open items**
- Missing-value analysis: done.
- Top 20 missing-value columns: documented.
- Leakage-suspects list: documented, not verified.
- Commit, push, PR and merge for `missing-values`: pending.
- Next: further investigate feature availability and leakage risks before model development.

## 2026-12-29: Time-based train/validation/test split

- Hours: 2.
- Branch: `time-split`, module `ml/split.py`, test `tests/test_split.py`

**Objective**

Implement a reusable chronological splitting function using `TransactionDT`, allocating approximately 70% of days to training, 15% to validation and 15% to testing.

**Predictions (before running)**
- No defensible prediction made for the fraud rates across the three partitions.

**Implementation**
- Created `time_based_split()` in `ml/split.py`.
- Default proportions: 70% train, 15% validation, 15% test.
- Converted `TransactionDT` into day buckets using integer division by 86,400.
- Allocated distinct days rather than individual transaction rows to prevent transactions from the same day being split across partitions.
- Added input validation for:
  - Missing `TransactionDT` column.
  - Missing timestamp values.
  - Proportions that do not sum to 1.
  - Non-positive proportions.
  - Insufficient distinct days to create all three partitions.
- Function returns three independent DataFrames.

**Results (full IEEE-CIS transaction dataset)**

- Total transactions: 590,540.
- Distinct days: 182.
- Day allocation: 127 train, 27 validation, 28 test.

| Partition | Days | Transactions | Fraud rate |
|---|---:|---:|---:|
| Train | 127 | 437,511 | 3.5053% |
| Validation | 27 | 74,487 | 3.4274% |
| Test | 28 | 78,542 | 3.5319% |
| Total | 182 | 590,540 | 3.4990% |

**Date boundaries (TransactionDT)**
- Train: 86,400 – 11,059,183.
- Validation: 11,059,220 – 13,391,998.
- Test: 13,392,056 – 15,811,131.

**What I learned**
- Splitting by individual rows can distribute transactions from the same day across multiple partitions.
- Converting timestamps into day buckets allows the split to preserve daily grouping.
- Chronological separation is important for evaluating fraud detection models on future transactions.
- Fraud rates were relatively consistent across the three partitions, with validation slightly lower than training and testing.
- The split function can be reused with different proportions.

**Testing**

- Created `tests/test_split.py`.
- Verified that the maximum training timestamp is earlier than the minimum validation timestamp.
- Verified that the maximum validation timestamp is earlier than the minimum test timestamp.
- Verified that adjacent partitions do not share day buckets.
- Tested a dataset with only two distinct days and confirmed that the function raises a `ValueError`.
- Full test suite: 4 passed using `python -m pytest -q`.

**Mistakes and notes**
- Initially ran `pytest -q`, which produced import errors for `ml` and `exercises`.
- Running `python -m pytest -q` resolved the import-path issue.
- Initially created the `time-split` branch without switching to it. Switched to the existing branch afterward.
- No pre-experiment fraud-rate predictions were recorded.

**Open items**
- Time-based split implementation: done.
- Chronological separation: verified.
- Same-day grouping: verified.
- Edge-case validation: tested.
- Engineering log entry: to be committed.
- Commit, push, PR and merge for `time-split`: pending.
- Next: proceed with the next planned SENTINEL task.
- imports only work via python -m pytest

## 2026-12-30: First logistic regression baseline

- Hours: 45 minutes (timed).
- Branch: `baseline-lr`
- Script: `ml/baseline.py`

**Environment:** Windows 11, Python 3.14.5, pandas 2.3.3, NumPy 2.5.5, scikit-learn 1.9.1.

**Predictions (before running)**
- Always-negative accuracy: approximately 97%.
- Expected Average Precision: approximately 0.034, close to the validation fraud prevalence.

**Objective**

Establish a first machine learning baseline using logistic regression on five numeric features: `TransactionAmt`, `C1`, `C2`, `C5`, and `C6`.

Used the existing chronological time-based split:
- Train: 437,511 rows.
- Validation: 74,487 rows.
- Test: 78,542 rows.

The test partition was left untouched.

**Preprocessing and model**

- Checked missing values in the selected features; all five had zero missing values, so imputation was unnecessary.
- Used `StandardScaler` followed by `LogisticRegression(max_iter=1000)` in a scikit-learn pipeline.
- Fitted the pipeline on training data and evaluated on validation data.

**Results**

Validation fraud prevalence: 3.4274%.

| Metric | Result |
|---|---:|
| Model accuracy | 0.9664 |
| Always-negative accuracy | 0.9657 |
| Average Precision | 0.1446 |
| Recall at precision ≥ 50% | 0.09166 |
| Selected probability threshold | 0.05391 |
| Precision at selected threshold | 0.50649 |

The selected threshold maximized recall among the evaluated thresholds achieving at least 50% precision.

**Observations and learnings**

- Predicted Average Precision was approximately 0.034; the measured result was 0.1446, around 4.2 times the validation fraud prevalence.
- Accuracy improved only slightly over the always-negative baseline, demonstrating why accuracy alone is insufficient for evaluating an imbalanced classification problem.
- At the selected operating point, the model achieved approximately 50.65% precision but detected only 9.17% of actual fraud cases.
- The selected threshold was determined using validation data. Its operating-point metrics should not be treated as an unbiased estimate of final generalization performance.
- StandardScaler was fitted through the pipeline on training data only.
- This is an initial baseline, not a production-ready fraud detection model.

## 2026-12-31: Weekly review and venv rebuild

- Hours: 15 minutes (timed)
- Branches merged today: none

**Results**
- Venv rebuilt from `requirements.txt` on Python 3.14.5: install succeeded, imports `ok`, `python -m pytest` gave 4 passed (3 parser tests, 1 split test).
- Caveat: the pip cache was warm, so this does not prove a download on a clean machine.
- Correction: I was told to expect 7 tests; the real count is 4.

**Quiz (my answers, then corrections)**
- Split by day because it prevents boundary blurring. Correction: a row-level cut puts one day's transactions in both parts.
- Fill values come from train only because of prevention of data leakage. validation may have higher value than on real outside data.
- AP of a no-skill model equals the fraud prevalence (0.0343 on validation).
- Accuracy is misleading at 3.5% fraud because always predicting "not fraud" gets about 96.5%.
- `for ... else`: the else runs when the loop finished without `break`.

**Week summary (Dec 25 to Dec 31)**
- Hours per day: approx 30mins (mark each timed or estimate).
- Done: identity merge, missing values, leakage suspects, time-based split with test, logistic regression baseline (AP 0.1446, recall 0.0917 at precision about 0.5).

**Open items**
- Fraud rate by proxy (complete vs incomplete) not measured yet.
- Features for the baseline were picked by guess, not selection.