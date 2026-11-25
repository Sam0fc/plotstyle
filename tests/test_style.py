import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pytest  # noqa: E402

import plotstyle  # noqa: E402

PURPLES = ["#4f1f8b", "#6c54a5", "#8b87bf", "#b1b1d5", "#d8d8ea", "#f2f0f7"]


def test_available_includes_default():
    assert plotstyle.DEFAULT in plotstyle.available()


def test_use_sets_coreclean_params():
    plt.rcParams["lines.linewidth"] = 7  # should be reset by the "default" base
    plotstyle.use()
    assert plt.rcParams["font.family"] == ["Source Sans 3"]
    assert plt.rcParams["font.size"] == 8
    assert plt.rcParams["axes.prop_cycle"].by_key()["color"] == PURPLES
    assert plt.rcParams["lines.linewidth"] == 1.5


def test_context_restores_previous_params():
    plt.style.use("default")
    with plotstyle.context():
        assert plt.rcParams["font.size"] == 8
    assert plt.rcParams["font.size"] == 10


def test_matplotlib_dotted_name_works():
    plt.style.use("plotstyle.coreclean")
    assert plt.rcParams["font.size"] == 8


def test_unknown_style_raises():
    with pytest.raises(ValueError):
        plotstyle.use("nope")
