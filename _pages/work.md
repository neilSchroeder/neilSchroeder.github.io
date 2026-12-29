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

<h2>Experience</h2>
<div class="writing-list experience-list">
  <article class="writing-list__item">
    <span class="eyebrow">Mar 2025 &ndash; Present</span>
    <div>
      <h3>Senior Python Developer</h3>
      <p>Eagle Rock Analytics</p>
    </div>
  </article>
  <article class="writing-list__item">
    <span class="eyebrow">Jul 2024 &ndash; Mar 2025</span>
    <div>
      <h3>Machine Learning Consultant</h3>
      <p>iSEEK</p>
    </div>
  </article>
  <article class="writing-list__item">
    <span class="eyebrow">Sep 2024 &ndash; Feb 2025</span>
    <div>
      <h3>Senior Data Scientist</h3>
      <p>Huntington National Bank</p>
    </div>
  </article>
</div>

<h2>Education</h2>
<div class="writing-list experience-list">
  <article class="writing-list__item">
    <span class="eyebrow">2017 &ndash; 2024</span>
    <div>
      <h3>Doctor of Philosophy</h3>
      <p>University of Minnesota Twin Cities</p>
    </div>
  </article>
  <article class="writing-list__item">
    <span class="eyebrow">2014 &ndash; 2017</span>
    <div>
      <h3>Bachelor's degree</h3>
      <p>University of Minnesota</p>
    </div>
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
