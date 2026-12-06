from pydantic import BaseModel, Field

from analysis_core import compare


class Observation(BaseModel):
    latency_ms: float = Field(ge=0, allow_inf_nan=False)
    status: int = Field(ge=100, le=599)


class Comparison(BaseModel):
    before: list[Observation] = Field(min_length=1, max_length=50000)
    after: list[Observation] = Field(min_length=1, max_length=50000)

    def report(self):
        def rows(window):
            return [(row.latency_ms, row.status) for row in window]

        return compare(rows(self.before), rows(self.after))
