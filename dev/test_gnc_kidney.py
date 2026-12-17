# %% [markdown]
# # GNC Kidney segmentor (case)
#
# This example shows the use of the {py:func}`~miblab_dl.gnc_kidney` 
# wrapper for the Dixon Kidney segmentation trained on the German 
# National Cohort (Kellner et al 2024).

# %% 
import os

import numpy as np
from miblab_plot import mosaic_overlay
import miblab_dl as dl
import dbdicom as db

# %% [markdown]
# ## Location of the model weights

# %%
DATABASE = r'C:\Users\md1spsx\Documents\Data\Dixon'
RESULTS = r'C:\Users\md1spsx\Documents\Data\cmseg'

DIXON = {
    'Pre': [
        'Dixon_1_out_phase', 
        'Dixon_1_in_phase', 
        'Dixon_1_water', 
        'Dixon_1_fat'
    ],
    'Post': [
        'Dixon_post_contrast_1_out_phase', 
        'Dixon_post_contrast_1_in_phase', 
        'Dixon_post_contrast_1_water', 
        'Dixon_post_contrast_1_fat'
    ]
}


outputfolder = os.path.join(RESULTS, 'gnc')
os.makedirs(outputfolder, exist_ok=True)


for study in db.studies(DATABASE):
    #for dixon in ['Pre', 'Post']:
    for dixon in ['Pre']:

        # Outputs
        file = os.path.join(outputfolder, f'Patient_{study[1]}_Study_{study[2][0]}_Dixon_{dixon}.png')
        if os.path.exists(file):
            continue

        # Read DICOM data in the correct order. 
        dicom_series = [db.series(study, contains=d)[0] for d in DIXON[dixon]]
        volumes = [db.volume(series, verbose=0) for series in dicom_series]

        # Convert to a 4D input array and read spacing
        array = np.stack([v.values for v in volumes], axis=-1)
        affine = volumes[0].affine

        # Input water and fat
        labels, probs = dl.gnc_kidney(array[...,2:], affine=affine)

        out_phase = array[...,0]
        mosaic_overlay(
            out_phase,
            labels,
            margin=[16,16,2],
            opacity=0.4,
            verbose=0,
            file=file,
        )
