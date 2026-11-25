"""Sam0fc's matplotlib plot style, originally from the CoreClean figures.

    import plotstyle
    plotstyle.use()              # whole session/notebook
    with plotstyle.context():    # just one figure
        ...

Styles are the ``*.mplstyle`` files next to this module; edit them to change the look.
"""

from contextlib import contextmanager
from importlib.resources import files

import matplotlib.pyplot as plt

__all__ = ["DEFAULT", "available", "context", "style_path", "use"]
__version__ = "0.1.0"

DEFAULT = "coreclean"
_STYLE_DIR = files(__name__)


def style_path(name: str = DEFAULT) -> str:
    """Path to the ``.mplstyle`` file for style ``name``."""
    path = _STYLE_DIR / f"{name}.mplstyle"
    if not path.is_file():
        raise ValueError(f"no style {name!r}; available: {', '.join(available())}")
    return str(path)


def available() -> list[str]:
    """Names of the styles shipped with this package."""
    return sorted(p.name.removesuffix(".mplstyle") for p in _STYLE_DIR.iterdir() if p.name.endswith(".mplstyle"))


def _stack(name: str) -> list[str]:
    # reset to matplotlib defaults first so the result doesn't depend on earlier rc changes
    return ["default", style_path(name)]


def use(name: str = DEFAULT) -> None:
    """Apply the style globally (re-reads the file, so edits apply on the next call)."""
    plt.style.use(_stack(name))


@contextmanager
def context(name: str = DEFAULT):
    """Apply the style only inside a ``with`` block."""
    with plt.style.context(_stack(name)):
        yield
