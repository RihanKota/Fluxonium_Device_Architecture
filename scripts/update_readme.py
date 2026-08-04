"""
Automatically generate README.md
"""

from pathlib import Path
import json
import pandas as pd

from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent.parent

TEMPLATE_DIR = ROOT / "templates"

RESULTS = ROOT / "results"

REPORTS = RESULTS / "reports"

CSV = RESULTS / "csv"

FIGURES = RESULTS / "figures"

# ---------------------------------------------------------
# Load summary
# ---------------------------------------------------------

summary_file = REPORTS / "summary.json"

if summary_file.exists():

    with open(summary_file) as f:

        summary = json.load(f)

else:

    summary = {

        "last_updated":"N/A",

        "total_simulations":0,

        "figures":0,

        "csv":0,

    }

# ---------------------------------------------------------
# Device Parameters
# ---------------------------------------------------------

device_csv = CSV / "device_parameters.csv"

if device_csv.exists():

    parameters = pd.read_csv(device_csv).to_dict("records")

else:

    parameters = []

# ---------------------------------------------------------
# Figure Gallery
# ---------------------------------------------------------

figure_extensions = {

    ".png",

    ".jpg",

    ".jpeg",

    ".svg",

}

figures = []

for file in sorted(FIGURES.iterdir()):

    if file.suffix.lower() in figure_extensions:

        figures.append({

            "title":file.stem.replace("_"," ").title(),

            "path":str(file.relative_to(ROOT))

        })

# ---------------------------------------------------------
# CSV Files
# ---------------------------------------------------------

csv_files = [

    file.name

    for file in sorted(CSV.glob("*.csv"))

]

# ---------------------------------------------------------
# Simulations
# ---------------------------------------------------------

simulations = [

    file.stem

    for file in sorted(CSV.glob("*.csv"))

]

# ---------------------------------------------------------
# Repository Tree
# ---------------------------------------------------------

tree = """
src/
scripts/
results/
docs/
tests/
"""

# ---------------------------------------------------------
# Render Template
# ---------------------------------------------------------

env = Environment(

    loader=FileSystemLoader(TEMPLATE_DIR)

)

template = env.get_template("README_template.md")

output = template.render(

    last_updated=summary["last_updated"],

    total_simulations=summary["total_simulations"],

    figures=summary["figures"],

    csv=summary["csv"],

    parameters=parameters,

    figures_list=figures,

    csv_files=csv_files,

    simulations=simulations,

    tree=tree,

)

with open(ROOT / "README.md","w",encoding="utf-8") as f:

    f.write(output)

print("README updated successfully.")