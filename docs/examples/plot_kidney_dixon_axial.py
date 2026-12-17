# %% [markdown]
# # Kidney on Dixon (case)
#
# This example shows the use of the {py:func}`~miblab_dl.kidney_dixon` model to 
# segment kidney parenchyma on Dixon data. In this example the data are resliced 
# to axial orientation before feeding intot he model.

# %% 
import numpy as np
import vreg
from miblab_plot import mosaic_overlay
import miblab_dl as dl


# %% [markdown]
# ## Download data

# %%
dixon_array, spacing, affine = dl.load_dixon_case()

# %% [markdown]
# ## Reslice to axial

# %%
vols = [vreg.volume(dixon_array[...,i], affine).reslice(orient='axial') for i in range(dixon_array.shape[-1])]
dixon_array = np.stack([v.values for v in vols], axis=-1)

# %% [markdown]
# ## Predict kidney masks

# %%
label_image = dl.kidney_dixon(dixon_array, vols[0].spacing, verbose=False)

# %% [markdown]
# ## Display results

# %%
# %matplotlib inline
out_phase = dixon_array[...,0]

mosaic_overlay(
    out_phase,
    label_image,
    margin=[16,16,2],
    opacity=0.4,
    verbose=0,
)