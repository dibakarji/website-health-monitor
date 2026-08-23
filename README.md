# Website Health Monitor 🩺

Check whether websites are up, how fast they respond, and keep a CSV history of every check.

## Features

- One-shot checks or `--watch N` continuous monitoring
- Measures response time per site
- Appends every result to `uptime_log.csv` for later analysis
- Distinguishes HTTP error codes from network failures (DNS, timeout)
- Auto-prepends `https://`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python health_check.py github.com google.com
python health_check.py mysite.com --watch 60     # check every minute
python health_check.py example.com --no-log      # don't write CSV
```

## Example

```
[UP  ] github.com                                     200                  0.34s
[DOWN] some-dead-site.com                             ConnectionError      10.02s
```

---
Part of my **31 Python Projects** challenge - one small, genuine project at a time.
