# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "numpy==2.4.1",
#     "requests==2.32.5",
# ]
# ///

import marimo

__generated_with = "0.19.2"
app = marimo.App(width="full", auto_download=["html"])


@app.cell
def _():
    import requests
    return


@app.function
def sub(a, b):
    return a - b


@app.cell
def _():
    from notebook import add
    return (add,)


@app.cell
def _(add):
    add(1, 2)
    return


if __name__ == "__main__":
    app.run()
