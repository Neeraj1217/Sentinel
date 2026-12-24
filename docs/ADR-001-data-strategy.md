# ADR-001: Proxy Entity and Missing Data Strategy

- **Date:** December 24, 2026
- **Status:** Accepted (Initial Implementation)
- **Project:** SENTINEL
- **Dataset:** IEEE-CIS Fraud Detection — `train_transaction.csv`

## 1. Context

SENTINEL requires a way to group transactions that potentially share common identifying characteristics.

For the initial proxy entity experiment, three attributes were selected:

- `card1`
- `addr1`
- `P_emaildomain`

These attributes were combined to construct a composite proxy:

`card1 + addr1 + P_emaildomain`

The composite proxy is an approximation of a shared entity, not a verified customer identifier. Different customers may share the same combination, and one customer may have multiple combinations.

A significant concern was the presence of missing values in the selected attributes.

Initial analysis of 590,540 transactions revealed:

| Attribute | Missing values |
|---|---:|
| card1 | 0 |
| addr1 | 65,706 |
| P_emaildomain | 94,456 |

Overall, 157,872 transactions (26.73%) had at least one missing attribute.

## 2. Options Considered

### Option A: Exclude incomplete records

Remove transactions containing one or more missing proxy attributes.

**Advantages:**
- Uses only fully observed proxy combinations.
- Avoids grouping records based on incomplete combinations.

**Disadvantages:**
- Discards 26.73% of the available transactions.
- Potentially loses useful fraud-related information.
- Introduces the possibility of selection bias.

### Option B: Sentinel-based proxy construction

Replace missing values with an explicit sentinel value (`MISSING`) and construct composite proxies.

Track missingness separately using a `missing_count` attribute.

**Advantages:**
- Retains all transactions.
- Makes missingness explicit.
- Allows complete and incomplete proxies to be analysed separately.
- Preserves potentially useful information from partially observed records.

**Disadvantages:**
- Different underlying entities may share the same incomplete proxy.
- Missing values can increase proxy collisions.
- Incomplete proxies require additional caution during downstream feature engineering.

### Option C: Partial proxy construction

Construct proxies using only available attributes while explicitly tracking which attributes contributed to each proxy.

**Advantages:**
- Retains available information without treating missing values as ordinary identifiers.
- Allows flexibility in handling different missingness patterns.

**Disadvantages:**
- Requires additional implementation complexity.
- Different proxy structures may complicate comparisons.
- Still cannot guarantee that transactions sharing a partial proxy belong to the same entity.

## 3. Experimental Evidence

The initial experiment produced the following results:

| Metric | Complete proxies | Incomplete proxies |
|---|---:|---:|
| Transactions | 432,668 | 157,872 |
| Unique proxies | 73,407 | 16,968 |
| Singleton proxies | 36,502 | 7,216 |
| Singleton percentage | 49.73% | 42.53% |
| Maximum frequency | 2,242 | 4,015 |

Additional observations:

- Total unique proxies: 90,375.
- Unique proxies as a percentage of transactions: 15.30%.
- Incomplete proxies represented 18.77% of all unique proxies.
- 6 out of the 10 most frequent proxies were incomplete.
- 41% of the 100 most frequent proxies were incomplete.

These observations suggest that incomplete proxies are disproportionately represented among high-frequency groups.

However, frequency alone does not establish whether transactions belong to the same customer or whether the proxy is predictive of fraud.

## 4. Decision

**Option B is selected for the initial implementation.**

Missing values will be represented using an explicit sentinel value (`MISSING`).

A separate missingness indicator will be maintained so that complete and incomplete proxies can be distinguished during analysis and downstream feature engineering.

Incomplete proxies will not automatically be discarded, but they will not be treated as equally reliable as complete proxies for entity identification.

## 5. Consequences

- All transactions remain available for subsequent analysis.
- Missingness information is preserved.
- Complete and incomplete proxy distributions can be evaluated independently.
- Downstream fraud features must account for proxy completeness.
- Proxy frequency must not be interpreted as verified customer identity.

## 6. Future Considerations

Further experiments should investigate:

1. Whether proxy completeness affects fraud prediction performance.
2. Whether different combinations of attributes produce more useful proxy entities.
3. Whether partial proxy construction (Option C) provides better results.
4. Whether proxy-based frequency features improve model performance.

The selected strategy is an initial engineering decision and may be revised based on subsequent experimental evidence.