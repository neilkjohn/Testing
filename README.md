## Codex Quick-Start Project (for Indian TMT Equity Research)

This is a **simple, 20-minute project** you can use to get back into coding and see where Codex can practically help your workflow.

### Project idea
Build a lightweight **"TMT signal screener"** that ranks companies using a few quarterly metrics:
- Revenue growth (QoQ)
- EBITDA margin change (percentage points)
- Valuation gap (sector P/E minus company P/E)

This repository includes:
- `src/tmt_signal_demo.py` — script that computes a simple weighted score and ranks names.
- `data/sample_tmt_companies.csv` — sample universe with dummy data.

### Why this is useful for you
Given your profile (engineering + finance + equity research), this mirrors a real workflow:
1. ingest data,
2. codify your framework,
3. generate ranked outputs fast,
4. iterate quickly with Codex.

### Run it
```bash
python3 src/tmt_signal_demo.py
```

### Suggested Codex prompts to try next
Copy-paste these prompts to see practical capability quickly:

1. **Refactor scoring model**
   - "Add normalization so each factor is z-scored before weights are applied."
2. **Screening filters**
   - "Drop companies with negative growth and print an exclusion table."
3. **Output formatting**
   - "Export ranked output to CSV and JSON."
4. **Simple visualization**
   - "Plot the composite score as a horizontal bar chart (matplotlib)."
5. **Research workflow idea**
   - "Convert this script into a weekly pipeline with date-stamped outputs and logs."

### High-value extensions for your TMT coverage
- Add **segment-level metrics** (wireless, broadband, enterprise, digital ads, etc.).
- Integrate **management guidance deltas** (promised vs delivered).
- Create **event-driven trackers** (tariff changes, policy updates, AI capex cycles).
- Add **peer relative valuation bands** (P/E, EV/EBITDA, EV/subscriber where relevant).
- Attach **investment note templates** auto-filled from quantitative outputs.

### Collaboration pattern with Codex
A practical loop:
1. You define the research question.
2. Codex scaffolds/updates code.
3. You validate assumptions and finance logic.
4. Codex adds automation/tests.
5. You productionize only the parts you trust.

This keeps your domain judgement in control while accelerating execution.
