#!/usr/bin/env python3
"""template_method - Template Method pattern: define algorithm skeleton."""
import sys
from abc import ABC, abstractmethod

class DataProcessor(ABC):
    def process(self, data):
        parsed = self.parse(data)
        validated = self.validate(parsed)
        transformed = self.transform(validated)
        return self.format_output(transformed)
    @abstractmethod
    def parse(self, data): pass
    @abstractmethod
    def validate(self, parsed): pass
    def transform(self, validated):
        return validated  # hook, optional override
    @abstractmethod
    def format_output(self, data): pass

class CSVProcessor(DataProcessor):
    def parse(self, data):
        return [line.split(",") for line in data.strip().split("\n")]
    def validate(self, parsed):
        return [row for row in parsed if len(row) > 0 and any(c.strip() for c in row)]
    def transform(self, validated):
        return [row for row in validated if len(row) >= 2]
    def format_output(self, data):
        return {"rows": len(data), "data": data}

class NumberProcessor(DataProcessor):
    def parse(self, data):
        return [float(x) for x in data.split()]
    def validate(self, parsed):
        return [x for x in parsed if x == x]  # filter NaN
    def format_output(self, data):
        return {"count": len(data), "sum": sum(data), "data": data}

def test():
    cp = CSVProcessor()
    r = cp.process("a,b\nc,d\ne")
    assert r["rows"] == 2
    assert r["data"] == [["a", "b"], ["c", "d"]]
    np = NumberProcessor()
    r = np.process("1 2 3 4 5")
    assert r["count"] == 5 and r["sum"] == 15.0
    print("OK: template_method")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
    else:
        print("Usage: template_method.py test")
