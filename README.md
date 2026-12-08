# SBA 930 | Financial LLM Evaluation — learner MVP

**Per Scholas · AI Prompt Engineering · 2026-CAX-255**  
Instructor: Alexandros Karales (He/Him) · Lead AI & Data Analytics  
Starter project v1.0 · December 3, 2026

This is a deliberately skeletonized starter for **SBA 930 – Evaluating LLMs for Financial Forecasting and Risk Analysis**. It provides a working data loader, chronological split, persistence baseline, shared prompt harness and optional real Groq calls. It does not provide a completed assessment, real forecasts, risk analysis, optimized prompts or report conclusions. Use the required Per Scholas submission template.

## Quick start (VS Code)

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), extract the ZIP, open the extracted folder in VS Code, and run:

```shell
uv sync --dev
uv run pytest
```

### 1. Run without an API key

```shell
uv run sba930 baseline --csv data/practice_series.csv --value-col practice_index --cutoff 2024-06-01 --target 2024-08-01
```

Expected practice-only result: last observed value 102, actual 107, absolute error 5. These are invented numbers, not financial evidence. The cutoff is inclusive; the target must be later. Do not give the target value to either model before forecasting.

Preview exactly what both models would receive, without making a request:

```shell
uv run sba930 run --csv data/practice_series.csv --value-col practice_index --cutoff 2024-06-01 --target 2024-08-01 --units index --source synthetic-practice --prompt prompts/practice.txt
```

### 2. Configure live models

Copy `.env.example` to `.env` (`cp .env.example .env` in Git Bash, `Copy-Item .env.example .env` in PowerShell). Enter your own Groq API key from [Groq Console](https://console.groq.com/keys). Never commit or share your key.

```dotenv
GROQ_API_KEY=your_key_here
MODEL_A=openai/gpt-oss-20b
MODEL_B=openai/gpt-oss-120b
```

Both model IDs were listed in the [Groq model documentation](https://console.groq.com/docs/models) checked December 3, 2026. Verify access and limits in your account. You may select other distinct compatible models. Live calls may incur charges.

Add `--live` to the preview command above to send two actual inference requests. The same messages, temperature and completion budget go to both models. Outputs are saved individually in a JSON experiment record under `results/`. A failed model call is recorded, not replaced with fake output. A truncated output must be disclosed and rerun with a documented budget if needed. No browsing tools are enabled; models cannot automatically retrieve a URL.

### 3. Complete the assessment yourself

1. Download at least two genuine financial datasets; see `data/README.md`. Record provenance and units. Decide cutoff and target dates before viewing held-out values. The code does not enforce publication-time vintages or prevent pretrained-model hindsight.
2. Replace the TODO files in `prompts/` with your own prompts. Run each relevant forecasting task with the same data and prompt for both models. The monetary policy scenario may need a second series or additional cutoff-safe context. The starter processes one numerical series per call; extend it as needed.
3. Extract numeric forecasts from the actual model answers. Use `baseline` with `--forecast YOUR_NUMBER` to calculate one absolute error and compare with the last-value baseline. For more robust evaluation, implement MAE and RMSE in `evaluation.py`, repeat across several comparable windows and document the results. Do not aggregate different units into a single MAE/RMSE.
4. Investigate market, credit and liquidity risks using relevant evidence. Market prices alone cannot establish company creditworthiness or liquidity; obtain suitable financial statements or explicitly state insufficient data. Develop your own mitigations and verify their suitability.
5. Apply a prompt or workflow optimization. Keep the dataset, model and target fixed for the before/after comparison. Implement your own strategy in `experiment.py` or write a new prompt file. Assess changes in accuracy, relevance, reliability and failures. Repeated tests improve the evidence; do not tune on the final holdout repeatedly without disclosure.
6. Evaluate ethical considerations, including bias, confidentiality, hallucinations, uncertainty, transparency, and human oversight. Do not treat outputs as investment advice.
7. Complete the original Per Scholas report template: include methods, model settings, data sources, forecasts versus actuals, risk findings, optimization results, limitations, ethical guidelines, and your own conclusion. Attach relevant sanitized evidence. See `LEARNER_TASKS.md`.

## File map

- `src/sba930/data.py`: CSV loading and date cutoff.
- `src/sba930/llm.py`: minimal Groq integration; no tools or browsing.
- `src/sba930/experiment.py`: shared messages and learner extension points.
- `src/sba930/evaluation.py`: baseline, one error calculation, MAE/RMSE TODOs.
- `src/sba930/cli.py`: command-line entry point and experiment logging.
- `prompts/`: one practice prompt and five learner-authored TODO prompts.
- `tests/`: offline tests for existing functionality. Add your own tests for extensions.

## Troubleshooting

- `uv` not found: install uv, restart the terminal, and verify `uv --version`.
- `401`: check your API key locally. `429`: respect rate limits; retry later. `404/400`: confirm the model ID and settings with the provider.
- Missing target: choose an exact observation date; align frequency and units; do not interpolate secretly.
- FRED CSV column names vary: inspect headers and use `--date-col` and `--value-col` accordingly.
- Empty/truncated model output: review provider status and completion-token budget; record the failure and rerun transparently.

This starter uses a CLI, not Streamlit: SBA 930 evaluates financial model experimentation and reporting, not a specific GUI. A GUI is an optional enhancement. The project intentionally contains no completed forecast or submitted report.

## References

[Groq chat completions](https://console.groq.com/docs/text-chat) · [Groq API reference](https://console.groq.com/docs/api-reference) · [GPT-OSS 20B](https://console.groq.com/docs/model/openai/gpt-oss-20b) · [GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) · [FRED](https://fred.stlouisfed.org/) · [ALFRED](https://alfred.stlouisfed.org/)
