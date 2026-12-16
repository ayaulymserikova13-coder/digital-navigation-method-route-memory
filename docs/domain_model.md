# Domain model — digital navigation and route memory

**Authors** Ayaulym Serikova and Gulnar Khabibullayeva

## System context

The experiment compares prior map study (MAP) with an active turn-by-turn reference (TBT). A group label identifies the assigned navigation procedure. Every participant also reports past use of **both** methods. A reported trip count has a different meaning from an assignment.

```mermaid
flowchart LR
    P["Participants"] -->|"Questionnaire and memory tests"| R["Researchers"]
    R -->|"Private responses and key"| S["Local scoring"]
    S -->|"Frequency table only"| G["Shared repository"]
    G -->|"Code, protocol and counts"| A["Analysts"]
```

## Data flow

```mermaid
flowchart TD
    A["Private survey"] --> C["Validate eligibility, fields and allocation"]
    B["Private answer key"] --> D["Validate item codes and categories"]
    C --> E["Score each test and subtract paired trip counts"]
    D --> E
    E --> F["Count each value separately by group and metric"]
    F --> G["frequencies.csv"]
    G --> H["read_counts validates and expands each distribution"]
    H --> I["Group summaries and single-outcome comparisons"]
    S["Synthetic sample"] --> T["benchmark.py"]
    T --> U["benchmark_results.csv"]
```

| Entity | Grain and responsibility |
|---|---|
| Private survey | One row per participant, including eligibility, assigned group, characteristics, both habits and 19 responses |
| Private key | One correct Russian answer per scored item, matched by item code |
| In-memory scores | Two correct counts and percentages, hits, false alarms and a paired habit difference per person |
| Public frequency table | One occupied bin per group, metric and integer value. Each group–metric distribution sums to 25 |
| Expanded counts | One sorted list per metric within each group. A row position is a rank in separate distributions and has no participant identity |

## Reproducibility boundary

`src/process_data.py` validates the two private workbooks before exporting frequencies. Public readers can check the distributions and estimate separate memory contrasts. The paired habit differences survive aggregation because subtraction precedes counting. Subtracting the sorted trip columns would manufacture pairs. Correlations, participant trajectories and covariate adjustments require linked records. Checking consent, the key or individual scoring also requires authorized access to the original workbooks.

The [methodology card](methodology_card.md) records field procedures and measurement definitions. The current notebook and figures use the revised cohort. The historical summary CSVs and the earlier notebook at revision 7e1e42c concern a separate 20-person study. The synthetic benchmark has its own input and output and does not enter either study.
