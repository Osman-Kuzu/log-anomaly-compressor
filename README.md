# log-anomaly-compressor

Repeated log lines hide the small set of message shapes that deserve attention.

```text
python compress.py events.log --min-count 2
```

```text
3 job <number> failed
```

The command exits with status 0. It groups local text by two simple token patterns. It does not decide whether a message is malicious or collect logs.

## Test

```text
python test_compress.py
```

The tool uses only the Python standard library and local files.

What is not built yet is listed in [ROADMAP.md](ROADMAP.md).
