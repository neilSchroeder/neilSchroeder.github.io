---
layout: single
title: "Climate Data"
author_profile: false
permalink: /work/climate/
classes: wide climate-page
---

{% assign msp = site.data.msp_tmax %}
<figure class="climate-figure">
  <img src="{{ '/assets/images/msp-tmax.webp' | relative_url }}" alt="Daily high temperature at Minneapolis–St. Paul for each year since {{ msp.first_year }}, in degrees Fahrenheit. Each thin line is one year, colored from dark blue for early years to yellow for recent years. A gray line shows the {{ msp.normal }} normal, and a thick white line shows {{ msp.last_date | date: '%Y' }} through {{ msp.last_date | date: '%B %-d' }}." width="1366" height="768">
  <figcaption>
    Data: NWS Minneapolis–St. Paul threaded record through <a href="https://www.rcc-acis.org/">RCC-ACIS</a> ({{ msp.station }}), {{ msp.first_year }} to {{ msp.last_date | date: '%B %-d, %Y' }}.
  </figcaption>
</figure>
