# Software Verification Record

## Automated Coverage

The release passes **41 automated tests**. Coverage includes:

- S11 threshold interpolation, separate bands and sweep-limited intervals.
- Threshold-only points and plateaus, which are excluded from reported bandwidth.
- Missing columns/values, nonfinite data, repeated frequencies and invalid units/sign conventions.
- SVG/XML output and command-line analysis with temporary test input.
- Material, margin, frequency, monitor and geometry bounds.
- Every parametric override before construction, without mutating its source configuration.
- Direct and history-encoded discrete/waveguide source detection.
- Complete and incomplete repository layouts.

Run:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python tools/check_repository.py
python tools/release_checks.py --verify-native
```

## Release Checks

The release was checked using the Python test suite, Markdown links, SVG/XML parsing, native-file hashes and PDF text extraction. CI is configured for Python 3.9/3.12 on Windows and Linux; the configured CI matrix is distinct from the checks executed while preparing this release.

These checks verify software behavior and file preservation. CST compilation, native-model reopening, solver convergence and electromagnetic performance are separate tasks in the next project phase. Synthetic numeric test fixtures remain inside the test suite and are not presented as antenna results.
