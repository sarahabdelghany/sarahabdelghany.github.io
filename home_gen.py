# Builds index.qmd: hero, the research profile drawn as paths that join, and the research list.
import json
from profile_fig import FIG, NOTES, SCRIPT

def item(href, title, date, desc):
    return f'<article class="item"><div class="head"><p class="title"><a href="{href}">{title}</a></p><span class="date">{date}</span></div><p class="desc">{desc}</p></article>'
ITEMS=''.join([
 item("research/thesis.html","MSc Thesis: Adopting Land-use Optimisation Models to achieve Spatial Sustainability","2021 – 2024","A decision-support model that writes planning standards as constraints and searches real city maps for better land-use plans. Alexandria University. <a href=\"research/thesis.html#optimised-plans-brownfield-case-study\">Explore the plans</a>"),
 item("research/cocities.html","CO-CITIES: Interurban Synergies Between Existing And New Egyptian Cities","Aug 2025 – Jul 2026","Part of the thesis method rebuilt as a land-use efficiency toolbox in ArcGIS Pro and applied to three cities. UNDP and the General Organization for Physical Planning."),
 item("research/bayesian.html","Bayesian Spatial Modelling Of Urban Systems","Aug – Dec 2026",'Three self-designed studies: nocturnal urban heat in Zurich, land use and street violence in Chicago, job accessibility and commuting in Chicago. KAUST. <a href="research/bayesian.html#dashboard">Interactive dashboard</a> · <a href="https://github.com/sarahabdelghany/bayesian-spatial-models">Code</a>'),
 item("research/heritage.html","Adopting GIS to Enhance Alexandrian Urban Cultural Heritage: The Case of Alexandria, Egypt","2025",'Walking catchments and shortest walking-time routes between heritage sites and transit stops, with a walkability index from field audits. Alexandria University, UC-URBAN LAB. <a href="https://doi.org/10.25034/ijcua.2025.v9n1-12">Article</a>'),
 item("research/bus.html","Urban Planning Researcher (Part-Time), Cortex Innovations","Feb 2023 – present","Bus network optimisation for the KAUST campus: network efficiency metrics, stop siting and vehicle routing with GIS solvers."),
])
home=f'''---
title: "Sarah Mika'il Abdelghany"
pagetitle: "Sarah Mika'il Abdelghany"
---

```{{=html}}
<section class="hero">
  <img src="assets/portrait.jpg" alt="Sarah Mika'il Abdelghany" width="640" height="800">
  <div>
    <h1>Sarah Mika'il Abdelghany</h1>
    <p class="post">PhD Student, Environmental Science And Engineering, King Abdullah University of Science and Technology (KAUST)</p>
    <p class="post">Assistant Lecturer, Alexandria University, Faculty of Engineering</p>
    <p class="lead">Urban planner and geospatial researcher in land-use and transport planning, developing decision-support models that bring computational methods into standard planning practice.</p>
    <ul class="links">
      <li><a href="mailto:sarah.abdelghany@kaust.edu.sa">Email</a></li>
      <li><a href="https://scholar.google.com/citations?hl=en&user=HlzPQDEAAAAJ">Google Scholar</a></li>
      <li><a href="https://orcid.org/0000-0003-1304-6860">ORCID</a></li>
      <li><a href="https://www.linkedin.com/in/sarah-mika-il-abdelghany-82b780157/">LinkedIn</a></li>
      <li><a href="https://github.com/sarahabdelghany">GitHub</a></li>
    </ul>
  </div>
</section>

<section class="journey" aria-labelledby="research-profile">
  <h2 id="research-profile">Research Profile</h2>
  <div class="pf-wrap"><div class="pf-in"><div class="pf-stage">{FIG}{NOTES}</div></div></div>
</section>

<section aria-labelledby="research">
  <h2 id="research">Research Experience</h2>
  <div class="work-list">{ITEMS}</div>
</section>

{SCRIPT}
```
'''
open("index.qmd","w").write(home); print("index.qmd written")
