# Scrape current cloudbank project categories and abstracts

## Usage

Download public JSON metadata per cloudbank project category and funding tier into separate jsons in the data/ directory:

```
pixi run get-metadata
```

A few visualizations in explore-projects.ipynb

## ACCESS Search

Geographic map of awardee locations:
https://allocations.access-ci.org/geo#3.4/38.88/-111.01


### Programmatic search:

Just a paginated dump of all projects!
https://allocations.access-ci.org/current-projects

Goal: Parse public metadata for:

1. Resource = "CloudBank Research" or "CloudBank Classroom"
2. Project Type = "Explore", "Discover", "Accelerate", "Maximize"

NOTE: CloudBank Classroom only has 'Explore' level awards

Dump each into a separate JSON:
data/
cloudbank-research-explore.json
cloudbank-research-discover.json
cloudbank-research-accelerate.json
cloudbank-research-maximize.json

cloudbank-classroom-explore.json
