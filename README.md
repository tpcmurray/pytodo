
Setup

```bash
# Create virtualenv (optional but recommended)
python -m venv venv
source venv/bin/activate    # or venv\Scripts\activate on Windows

# Install the only required dependency
pip install rich

# Run from project root
python -m pytodo add "Finish agent hierarchy test" --priority 2 --project agents
python -m pytodo add "Write real README"
python -m pytodo ls
python -m pytodo done  # type first few chars of id
python -m pytodo delete abc123
```