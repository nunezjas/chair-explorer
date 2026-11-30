# Chair Explorer — CPS 5745

## Run locally
Install `pip install -r requirements.txt`, then `python app.py`. Open http://localhost:5000.

## Colab
Upload the project ZIP using the appended notebook cells. Run them to extract, install, test and preview the server. Save your notebook and take screenshots of the viewer and filtered charts.

## Render
Extract ZIP, upload its contents to a GitHub repository (app.py must be at repository root). Create a Python web service on Render using that repository. Build: `pip install -r requirements.txt`. Start: `gunicorn --bind 0.0.0.0:$PORT app:app`. Select free plan if available. Test the public URL and record it in Canvas.

## Data and reproducibility
Five instructor meshes: https://drive.google.com/drive/folders/1i8I1LW76CKk8ZkmxFJRdoC1e-qOMSxCi?usp=drive_link . Individual links and original file checksums are in data/mesh_manifest.json. The bundled JSON geometry was extracted from the saved GLB viewer outputs of the supplied notebook; all five vertex/triangle counts match its original OFF measurements. The GLB representation uses float32 coordinates. The notebook's export cell can regenerate full precision JSON from the original OFF files. Measurements are taken from the notebook, rounded as displayed. Model units are not physical units. The web viewer centers, scales and rotates for display only.

Furniture: https://www.kaggle.com/datasets/ahmedkallam/ikea-sa-furniture-web-scraping . The uploaded cleaned CSV contains 3,357 rows and six columns: name, category, price (SAR), depth, height, width (source dimension fields; units not independently verified, not plotted). Cleaning removed missing names/categories/prices, nonpositive prices and duplicate selected records; missing dimensions are retained. Confirm license and version/download date on Kaggle before submitting. No mesh-to-product matches are asserted.

Routes: `/` renders the page, `/api/meshes` lists metadata and measurements, `/api/mesh/<model_id>` returns vertex and triangle arrays, `/api/furniture` returns cleaned records. Browser needs internet for pinned Three.js and D3 libraries and WebGL for the viewer.

## Findings
- chair_0886 has most vertices (3,062); chair_0866 has most triangles (2,864). These measures describe different aspects of geometric complexity.
- All five imported meshes are non-watertight; do not infer enclosed volume.
- The 376 chair listings average 991.51 SAR. Wardrobes have highest category mean (2,107.63 SAR) and children's furniture lowest (279.04 SAR). This is a historical sample, not current market pricing.

## AI collaboration note (verify and personalize)
AI suggested recovering geometry from the saved notebook viewer rather than re-downloading the original meshes. The recovered vertex and triangle counts were compared against the notebook's recorded counts and matched for all five. I should verify the rendered models, filters, and tooltips in Colab and record any changes before submitting.
