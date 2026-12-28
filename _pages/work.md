---
layout: single
title: "Work"
author_profile: false
permalink: /work/
classes: wide
---

<h2>Projects</h2>
{% assign werk = site.data.projects | where: "id", "nasa-werk-viewer" | first %}
{% include project-feature.html project=werk %}

<div class="work-grid">
  <article class="work-card">
    <a href="https://github.com/cal-adapt/climakitae">
      <span class="eyebrow">Python toolkit</span>
      <h3>climakitae</h3>
      <p>Retrieve, visualize, and analyze climate data from the Cal-Adapt Analytics Engine.</p>
    </a>
  </article>
  <article class="work-card">
    <a href="https://neilschroeder.github.io/tango/">
      <span class="eyebrow">Puzzle game</span>
      <h3>Tango</h3>
      <p>Play a browser version of the logic puzzle. Fill the grid with suns and moons using the clues.</p>
    </a>
  </article>
</div>

<h2>Selected Publications</h2>
<div class="writing-list publication-list">
  <article class="writing-list__item">
    <span class="eyebrow">2026</span>
    <div>
      <h3><a href="https://doi.org/10.1016/j.physletb.2026.141105">A measurement of the Higgs boson mass in the diphoton decay channel in proton-proton collisions at <math aria-label="square root of s"><msqrt><mi>s</mi></msqrt></math> = 13&nbsp;TeV</a></h3>
      <small>CMS Collaboration &middot; Physics Letters B</small>
    </div>
  </article>
  <article class="writing-list__item">
    <span class="eyebrow">2021</span>
    <div>
      <h3><a href="https://doi.org/10.1088/1748-0221/16/05/P05014">Electron and photon reconstruction and identification with the CMS experiment at the CERN LHC</a></h3>
      <small>CMS Collaboration &middot; Journal of Instrumentation</small>
    </div>
  </article>
  <article class="writing-list__item">
    <span class="eyebrow">2020</span>
    <div>
      <h3><a href="https://doi.org/10.1016/j.physletb.2020.135425">A measurement of the Higgs boson mass in the diphoton decay channel</a></h3>
      <small>CMS Collaboration &middot; Physics Letters B</small>
    </div>
  </article>
</div>

<footer class="projects-profile">
  <a href="https://algora.io/profile/neilSchroeder">
    <img src="{{ '/assets/images/algora-profile.png' | relative_url }}" alt="View Neil Schroeder’s Algora profile" width="1200" height="630" loading="lazy">
  </a>
</footer>
