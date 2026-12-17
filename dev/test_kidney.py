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
MODELFILE = r'C:\Users\md1spsx\Documents\Data\EliasKellner\kidneymodel\model_patchwork.json'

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


outputfolder = os.path.join(RESULTS, 'kidney')
os.makedirs(outputfolder, exist_ok=True)


for study in db.studies(DATABASE):
    for dixon in ['Pre', 'Post']:

        # Outputs
        file = os.path.join(outputfolder, f'Patient_{study[1]}_Study_{study[2][0]}_Dixon_{dixon}.png')
        if os.path.exists(file):
            continue

        # Read DICOM data in the correct order. 
        dicom_series = []
        for d in DIXON[dixon]:
            all_series = db.series(study, contains=d)
            if len(all_series) > 0:
                dicom_series.append(all_series[0])
        if len(dicom_series) < 4:
            print(f"Missing data for file {file}")
            continue

        #dicom_series = [db.series(study, contains=d)[0] for d in DIXON[dixon]]
        volumes = [db.volume(series, verbose=0) for series in dicom_series]

        # Convert to a 4D input array and read spacing
        array = np.stack([v.values for v in volumes], axis=-1)
        spacing = volumes[0].spacing

        # Input water and fat
        labels = dl.kidney_dixon(array, spacing)

        out_phase = array[...,0]
        mosaic_overlay(
            out_phase,
            labels,
            margin=[16,16,2],
            opacity=0.4,
            verbose=0,
            file=file,
        )
