# Virtual Environment and Dependency Management


## Step 1: Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Step 2: Install dependencies

```bash
python -m pip install requests pyyaml python-dotenv
```

## Step 3: Freeze dependencies

```bash
python -m pip freeze > requirements.txt
```

## Step 4: Deactivate the environment

```bash
deactivate
```

## Step 5: Create a second virtual environment

```bash
python3 -m venv .venv_test
source .venv_test/bin/activate
```

## Step 6: Install dependencies from requirements.txt

```bash
python -m pip install -r requirements.txt
```

## Step 7: Verify installation

```bash
python -m pip list
python -c "import requests, yaml, dotenv; print('All packages imported successfully')"
```

## Step 8: Deactivate the environment

```bash
deactivate
```

## Conclusion
