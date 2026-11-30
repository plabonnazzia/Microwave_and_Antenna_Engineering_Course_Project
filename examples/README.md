# S11 Input Format

The analyzer accepts UTF-8 CSV with the exact columns:

```csv
frequency_ghz,s11_db
```

Populate the rows with real exported data: positive frequency in GHz and passive S11 magnitude in dB. Keep frequencies strictly increasing. Preserve the original simulator export before converting headers or units.

Use `templates/s11_input.csv` as an empty header template. No demonstration antenna performance dataset is included. Synthetic numeric values used by unit tests remain inside test code only.
