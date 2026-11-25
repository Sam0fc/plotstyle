# plotstyle

My matplotlib plot style, pulled out of the CoreClean figure notebooks so every project can share it:

- the matplotlib defaults as a base
- Source Sans 3 font, normal weight, 8 pt
- a six-colour Purples cycle, dark to light

## Install

```bash
pip install git+https://github.com/Sam0fc/plotstyle.git
# or with uv
uv add git+https://github.com/Sam0fc/plotstyle.git
```

You need the [Source Sans 3](https://fonts.google.com/specimen/Source+Sans+3) font installed on your system. Without it, matplotlib warns and falls back to DejaVu Sans.

## Use

```python
import plotstyle

plotstyle.use()              # apply to everything after this line

with plotstyle.context():    # or just inside this block
    fig, ax = plt.subplots()
```

Matplotlib can also load it by name, with no import needed:

```python
plt.style.use(["default", "plotstyle.coreclean"])
```

## Edit the style

The whole style is one file: [`src/plotstyle/coreclean.mplstyle`](src/plotstyle/coreclean.mplstyle). Every line is a `key: value` [rcParam](https://matplotlib.org/stable/users/explain/customizing.html#the-matplotlibrc-file). For example:

```ini
font.size:        9
axes.spines.top:  False
axes.spines.right: False
legend.frameon:   False
savefig.dpi:      300
```

To edit with live results, clone the repo and install it in editable mode into the Python you plot from:

```bash
git clone git@github.com:Sam0fc/plotstyle.git ~/Documents/plotstyle
pip install -e ~/Documents/plotstyle
```

Then edit `coreclean.mplstyle` and re-run `plotstyle.use()` (or run all cells in
[`examples/preview.ipynb`](examples/preview.ipynb)). The file is read on every call, so you don't need to reinstall or restart the kernel.

When you're happy with the result, commit and push. Other machines and projects get the change after `pip install -U git+https://github.com/Sam0fc/plotstyle.git`.

### Adding another style

Drop another file such as `paper.mplstyle` next to `coreclean.mplstyle` and use it with `plotstyle.use("paper")`. `plotstyle.available()` lists all styles.

## Development

```bash
uv run --group dev pytest
```
