# log-anomaly-compressor

Repeated log lines hide the small set of message shapes that deserve attention.

```text
python compress.py events.log --min-count 2
```

```text
3 job <number> failed
```

## How it works

The command reads a local text log, replaces decimal numbers and UUIDs with placeholders, and counts the resulting message shapes. It prints shapes that meet the minimum count, with the most common shape first. The output gives an analyst a shorter list to inspect while leaving the original log untouched.

## Test

```text
python test_compress.py
```

The tool uses only the Python standard library and local files.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
