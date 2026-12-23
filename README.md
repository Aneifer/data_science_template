# Data Science Template

A starting point for data science projects in Python: a clear folder structure, tested code and a notebook that avoids common mistakes.

Updated: December 2026

## Start a new project

1. On GitHub, choose **Use this template**, or clone this repository.
2. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), a program that manages Python versions and packages.
3. Rename the package. Replace `project_name` with your name in lowercase letters and underscores:

   ```bash
   mv src/project_name src/my_project
   grep -rl project_name --exclude-dir={.git,.venv} --exclude=README.md . | xargs sed -i 's/project_name/my_project/g'
   ```

   On a Mac, use `sed -i ''` instead of `sed -i`.
4. Set the name, description and author in `pyproject.toml`.
5. Install everything:

   ```bash
   uv sync
   uv run pre-commit install
   ```

6. Replace this README with the outline at the bottom.

## Daily work

| Task | Command |
|---|---|
| Open the notebooks | `uv run jupyter lab` |
| Add a package | `uv add polars` |
| Run the tests | `uv run pytest` |
| Check and format the code | `uv run ruff check --fix . && uv run ruff format .` |

GitHub runs the same checks on every pull request. `uv.lock` records the exact version of every package and belongs in the repository.

## Structure

```
├── conf/local          Settings for your computer only, not uploaded
├── data                Not uploaded, only the folders are
│   ├── 01_raw          Original data, never changed
│   ├── 02_intermediate
│   ├── 03_processed    Ready for analysis
│   ├── 04_models
│   ├── 05_model_output
│   └── 06_reporting
├── notebooks           Start with 01_exploration/ml_template.ipynb
├── references          Data dictionaries, manuals
├── results/img-chart   Finished charts
├── src/project_name    Code that several notebooks use
│   ├── paths.py        Paths of the data folders
│   ├── processing
│   ├── models
│   ├── visualisation
│   └── utils
└── tests
```

Passwords and keys go into a `.env` file. It is not uploaded.

## README outline for your project

```markdown
# Project name

One paragraph: Which question does the project answer, and for whom?

## Result
The most important finding, with a chart.

## Data
Source, period, licence, known gaps.

## Method
What you did and why. What the result cannot tell.

## Run it yourself
uv sync, then the commands in the right order.
```

---

The folder structure is based on the [DSSG machine learning pipeline](https://github.com/dssg/hitchhikers-guide/tree/master/sources/curriculum/0_before_you_start/pipelines-and-project-workflow).
