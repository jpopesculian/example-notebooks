# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "numpy==2.4.1",
# ]
# ///

import marimo

__generated_with = "0.19.2"
app = marimo.App(width="full", auto_download=["html"])


@app.cell
def _():
    import numpy
    return


@app.function
def add(a, b):
    return a + b


@app.cell
def _():
    from notebook2 import sub
    return (sub,)


@app.cell
def _(sub):
    sub(1, 2)
    return


if __name__ == "__main__":
    app.run()
