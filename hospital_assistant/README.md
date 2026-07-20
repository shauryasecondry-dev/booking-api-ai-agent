# Hospital AI Assistant

LangGraph-based console agent: intake -> planner (intent) -> entity extraction ->
resolver -> tool router -> response.

## What's implemented
Every intent has a real, data-backed handler (no stubs):
appointment booking/cancel/reschedule, doctor availability, symptom-to-disease
lookup, medicine lookup, prescriptions, reminders, and emergency detection
(keyword + symptom + pregnancy override).

## Fix applied in this build
`graph/tool_router_node.py` -> `handle_medicine`: previously it only looked up
medicine when `state["disease"]` was already known (e.g. "medicine for
diabetes"). If you asked about a *symptom* instead (e.g. "what medicine for a
headache"), disease stayed empty and you'd get "Disease name not provided."
It now first resolves disease from symptoms (same logic as the disease_lookup
path) before looking up medicine.

## Setup

```bash
cd agent
GROQ_API_KEY=gsk_your_key_here ./setup.sh
```

If `setup.sh` won't execute:
```bash
chmod +x setup.sh
GROQ_API_KEY=gsk_your_key_here ./setup.sh
```

Windows (no setup.sh support):
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Then create a file named `.env` in this folder containing:
```
GROQ_API_KEY=gsk_your_key_here
```

## Run

```bash
source venv/bin/activate   # Windows: venv\Scripts\activate
python app.py
```

Try:
- `Book appointment with Dr. Aditi Sharma tomorrow at 8 PM.`
- `What medicine should I take for a headache?`
- `I have fever and cough, what could it be?`
- `Show me available doctors.`
- `Cancel appointment A002`
- `Remind me about appointment A001`

Type `exit` to quit.

## Notes
- Data lives in `data/*.csv`, reloaded fresh at startup.
- `appointments.csv` is written to on booking/cancel/reschedule - close it in
  Excel (or anything else with it open) before running.
- `app_test.py` / `test_reminder.py` are standalone scripts for testing one
  flow without the interactive loop.
- Architecture note: the planner LLM only classifies intent into one of a
  fixed list; a hardcoded router then calls the matching tool. It's an
  LLM-classified router over real tools, not a self-directing multi-step
  agent that chooses its own tool sequence.
