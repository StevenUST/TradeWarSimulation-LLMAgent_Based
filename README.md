# TradeWarSimulation-LLMAgent_Based

A multi-agent LLM simulation framework for studying strategic policy decision-making in trade war and energy policy scenarios.

## Overview

This project uses multiple LLM-powered agents with different domain expertise to simulate how a country makes policy decisions under complex geopolitical and economic conditions. The framework models a deliberation process where **Consultant Agents** provide specialized recommendations, and a **Country Agent** synthesizes their input to make final decisions.

### Architecture

```
Trigger (scenario context for a specific time period)
    |
    v
[6 Consultant Agents] -- each deliberates independently over N rounds
    |  Economic | PoliSocial | ResourceTech | TradeNetwork | PolicyTools | Historical
    v
Aggregate & normalize scores (PoliSocial weighted 2x)
    |
    v
Country Agent (with consultant input + decision threshold)
    |
    v
Helper Agent (extract & format responses)
    |
    v
Logs (final_evaluation/)
```

### Agent Roles

| Agent | Role |
|-------|------|
| **Economic** | Evaluates GDP, trade balance, currency, and tariff impacts |
| **PoliSocial** | Assesses political dynamics, public opinion, and alliance factors (weighted 2x) |
| **ResourceTech** | Analyzes resource dependencies and technological capabilities |
| **TradeNetwork / EnergyNetwork** | Examines trade partner relationships and supply chain dynamics |
| **PolicyTools** | Reviews available policy instruments and their feasibility |
| **Historical** | Provides historical context and precedent analysis |
| **Country Agent** | Synthesizes all consultant recommendations into a final decision |
| **Helper Agent** | Extracts binary choices and reformats responses for consistency |

## Supported Scenarios

| Scenario | Actions | Time Periods |
|----------|---------|-------------|
| `TradeWar` | Wait For Action vs. Declare Trade War | Feb 2018 - Nov 2020 (16 periods) |
| `TradeWar2025` | Wait For Action vs. Declare Trade War | Jan 2025 - Jul 2025 (4 periods) |
| `Energy` | Promote Renewables vs. Promote Fossil Fuels | Jan 2017 - Jan 2024 (10 periods) |
| `B_TradeWar` | Baseline: Country Agent only (no consultants) | Feb 2018 - Nov 2020 |
| `D_TradeWar` | Detailed variant with extended triggers | Feb 2018 - Nov 2020 |

## Installation

```bash
git clone https://github.com/StevenUST/TradeWarSimulation-LLMAgent_Based.git
cd TradeWarSimulation-LLMAgent_Based
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your-api-key-here
```

## Usage

```bash
python main.py --scenario TradeWar --model o3-mini --temp 1.0 --rounds_consultant 10 --rounds_country 10
```

### Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--scenario` | `TradeWar` | Scenario type: `TradeWar`, `TradeWar2025`, `Energy`, `B_TradeWar`, `D_TradeWar` |
| `--model` | `o3-mini` | LLM model: `o3-mini`, `o4-mini-2025-04-16`, `gpt-4o-mini`, `claude-3-5-haiku-20241022` |
| `--rounds_consultant` | `10` | Number of deliberation rounds per consultant |
| `--rounds_country` | `10` | Number of deliberation rounds for country agent |
| `--temp` | `1.0` | Temperature for LLM generation |
| `--threshold` | `0.5` | Decision threshold for country agent |
| `--repeat` | `1` | Number of experimental repetitions |
| `--seed` | `27` | Random seed (`-1` for non-deterministic) |
| `--idx` | `-1` | Test run index identifier |

### Run Multiple Scenarios

```bash
bash run.sh
```

## Project Structure

```
.
├── main.py                 # Entry point and experiment orchestration
├── agents/
│   ├── base_agent.py       # Base class for LLM API communication
│   ├── consultant_agent.py # Domain-specific consultant agents
│   ├── country_agent.py    # Country-level decision-making agent
│   └── helper_agent.py     # Response extraction and formatting
├── prompts/
│   ├── tradewar/           # Trade war scenario prompts (profiles, actions, instructions)
│   ├── energy/             # Energy policy scenario prompts
│   ├── b_tradewar/         # Baseline variant prompts
│   └── d_tradewar/         # Detailed variant prompts
├── triggers/
│   ├── TradeWar/           # Monthly trade war situation descriptions
│   ├── D_TradeWar/         # Detailed variant triggers
│   └── Energy/             # Energy policy situation descriptions
├── utils/
│   ├── util.py             # Response parsing and aggregation utilities
│   └── logger.py           # Experiment logging infrastructure
├── final_evaluation/       # Experiment output logs
└── requirements.txt
```

## Output

Results are saved to `final_evaluation/{scenario}/{date}/{model}/t{temp}/` with three log types per time period:

- **combine log**: Consultant scores and aggregated reasoning
- **raw_responses log**: Raw country agent output
- **interpreted log**: Cleaned and formatted country agent decisions
