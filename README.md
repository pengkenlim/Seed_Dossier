# Seed Dossier

Seed Dossier is a static web resource for exploring seed varieties. It reads `data/Varieties.csv`, copies matching images from `images/`, and generates searchable HTML in `docs/` for deployment with GitHub Pages.

## Features

- Searchable landing page with live species and variety suggestions
- Expandable taxonomy groups using NCBI Tax IDs
- Individual variety pages with indoor and outdoor growing data
- Responsive pastel plant theme with a shared color configuration
- Static output with no runtime CSV fetching or backend

## Project structure

```text
.
├── data/
│   └── Varieties.csv
├── docs/
│   ├── index.html
│   ├── images/
│   └── varieties/
├── images/
│   ├── Logo.png
│   └── <Variety_ID>.png
├── color_config.py
├── generate_site.py
└── .github/workflows/deploy-pages.yml
```

## WSL/Linux setup

From WSL:

```bash
cd /mnt/c/Users/plant/Seed_Dossier

python3 -m venv seeddossier_env
source seeddossier_env/bin/activate
python3 generate_site.py
```

If `seeddossier_env` already exists:

```bash
source seeddossier_env/bin/activate
python3 generate_site.py
```

## Data format

`data/Varieties.csv` must contain these fields:

```text
Taxa_ID
Taxa_rank
Taxa_SciName
Variety_ID
Description
Indoor_Marketable_Weight_grams
Indoor_Height_cm
Indoor_Canopy_Diameter_cm
Indoor_n_Leaves
Indoor_Brix
Outdoor_Marketable_Weight_grams
Outdoor_Height_cm
Outdoor_Canopy_Diameter_cm
Outdoor_n_Leaves
Outdoor_Brix
Remarks
Seed_Source
```

Each variety also needs `images/<Variety_ID>.png`. The build fails when an expected image is missing.

## Local preview

```bash
cd /mnt/c/Users/plant/Seed_Dossier
source seeddossier_env/bin/activate
python3 generate_site.py
python3 -m http.server --directory docs 8000
```

Open `http://localhost:8000/`.

## GitHub Pages deployment

The repository is configured to publish the generated `docs/` directory through GitHub Actions.

1. Commit and push changes on `main`.
2. In GitHub, open **Settings > Pages**.
3. Set **Source** to **GitHub Actions**.
4. Open **Actions** and verify the **Deploy Seed Dossier to GitHub Pages** workflow completes.

The workflow rebuilds the site from `data/Varieties.csv` and deploys the current `docs/` output on every push to `main`.

A manual deployment can also be started from **Actions > Deploy Seed Dossier to GitHub Pages > Run workflow**.

## Color configuration

Edit `color_config.py` to change the shared page, surface, hover, text, accent, and line colors. Run `python3 generate_site.py` again to regenerate every HTML file.

