# 🏛️ Silent Council (`silent-council`)

> **7 adversarial AI minds debate behind closed doors. None of them are allowed to talk to you—except the Chief Arbiter who delivers one ruthless, unified verdict.**

[![Agent Skill Standard](https://img.shields.io/badge/Standard-SKILL.md-black)](#installation)
[![Compatible with Claude](https://img.shields.io/badge/Claude-Web%20%7C%20Desktop%20%7C%20Code-D97757)](#installation)
[![Compatible with ChatGPT](https://img.shields.io/badge/ChatGPT-Projects%20%7C%20GPTs%20%7C%20Codex-10A37F)](#installation)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-blue)](#architecture)

## Why Silent Council?

Standard LLMs suffer from **terminal sycophancy**—tell Claude or ChatGPT a flawed startup idea or a fragile software architecture, and they will enthusiastically cheer you off a cliff.

On the other hand, traditional "multi-agent debate" prompts drown you in **2,000 words of noisy roleplay monologues**.

**Silent Council solves both problems:**
1. **Closed-Door Debate:** 6 specialized critics tear your proposal apart internally while a 7th member (**The Chief Arbiter**) polices the debate, blocks empty praise, and runs a deterministic Python scoring engine with strict veto rules.
2. **Zero Noise Output:** The 6 critics are strictly forbidden from addressing you. You receive **one single, unified, <350-word executive ruling** with the exact fatal flaws and a 3-step action plan.

---

## The 7-Member Chamber

| Member | Role | Obsession |
| :--- | :--- | :--- |
| **1. The Chief Arbiter** | Supreme Moderator & Sole Spokesperson | Enforces anti-sycophancy, catches blind spots, settles trade-offs, issues final verdict. |
| **2. The Skeptic** | Devil's Advocate | Exposes unverified assumptions and week-one failure modes. |
| **3. The Architect** | First-Principles Engineer | Finds technical debt, over-engineering, and 100x bottlenecks. |
| **4. The Risk Auditor** | Security, Legal & Cost Paranoiac | Spots data leaks, compliance traps, and runaway API costs. |
| **5. The Pragmatist** | Lean Ship-It Operator | Cuts feature bloat and forces the shortest path to ROI. |
| **6. The End-User** | Impatient Customer | Attacks UX friction, jargon, and weak value propositions. |
| **7. The Futurist** | Post-Mortem Strategist | Looks 2 years ahead to diagnose why the project died. |

---

## Domain Presets

Invoke specialized council lenses by appending a preset flag to your prompt:
- `--preset code-review` — Pull requests, system architecture, refactoring plans.
- `--preset startup-pitch` — SaaS ideas, pricing models, GTM strategies.
- `--preset security-audit` — Pre-deployment production checks, auth flows, API exposure.

---

## Installation

### Option A: Claude Code / Codex CLI (Recommended)
Clone directly into your global or project skills folder:

```bash
# For Claude Code
git clone https://github.com/jhonkervitchverdieu-art/silent-council.git ~/.claude/skills/silent-council

# For OpenAI Codex / Universal Agents
git clone https://github.com/jhonkervitchverdieu-art/silent-council.git ~/.agents/skills/silent-council
```

### Option B: Claude.ai (Web / Desktop) & ChatGPT Projects
1. Download this repository as a `.zip` file (or upload `SKILL.md`, `scripts/arbiter_score.py`, and `presets/`).
2. **In Claude.ai:** Upload the `.zip` in **Settings → Capabilities → Skills** (or add the files to a **Claude Project**).
3. **In ChatGPT:** Upload the files into a **ChatGPT Project** or **Custom GPT** knowledge base.

---

## Usage

Simply ask Claude or ChatGPT to stress-test anything:

```text
Run the silent council on my SaaS idea: an AI wrapper that summarizes PDFs for lawyers at $49/month. --preset startup-pitch
```

```text
Challenge this database schema and API architecture before I push to production. --preset security-audit
```

*Need to see what happened behind closed doors? Append `--transcript` to unlock the anonymized minutes of the debate.*

---

## Try It in 30 Seconds

With no API setup required for the prompt protocol, install the skill and run this prompt:

```bash
git clone https://github.com/jhonkervitchverdieu-art/silent-council.git ~/.claude/skills/silent-council
```

```text
Run the silent council on this SaaS idea:
An AI tool that summarizes 300-page legal filings for solo attorneys
at $49/month. --preset startup-pitch
```

The result should be a single, compact verdict rather than a roleplay transcript:

```text
🔴 VETO / STOP — Survival Score: 38/100
The $49/month target may not compensate for low-will-to-pay
buyers, thin differentiation, and the cost of AI hallucination review.

#### 1. Fatal Flaws Uncovered
- ...

#### 2. The Core Tension Resolved
- ...

#### 3. Non-Negotiable Action Plan
1. Interview 10 target attorneys and document one paid-use case.
2. Build a single-document, citation-first prototype.
3. Test whether customers will replace a spreadsheet or legal research tool.
```

The example is illustrative. The council does not guarantee factual accuracy or legal advice.

## Reproducible Examples

Use these prompts to compare the council's output across common use cases:

- [Startup pitch](examples/startup-pitch.md) — test a thin AI wrapper for demand and differentiation.
- [Security audit](examples/security-audit.md) — find the most dangerous unaddressed pre-launch failure mode.
- [Code review](examples/code-review.md) — review an API export endpoint before merging.

## Launch

Ready-to-post LinkedIn and Reddit copy is available in [docs/launch-kit.md](docs/launch-kit.md).

To add an example, include the original prompt, preset, result, and the important context that would change the verdict.

## Optional Copilot Agents

Two repository-scoped custom agents are available in Copilot:

- `community-launch-drafter` prepares platform-specific copy for owner review; it cannot publish.
- `community-feedback-analyst` analyzes feedback and supplied metrics, then recommends evidence-backed improvements; it cannot edit the repository.

Invoke them by name in a Copilot conversation. They are on-demand profiles, not scheduled cloud automations, and they do not have access to external social accounts or analytics.

## Test the Scoring Engine

The Python scoring engine has zero third-party dependencies:

```bash
python3 scripts/arbiter_score.py 8 8 8 9 8 7
python3 scripts/arbiter_score.py 9 9 2 9 9 9
python3 -m unittest discover -s tests -v
```

Scores use a weighted average and add a 12-point penalty for each fatal dimension rated `3/10` or lower.

---

## Known Limits

- Verdict quality depends on the context and model you provide.
- The council is a structured critique, not empirical market research or a guarantee of correctness.
- It may miss domain-specific risks outside the supplied context.
- `--transcript` reveals an anonymized debate only when the host model follows the protocol.

## Contributing

Issues and pull requests are welcome. Good contributions include reproducible examples, preset improvements, scoring edge cases, and clear installation fixes. Please do not include secrets or private customer data.

---

## License

MIT
