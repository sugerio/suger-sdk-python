# Suger Python SDK Development Guide

## Project Overview

The Suger Python SDK is an auto-generated client library for the Suger API, built using OpenAPI Generator from a specification that is itself generated from [marketplace-service](https://github.com/sugerio/marketplace-service).

## How to generate the code

### Step1: Updates OpenAPI spec to latest

```bash
./update-openapi.sh
```

### Step2: Regenerates Go SDK from OpenAPI spec
```bash
./regenerate.sh
```
Or, to use a different version
```bash
./regenerate.sh --version xxx
```

### Step3: Remove files the generator no longer produces
The generator does not delete files for operations or models that left the spec.
Delete every file listed in the previous `.openapi-generator/FILES` but not the new
one, plus `test/test_*.py` files that import a module that no longer exists, then run
`pytest`. Hand-written tests (`test/test_simple_test.py`, `test/test_api_enum_values.py`)
are not generated; keep them.
