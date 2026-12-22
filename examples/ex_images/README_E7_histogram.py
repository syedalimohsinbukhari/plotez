"""Created on May 17, 2026"""

import matplotlib.pyplot as plt
import numpy as np

from plotez import SAVE_DPI, hgc, plot_hist

rng = np.random.default_rng(1234)
data = rng.normal(loc=0, scale=1, size=5000)

h_cfg = hgc(bins=40, color="steelblue", ec="white", alpha=0.8)

plot_hist(
    data,
    x_label="Value",
    plot_title="Histogram of Normal Distribution",
    data_label="Normal",
    hist_config=h_cfg,
)

# plt.show()
plt.savefig("README_E7_histogram.png", dpi=SAVE_DPI)
plt.close()
