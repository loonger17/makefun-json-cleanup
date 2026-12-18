import os
from pathlib import Path


PROGRAM = """const { readFileSync } = require('node:fs');
const records = JSON.parse(readFileSync(0, 'utf8'));
const firstById = new Map();
for (const record of records) {
  const { id } = record;
  if (!firstById.has(id)) firstById.set(id, record);
}
const result = [...firstById.values()].sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(result));
"""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(PROGRAM.encode("utf-8"))


if __name__ == "__main__":
    main()
