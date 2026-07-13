# Night OSS Kit

A tiny, dependency-free toolkit for keeping open-source maintenance focused when
you only have small windows of time.

This project is for maintainers and contributors who work in short sessions:
after work, after family time, or whenever focused time is scarce. It helps turn
rough notes into a small maintenance plan that can be committed publicly.

## Why this exists

Open-source maintenance often fails because of context switching, not because of
lack of motivation. When time is limited, the hardest part is deciding what to
do next and leaving enough context for the next session.

Night OSS Kit keeps that workflow simple:

- capture what you worked on
- mark the next smallest useful task
- record links to issues, pull requests, commits, or releases
- produce a short public maintenance log

## Usage

Requires Python 3.10 or newer.

Create a session log:

```powershell
python night_oss_kit.py new --project "my-oss-project" --focus "write README and license"
```

Add a task:

```powershell
python night_oss_kit.py task --project "my-oss-project" --text "Add installation docs"
```

Complete the first open task:

```powershell
python night_oss_kit.py done --project "my-oss-project"
```

Add a link:

```powershell
python night_oss_kit.py link --project "my-oss-project" --url "https://github.com/user/repo/pull/1"
```

Print a summary:

```powershell
python night_oss_kit.py summary --project "my-oss-project"
```

By default, logs are stored in `maintenance-log.json`.

## Testing

Run the test suite with the Python standard library:

```powershell
python -m unittest discover -s tests
```

## Example Output

```text
Project: my-oss-project
Sessions: 1
Open tasks: 1

Latest focus:
- write README and license

Next task:
- Add installation docs
```

## Roadmap

- Export summaries to Markdown
- Add issue triage categories
- Add release checklist generation
- Add GitHub issue and PR link grouping
- Add examples for maintainers with limited weekly time

## Contributing

Contributions are welcome. Useful first contributions include documentation
improvements, clearer examples, and small CLI features that keep the tool
dependency-free.

## License

MIT
