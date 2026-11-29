from pathlib import Path
import tomllib

def test_contract():
    root = Path(__file__).parents[1]
    data = tomllib.loads((root / "agent.toml").read_text(encoding="utf-8"))["agent"]
    assert (data["interface_version"], data["id"]) == ("1.0", "takwin")

