import pandas as pd
from src.validate import Validator


class DummyLogger:
    def info(self,*a,**k): pass
    def warning(self,*a,**k): pass


def test_validation_rules(tmp_path):
    cfg = {
        "validation": {
            "min_duration_sec": 1,
            "allowed_call_types": ["voice","sms","data"]
        },
        "idempotency": {"natural_key":["call_id"]}
    }
    df = pd.DataFrame({
        "call_id": ["A","B","C"],
        "duration_sec": [10, 0, 5],
        "call_type": ["voice","invalid","data"],
        "customer_id": ["X","Y","Z"],
        "tower_id": ["T1","T2","T3"],
        "timestamp": pd.to_datetime(["2024-01-01","2024-01-01","NaT"])
    })
    p = tmp_path / "cleaned.parquet"
    df.to_parquet(p, index=False)
    valid_out = tmp_path / "cleaned"
    invalid_out = tmp_path / "invalid"
    valid_out.mkdir(); invalid_out.mkdir()

    v = Validator(cfg, DummyLogger())
    vp, ip = v.run(str(p), str(valid_out), str(invalid_out))
    assert vp.endswith(".parquet")
