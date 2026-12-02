import csv
import html
import json
import shutil
from pathlib import Path

from color_config import (
    accent_color,
    font_color,
    heading_color,
    hover_color,
    landing_instruction_color,
    line_color,
    muted_font_color,
    page_background,
    surface_color,
)


DATABASE_PATH = Path("data/Varieties.csv")
SOURCE_IMAGES_DIR = Path("images")
DOCS_DIR = Path("docs")
VARIETIES_DIR = DOCS_DIR / "varieties"
DOCS_IMAGES_DIR = DOCS_DIR / "images"


def escape(value):
    return html.escape(str(value), quote=True)


def render_variety_page(row):
    variety_id = escape(row["Variety_ID"])

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(row['Variety_ID'])} | Seed Dossier</title>
  <link rel="icon" type="image/png" href="../images/Logo.png">
  <link rel="shortcut icon" type="image/png" href="../images/Logo.png">
  <link
    rel="stylesheet"
    href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css"
  >
  <style>
    :root {{
      color-scheme: light;
      --pico-background-color: {page_background};
      --pico-color: {font_color};
      --pico-muted-color: {muted_font_color};
      --pico-muted-border-color: {line_color};
      --pico-primary: {accent_color};
      --pico-primary-hover: {font_color};
      --pico-card-background-color: {surface_color};
      --pico-card-border-color: {line_color};
    }}

    body {{
      background: {page_background};
      color: {font_color};
    }}

    article {{
      background: {surface_color};
      border: 1px solid {line_color};
    }}

    article > header {{
      background: {surface_color};
      color: {font_color};
      border-bottom: 1px solid {line_color};
    }}

    article header p,
    article header em,
    small {{
      color: {muted_font_color};
    }}

    table {{
      background: {surface_color};
      border: 1px solid {line_color};
    }}

    table th {{
      background: {hover_color};
      color: {font_color};
      border-color: {line_color};
    }}

    table tr,
    table tbody tr,
    table td {{
      background: {surface_color};
      border-color: {line_color};
      color: {font_color};
    }}

    article h1,
    article h2 {{
      color: {heading_color};
    }}

    a {{
      color: {accent_color};
    }}

    a:hover {{
      color: {font_color};
    }}

    .brand-link {{
      display: inline-flex;
      align-items: center;
      gap: 0.65rem;
    }}

    .brand-logo {{
      width: 48px;
      height: 48px;
      object-fit: contain;
    }}

    .variety-grid {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) minmax(0, 2fr);
      gap: 2rem;
      align-items: start;
    }}

    .variety-image {{
      width: 100%;
      aspect-ratio: 4 / 3;
      object-fit: cover;
      border-radius: 8px;
    }}

    .metric-table {{
      text-align: right;
    }}

    .metric-table th:first-child {{
      text-align: left;
    }}

    @media (max-width: 720px) {{
      body {{
        font-size: 0.95rem;
      }}

      body > main {{
        padding-inline: 1rem;
      }}

      nav {{
        margin-block: 0.5rem 1rem;
      }}

      nav ul {{
        align-items: center;
        flex-wrap: wrap;
        gap: 0.5rem;
      }}

      .brand-logo {{
        width: 40px;
        height: 40px;
      }}

      article {{
        margin-block: 1rem;
        padding: 1rem;
      }}

      article h1 {{
        font-size: 2rem;
      }}

      article h2 {{
        font-size: 1.35rem;
      }}

      .variety-grid {{
        grid-template-columns: 1fr;
        gap: 1rem;
      }}

      .variety-image {{
        max-height: 22rem;
      }}

      table {{
        font-size: 0.875rem;
      }}

      table th,
      table td {{
        padding-inline: 0.5rem;
        overflow-wrap: anywhere;
      }}
    }}
  </style>
</head>
<body>
  <main class="container">
    <nav aria-label="Breadcrumb">
      <ul>
        <li>
          <a class="brand-link" href="../index.html">
            <img class="brand-logo" src="../images/Logo.png" alt="Seed Dossier logo">
            <span>Seed Dossier</span>
          </a>
        </li>
        <li>{escape(row['Variety_ID'])}</li>
      </ul>
    </nav>

    <article>
      <header>
        <p><em>{escape(row['Taxa_SciName'])}</em></p>
        <h1>{escape(row['Variety_ID'])}</h1>
        <p>{escape(row['Description'])}</p>
      </header>

      <div class="variety-grid">
        <img
          class="variety-image"
          src="../images/{escape(row['Variety_ID'])}.png"
          alt="{escape(row['Variety_ID'])} seed variety"
        >

        <div>
          <h2>Variety details</h2>
          <table>
            <tbody>
              <tr><th scope="row">NCBI Tax ID</th><td><a href="https://www.ncbi.nlm.nih.gov/datasets/taxonomy/{escape(row['Taxa_ID'])}/" target="_blank" rel="noopener">{escape(row['Taxa_ID'])}</a></td></tr>
              <tr><th scope="row">Taxonomic rank</th><td>{escape(row['Taxa_rank'])}</td></tr>
              <tr><th scope="row">Scientific name</th><td><em>{escape(row['Taxa_SciName'])}</em></td></tr>
              <tr><th scope="row">Remarks</th><td>{escape(row['Remarks'])}</td></tr>
              <tr><th scope="row">Seed source</th><td>{escape(row['Seed_Source'])}</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <h2>Growing data</h2>
      <table class="metric-table">
        <thead>
          <tr>
            <th scope="col">Metric</th>
            <th scope="col">Indoor</th>
            <th scope="col">Outdoor</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Marketable weight (g)</th>
            <td>{escape(row['Indoor_Marketable_Weight_grams'])}</td>
            <td>{escape(row['Outdoor_Marketable_Weight_grams'])}</td>
          </tr>
          <tr>
            <th scope="row">Height (cm)</th>
            <td>{escape(row['Indoor_Height_cm'])}</td>
            <td>{escape(row['Outdoor_Height_cm'])}</td>
          </tr>
          <tr>
            <th scope="row">Canopy diameter (cm)</th>
            <td>{escape(row['Indoor_Canopy_Diameter_cm'])}</td>
            <td>{escape(row['Outdoor_Canopy_Diameter_cm'])}</td>
          </tr>
          <tr>
            <th scope="row">Number of leaves</th>
            <td>{escape(row['Indoor_n_Leaves'])}</td>
            <td>{escape(row['Outdoor_n_Leaves'])}</td>
          </tr>
          <tr>
            <th scope="row">Brix</th>
            <td>{escape(row['Indoor_Brix'])}</td>
            <td>{escape(row['Outdoor_Brix'])}</td>
          </tr>
        </tbody>
      </table>
    </article>
  </main>
</body>
</html>
"""


def render_landing_page(rows):
    seed_data = json.dumps(rows, ensure_ascii=False).replace("<", "\\u003c")

    grouped_rows = {}
    for row in rows:
        grouped_rows.setdefault(row["Taxa_ID"], []).append(row)

    inventory_sections = []
    for taxa_id, varieties in grouped_rows.items():
        scientific_name = varieties[0]["Taxa_SciName"]
        rank = varieties[0]["Taxa_rank"]
        table_rows = "".join(
            f"""
            <tr>
              <td><a href="varieties/{escape(variety['Variety_ID'])}.html">{escape(variety['Variety_ID'])}</a></td>
              <td>{escape(variety['Description'])}</td>
            </tr>
            """
            for variety in varieties
        )
        inventory_sections.append(f"""
        <details class="variety-group">
          <summary>
            <span>{escape(scientific_name)}</span>
            <small>{escape(rank)} · NCBI Tax ID: <a href="https://www.ncbi.nlm.nih.gov/datasets/taxonomy/{escape(taxa_id)}/" target="_blank" rel="noopener">{escape(taxa_id)}</a></small>
          </summary>
          <div class="variety-table-wrap">
            <table>
            <thead>
              <tr>
                <th scope="col">Variety ID</th>
                <th scope="col">Description</th>
              </tr>
            </thead>
              <tbody>{table_rows}</tbody>
            </table>
          </div>
        </details>
        """)

    inventory_html = "".join(inventory_sections)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Seed Dossier</title>
  <link rel="icon" type="image/png" href="images/Logo.png">
  <link rel="shortcut icon" type="image/png" href="images/Logo.png">
  <link
    rel="stylesheet"
    href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css"
  >
  <style>
    :root {{
      color-scheme: light;
      --pico-background-color: {page_background};
      --pico-color: {font_color};
      --pico-muted-color: {muted_font_color};
      --pico-muted-border-color: {line_color};
      --pico-primary: {accent_color};
      --pico-primary-hover: {font_color};
      --pico-card-background-color: {surface_color};
      --pico-card-border-color: {line_color};
    }}

    body {{
      min-height: 100vh;
      background: {page_background};
      color: {font_color};
    }}

    body > main {{
      min-height: 100vh;
      padding-block: 0 3rem;
    }}

    .landing-hero {{
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: flex-end;
      padding-bottom: 2rem;
    }}

    .landing-bottom {{
      width: 100%;
      text-align: center;
    }}

    .landing-bottom header {{
      margin-bottom: 1.25rem;
    }}

    .landing-logo {{
      display: block;
      width: min(144px, 32vw);
      height: auto;
      margin: 0 auto 0.75rem;
      object-fit: contain;
    }}

    .landing-bottom h1 {{
      color: {heading_color};
      font-weight: 750;
    }}

    .landing-bottom header p {{
      color: {landing_instruction_color};
      font-weight: 600;
      margin-bottom: 0;
    }}

    .search-wrap {{
      position: relative;
      max-width: 48rem;
      margin-inline: auto;
    }}

    #search {{
      margin-bottom: 0;
      background: {surface_color};
      border: 1px solid {line_color};
      color: {font_color};
    }}

    #search:focus {{
      background: {hover_color};
      border-color: {accent_color};
      box-shadow: 0 0 0 3px {hover_color};
    }}

    #search::placeholder {{
      color: {muted_font_color};
      opacity: 0.7;
    }}

    #suggestions {{
      position: absolute;
      z-index: 10;
      top: calc(100% + 0.5rem);
      right: 0;
      left: 0;
      max-height: min(24rem, 45vh);
      overflow-y: auto;
      border: 1px solid {line_color};
      border-radius: 8px;
      background: {surface_color};
      box-shadow: var(--pico-box-shadow);
      text-align: left;
    }}

    .suggestion {{
      display: grid;
      gap: 0.15rem;
      padding: 0.75rem 1rem;
      border-bottom: 1px solid var(--pico-muted-border-color);
      text-decoration: none;
      color: {font_color};
    }}

    .suggestion:hover {{
      background: {hover_color};
    }}

    .suggestion:last-child {{
      border-bottom: 0;
    }}

    .suggestion strong {{
      color: {accent_color};
    }}

    .suggestion span {{
      color: {font_color};
      font-weight: 600;
    }}

    .suggestion small {{
      color: {muted_font_color};
    }}

    .suggestion-empty {{
      color: {muted_font_color};
      padding: 0.75rem 1rem;
    }}

    .variety-inventory {{
      max-width: 64rem;
      margin-inline: auto;
    }}

    .variety-inventory > h2 {{
      color: {heading_color};
      text-align: center;
      margin-bottom: 1.5rem;
    }}

    .variety-group {{
      margin-bottom: 2rem;
    }}

    .variety-group summary {{
      display: grid;
      gap: 0.25rem;
      padding: 1rem 1.25rem;
      background: {surface_color};
      border: 1px solid {line_color};
      border-radius: 8px;
      color: {heading_color};
      font-size: 1.35rem;
      font-weight: 700;
      cursor: pointer;
      list-style: none;
    }}

    .variety-group summary::-webkit-details-marker {{
      display: none;
    }}

    .variety-group summary::after {{
      content: "+";
      justify-self: end;
      grid-row: 1 / span 2;
      grid-column: 2;
      align-self: center;
      color: {accent_color};
      font-size: 1.5rem;
    }}

    .variety-group[open] summary {{
      background: {hover_color};
      border-bottom-left-radius: 0;
      border-bottom-right-radius: 0;
    }}

    .variety-group[open] summary::after {{
      content: "−";
    }}

    .variety-group summary small {{
      display: block;
      color: {muted_font_color};
      font-size: 0.875rem;
      font-weight: 400;
    }}

    .variety-table-wrap {{
      padding: 0.75rem;
      border: 1px solid {line_color};
      border-top: 0;
      border-radius: 0 0 8px 8px;
      background: {surface_color};
    }}

    .variety-group table {{
      background: {surface_color};
      border: 1px solid {line_color};
    }}

    .variety-group th {{
      background: {hover_color};
      color: {font_color};
      border-color: {line_color};
    }}

    .variety-group td {{
      background: {surface_color};
      color: {font_color};
      border-color: {line_color};
    }}

    @media (max-width: 720px) {{
      body > main {{
        padding-inline: 1rem;
      }}

      .landing-hero {{
        min-height: 100svh;
        align-items: flex-end;
        padding-bottom: 1.5rem;
      }}

      .landing-logo {{
        width: min(112px, 36vw);
        margin-bottom: 0.5rem;
      }}

      .landing-bottom header {{
        margin-bottom: 1rem;
      }}

      .landing-bottom h1 {{
        font-size: 2rem;
      }}

      .landing-bottom header p {{
        font-size: 0.95rem;
      }}

      #suggestions {{
        max-height: 40vh;
      }}

      .variety-inventory {{
        margin-top: 1rem;
      }}

      .variety-inventory > h2 {{
        font-size: 1.5rem;
      }}

      .variety-group summary {{
        padding: 0.85rem 1rem;
        font-size: 1.05rem;
      }}

      .variety-table-wrap {{
        overflow-x: auto;
      }}

      .variety-group table {{
        min-width: 32rem;
      }}
    }}
  </style>
</head>
<body>
  <main class="container">
    <div class="landing-hero">
      <div class="landing-bottom">
      <header>
        <img class="landing-logo" src="images/Logo.png" alt="Seed Dossier logo">
        <h1>Seed Dossier</h1>
        <p>Search seed varieties by ID, species, description, remarks, or seed source.</p>
      </header>

      <div class="search-wrap">
        <input
          id="search"
          type="search"
          role="combobox"
          aria-label="Search seed varieties"
          aria-controls="suggestions"
          aria-expanded="false"
          aria-autocomplete="list"
          placeholder="Try Lettuce, Cai Xin, or Company z"
          autocomplete="off"
        >

        <div id="suggestions" role="listbox" aria-label="Variety suggestions" hidden></div>
      </div>
      </div>
    </div>

    <section class="variety-inventory" aria-labelledby="variety-inventory-heading">
      <h2 id="variety-inventory-heading">Varieties listed by taxonomy</h2>
      {inventory_html}
    </section>
  </main>

  <script id="seed-data" type="application/json">{seed_data}</script>
  <script>
    const varieties = JSON.parse(document.getElementById("seed-data").textContent);
    const searchInput = document.getElementById("search");
    const suggestions = document.getElementById("suggestions");

    function escapeHtml(value) {{
      const element = document.createElement("span");
      element.textContent = String(value ?? "");
      return element.innerHTML;
    }}

    function matchesQuery(variety, query) {{
      if (!query) {{
        return true;
      }}

      const searchableText = [
        variety.Variety_ID,
        variety.Taxa_SciName,
        variety.Taxa_rank,
        variety.Description,
        variety.Remarks,
        variety.Seed_Source
      ].join(" ").toLowerCase();

      return searchableText.includes(query);
    }}

    function renderSuggestions() {{
      const query = searchInput.value.trim().toLowerCase();

      if (!query) {{
        suggestions.replaceChildren();
        suggestions.hidden = true;
        searchInput.setAttribute("aria-expanded", "false");
        return;
      }}

      const matches = varieties.filter((variety) => matchesQuery(variety, query));

      if (matches.length === 0) {{
        suggestions.innerHTML = '<div class="suggestion-empty">No varieties found</div>';
        suggestions.hidden = false;
        searchInput.setAttribute("aria-expanded", "true");
        return;
      }}

      suggestions.innerHTML = matches.map((variety) => `
        <a
          class="suggestion"
          role="option"
          href="varieties/${{encodeURIComponent(variety.Variety_ID)}}.html"
        >
          <strong>${{escapeHtml(variety.Taxa_SciName)}}</strong>
          <span>${{escapeHtml(variety.Variety_ID)}}</span>
          <small>${{escapeHtml(variety.Description)}}</small>
        </a>
      `).join("");
      suggestions.hidden = false;
      searchInput.setAttribute("aria-expanded", "true");
    }}

    searchInput.addEventListener("input", renderSuggestions);

    searchInput.addEventListener("keydown", (event) => {{
      if (event.key === "Enter") {{
        const query = searchInput.value.trim().toLowerCase();
        const firstMatch = varieties.find((variety) => matchesQuery(variety, query));

        if (firstMatch) {{
          window.location.href = `varieties/${{encodeURIComponent(firstMatch.Variety_ID)}}.html`;
        }}
      }}

      if (event.key === "Escape") {{
        suggestions.hidden = true;
        searchInput.setAttribute("aria-expanded", "false");
      }}
    }});

    document.addEventListener("click", (event) => {{
      if (!event.target.closest(".search-wrap")) {{
        suggestions.hidden = true;
        searchInput.setAttribute("aria-expanded", "false");
      }}
    }});
  </script>
</body>
</html>
"""


def main():
    VARIETIES_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    logo_source = SOURCE_IMAGES_DIR / "Logo.png"
    if not logo_source.is_file():
        raise FileNotFoundError(f"Missing logo: {logo_source}")
    shutil.copy2(logo_source, DOCS_IMAGES_DIR / logo_source.name)

    with DATABASE_PATH.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        rows = list(reader)

    generated_count = 0

    for row in rows:
        variety_id = row["Variety_ID"]
        source_image = SOURCE_IMAGES_DIR / f"{variety_id}.png"

        if not source_image.is_file():
            raise FileNotFoundError(f"Missing image for {variety_id}: {source_image}")

        shutil.copy2(source_image, DOCS_IMAGES_DIR / source_image.name)

        output_path = VARIETIES_DIR / f"{variety_id}.html"
        output_path.write_text(render_variety_page(row), encoding="utf-8")
        generated_count += 1

        print(f"Generated {output_path}")

    index_path = DOCS_DIR / "index.html"
    index_path.write_text(render_landing_page(rows), encoding="utf-8")

    print(f"Generated {index_path}")
    print(f"Generated {generated_count} variety pages")


if __name__ == "__main__":
    main()
