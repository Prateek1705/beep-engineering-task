# job-feed-starter

A small Python job feed with a fresher feed and searchable JSON API.

## Run tests

```bash
pip install pytest
PYTHONPATH=. pytest -q
```

## Run the API

The API uses only the Python standard library:

```bash
python app.py
```

Then open `http://localhost:8000/jobs` or filter the fresher feed:

```text
http://localhost:8000/jobs?city=Pune&q=analyst
```

By default, `/jobs` returns fresher-friendly roles. Pass `fresher_only=false` to include all experience levels. Results are sorted newest first.
