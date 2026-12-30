# Writes research/cocities.qmd: organisations, role and method overview.
page='''---
title: "CO-CITIES: Interurban Synergies Between Existing And New Egyptian Cities"
---

[← Research Experience](../index.qmd#research){.back}

# CO-CITIES: Interurban Synergies Between Existing And New Egyptian Cities

```{=html}
<p class="orgs"><span><b>UNDP</b> United Nations Development Programme</span><span><b>GOPP</b> General Organization for Physical Planning, Egypt</span></p>
```

::: meta
A project of UNDP and GOPP. Implementing partner team · Aug 2025 – Jul 2026
:::

[Role, Methods And Tools:]{.lbl} developer of a land-use efficiency toolbox built on the thesis method and author of the technical reports; land-use efficiency evaluation and vacant-land analysis for three demonstration cities; ArcGIS Pro geoprocessing and custom script tools.

## Method Overview

The toolbox runs inside ArcGIS Pro in four steps.

```{=html}
<div class="flow strip">
  <div class="fcol"><div class="fbox"><b>City Overview</b>Land-use areas and ratios summarised from the city's geodatabase.</div></div>
  <div class="fcol"><div class="fbox"><b>Coverage And Proximity</b>How well residential areas are served by, and how close they are to, each type of amenity.</div></div>
  <div class="fcol"><div class="fbox"><b>Parcel Criteria</b>Each vacant parcel described by its own properties and by its proximity to roads, transport and services.</div></div>
  <div class="fcol"><div class="fbox"><b>Multi-Criteria Scoring</b>The criteria are weighted into one score that ranks vacant land for development.</div></div>
</div>
```

## Relation To The Thesis

The [MSc thesis](thesis.qmd) showed that planning standards can be turned into measures and computed on real city data. This project carries that step into practice: the measures run inside the software a planning agency already uses.
'''
open("research/cocities.qmd","w").write(page); print("cocities page written", len(page))
