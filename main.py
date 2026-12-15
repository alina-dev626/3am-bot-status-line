from pathlib import Path

line = "3:14 AM: Your position is down 12%. I tried to average down; the spreadsheet asked if this was a cry for help."

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(line + "\n", encoding="utf-8")
