---
layout: single
title: "Climate Data"
author_profile: false
permalink: /work/climate/
classes: wide climate-page
---

The following plot updates daily with the previous day's high temperature: 
{% assign msp = site.data.msp_tmax %}
<figure class="climate-figure">
  <img src="{{ '/assets/images/msp-tmax.webp' | relative_url }}" alt="Daily high temperature at Minneapolis–St. Paul for each year since {{ msp.first_year }}, in degrees Fahrenheit. Each thin line is one year, colored from dark blue for early years to yellow for recent years. A gray line shows the {{ msp.normal }} normal, and a thick white line shows {{ msp.last_date | date: '%Y' }} through {{ msp.last_date | date: '%B %-d' }}." width="1366" height="768">
  <figcaption>
    Data: NWS Minneapolis–St. Paul threaded record through <a href="https://www.rcc-acis.org/">RCC-ACIS</a> ({{ msp.station }}), {{ msp.first_year }} to {{ msp.last_date | date: '%B %-d, %Y' }}.
  </figcaption>
</figure>

## Minnesota's next 30 years

I work with climate and atmospheric scientists to help folks in CA understand the impacts climate change will have on their communities. Some work on this has been done in MN, but not to the degree I am satisfied with. So here's MN's climate story for the next 30 years, as told from the view of the [Sup3rCC dataset](https://www.nlr.gov/analysis/sup3r). These data for the following plots were pulled, formatted, and manipulated using the open source software `climakitae` for which I am the lead maintainer.

Every map below compares the same two periods: a modeled 2000-2014 and a modeled 2030-2059 under [SSP2-4.5, a middle-of-the-road emissions pathway](https://climatedata.ca/resource/understanding-shared-socio-economic-pathways-ssps/). The "change" signal you'll see in this article is should be read as relative to the early 2000s, not to today.

### A different kind of Minnesota winter

Let's start with a metric that many of us have already noticed changes in. Between 2000 and 2014 the models give the average Minnesota winter about 24 days with a high above freezing. In 2030-2059 that becomes about 36 days, a gain of 12 thaw days per winter (5.8 to 14.1 depending on the model). The southeast gains the most, up to 15 or so, and the Arrowhead gains the least. But having grown up near Duluth, I see the changes &mdash; snow came earlier, and piled up higher when I was a kid.

{% include mn-climate-figure.html src="winter-thaw-days.webp" alt="Three maps of Minnesota showing winter days above freezing: historical 2000-2014, future 2030-2059, and the change. The future map is redder everywhere, and the change map shows the largest gains in the southeast." caption="Winter days above freezing: December, January, and February days with a daily high above 32 °F (0 °C). This is a snowmelt-opportunity proxy, not observed snow loss." %}

That said, a thaw day is an opportunity for melting, not a measurement of snow on the ground. Whether a February thaw takes the snowpack with it depends on how deep the snow was and how long the warm spell lasts.

Thankfully(?), our cold winters won't be going away any time soon. About 15% of the future model winters still have fewer thaw days than the 2000-2014 average, and the coldest future winter in the set (an average of about 7 °F, or -13.7 °C) is as cold as the coldest historical one. Take a look at the following plot (each map is a decade) and you can see how the shift in the number of windter days above builds through 2059.

{% include mn-climate-figure.html src="winter-thaw-days-decades.webp" alt="Three maps of the change in winter days above freezing for 2030-2039, 2040-2049, and 2050-2059. The change grows from about 5 days in the 2030s to more than 15 days in parts of southern Minnesota in the 2050s." caption="Winter days above freezing by decade, as the median paired change from 2000-2014. Each decade includes natural variability." %}

### What the maps compare

Before we get too far in, let's talk about the data for a minute. Sup3rCC is a downscaled climate dataset from the National Laboratory of the Rockies. It takes global climate model output and uses machine learning to produce hourly data on a grid of roughly 4 km. The archive ends in 2059, which is why the future window stops there.

Most of the figures in this article have three panels and come in two flavors.  

- The first type of plot is historical - future - change. What's in the name is what you get. The first map (historical) and the second map (future) show the median across models for each period. The third is the median of each model's own future-minus-historical change. This is an important distinction because it means the third panel won't always equal the second panel minus the first; again, I'm subtracting historical from future for each model, then taking the median. 
- The second type of plot is decadal. Each map in the plot shows the median of the models across a given decade. These ones are useful just to see how the changes will evolve over time. Notice that they may not be uniformly "number go up". Sometimes they may go up, and then come down again a bit. The Earth's atmosphere is a highly complex system, do not assume "linear" behavior over a give timescale. However, you'll still be able to see the trends. 


Just a quick note on the number of models per metric. Temperature and humidity metrics use five models. Precipitation metrics use three, because two models have a leap-year problem in their precipitation records that I didn't want to paper over, so I just dropped those ones. Three is enough for the purposes of this article.

So let's jump in now with a classic: temperature. Statewide, the average temperature goes from 42.9 °F (6.1 °C) to 46.5 °F (8.0 °C), a warming of about 3.4 °F (1.9 °C). The five models range from +3.0 to +4.1 °F (+1.6 to +2.3 °C). Each model is a little bit different and uses slightly different mechanisms to give us a little bit of buffer room. But I don't want you to think I'm hiding anything with the median or an average somewhere. "Ah, but Neil: what if there's just one simulation that says it's going to get super hot and the rest say it'll get colder?". Great question. 

{% include mn-climate-figure.html src="temperature.webp" alt="Three maps of Minnesota mean annual temperature for 2000-2014, 2030-2059, and the change. The whole state warms by roughly 2.9 to 4.0 °F (1.6 to 2.2 °C)." caption="Mean temperature: the mean of all hourly temperatures." %}

Now, I don't want you to think I'm hiding anything with the median or an average somewhere. "Ah, but Neil: what if there's just one simulation that says it's going to get super hot and the rest say it'll get colder?". Great question. Here's how the models agree:

{% include mn-climate-figure.html src="model-agreement.webp" width="1600" height="1477" alt="A grid of Minnesota maps showing how many models agree on the sign of change for several metrics. Temperature metrics show full agreement statewide. Precipitation metrics show mostly two of three models agreeing." caption="Model agreement: the number of models with the same sign of change in each grid cell." %}

Please keep this one in your head for the rest of the article. All five models agree on the direction of every temperature-based change, everywhere in the state. Okay, back to the interesting stuff. 

### Winter changes before winter disappears

Winter warms faster than the rest of the year. Statewide winter temperature goes up 4.7 °F (2.6 °C), against 3.1 °F (1.7 °C) for summer. And it's the coldest stretches change the most.

{% include mn-climate-figure.html src="winter-temperature.webp" alt="Three maps of Minnesota winter mean temperature for 2000-2014, 2030-2059, and the change. All of the state warms." caption="Winter temperature: mean daily temperature in January, February, and December of each calendar year." %}

The number of days where the temp stays below freezing all day drops from about 86 to 69 a year, and extra cold days (below -4 °F (-20 °C)) drop from about 23 to 15. 

{% include mn-climate-figure.html src="ice-days.webp" alt="Three maps of Minnesota days entirely below freezing, showing a statewide decrease of roughly 13 to 21 days per year." caption="Ice days: days with a maximum below 32 °F (0 °C)." %}

Freezing degree days, a running total of how far and how long the daily mean sits below freezing, fall by about 530 °F·days (290 °C·days), roughly a quarter of the historical total. This kind of metric is often used in the energy industry as a proxy for the amount of demand for heating, though in CA it's usually measured in Cooling Degree Days and used as a proxy for energy demand from folks needing to run their AC. In Minnesota, this metrics matters for anything that depends on deep cold, like extra energy to heat your home, or things like the thickness of the ice on the lakes and the depth of frost in the ground.

{% include mn-climate-figure.html src="freezing-degree-days.webp" alt="Three maps of Minnesota freezing degree days, showing large decreases everywhere and the largest decreases in the northwest." caption="Freezing degree days: the annual sum of how far the daily mean falls below 32 °F (0 °C)." %}

The coldest night of the year will likely warm by about 5.5 °F (3.1 °C), from -24 °F (-31 °C) to -19 °F (-28 °C) statewide. That's still pretty cold, so don't throw away the neck gators just yet. Minnesota will keep getting polar air outbreaks; they just get a little less extreme and a little less frequent.

{% include mn-climate-figure.html src="coldest-night.webp" alt="Three maps of the annual coldest night in Minnesota. The north stays below -22 °F (-30 °C) historically and warms by about 5.5 °F (3 °C)." caption="Annual coldest night: the minimum daily low of each year. This is useful for plant hardiness, but it is not a full hardiness-zone assignment." %}

### Snow depends on more than warmth

Earlier we talked about thaw days, but more thaw days is only half of the snow equation. The other half is whether winter precipitation falls as snow in the first place. The Sup3rCC data can't tell rain from snow directly, so I used a proxy: the share of annual precipitation that falls on days with a mean temperature below freezing.

{% include mn-climate-figure.html src="cold-precipitation-fraction.webp" alt="Three maps of the share of precipitation that falls on cold days. The share decreases across the state by about 2 to 4 percentage points." caption="Cold-day precipitation share: the percentage of annual precipitation on days with a mean below 32 °F (0 °C). This is a snow-related proxy, not a snowfall prediction." %}

The color palette on this one is a little rough, but the share of precip on days below freezing drops from 9.6% to 7.3% statewide, so even less snow that we're getting now. All three precipitation models agree on the direction across southern Minnesota and two of three agree in the north &mdash; lake effect is tricky. However, the total amount of winter precipitation is much less certain. The median change is a small decrease (about 0.16 inches, or 4 mm), but the models range from -0.6 inches (-15 mm) to +0.5 inches (+13 mm), and no grid cell has all three models agreeing on direction.

{% include mn-climate-figure.html src="winter-precipitation.webp" alt="Three maps of Minnesota winter precipitation. The change panel is mostly light blue, with the strongest decrease in the southeast." caption="Winter precipitation: total December, January, and February precipitation, without a split between rain and snow. Models disagree on the direction of change." %}

I'm not going to turn any of this into lost ski days or inches of snowfall. If you ski or ice fish, the direction is clear: there will be more winter days warm enough to melt snow and a smaller share of the year's precipitation will arrive when it's cold enough to fall as snow. Whether a given trail or lake has a shorter season needs snowpack and lake-ice models, and Sup3rCC doesn't have that. But hopefully these maps can guide you on which questions to ask of those models (wherever they are).

### More growing warmth, more crop heat

Okay, enough about winter. Let's pivot to road construction season, a.k.a. the season for fresh corn, a.k.a summer. Farmers will likely get two simultaneous changes. The growing season will get longer and warmer, and the hottest stretches will get hotter.

{% include mn-climate-figure.html src="corn-gdd.webp" alt="Three maps of Minnesota corn growing degree days from April to October. All of the state increases, with the largest values in the southwest." caption="Corn growing degree days: the April-October sum using the base 50 °F (10 °C), cap 86 °F (30 °C) convention." %}

Corn growing degree days go from about 2,600 to 3,050 °F·days (1,445 to 1,695 °C·days), an increase of 420 °F·days (234 °C·days). If you're unfamiliar with growing degree days: each crop has an ideal temperature range for growing, and you can measure the total amount of growing you'll get for a given crop using degree days the same way we calculated it for Freezing Degree Days earlier. It's pretty common practice for predicting the growing season or changes to growing seasons and for corn it's usually in the range of 50°F to 84°F, or so. On the flip side, the southwest (already the warmest part of the stat) also picks up the most crop heat stress.

{% include mn-climate-figure.html src="killing-degree-days.webp" alt="Three maps of crop heat above 84 °F (29 °C) from April to October. Historical values are small. The future increase is largest in the southwest, up to about 54 °F·days (30 °C·days)." caption="Crop heat above 84 °F (29 °C): the April-October sum of hourly temperature above 84 °F (29 °C). The map uses °C·days. Some crop studies call this killing degree days. It is not a yield or crop mortality prediction." %}

Just as you can measure growing degree days for corn (MN's most common crop), you can also measure the number of not-ideal-growing days, which is called "killing degree days". The name comes from the crop research industry, and it sounds only marginally worse than it is. It counts how much time is spent above 84 °F (29 °C), the temperature above which corn and soybean yields start to fall in published studies. It doesn't actually count dead plants. Statewide this metric triples, from about 15 to 45 °F·days (8 to 25 °C·days), and the model range from +10 to +64 °F·days (+6 to +36 °C·days). Corn's sensitivity depends on timing (heat during pollination is the worst case) and on soil moisture, so putting actual yield numbers on it is hard, but not impossible. 

{% include mn-climate-figure.html src="frost-free-span.webp" alt="Three maps of the Minnesota frost-free span. The span increases by about 15 to 25 days across the state." caption="Frost-free span: the days between the last frost in January-July and the first frost in August-December. This is a timing indicator, not a guarantee of crop suitability." %}

Frost? Also bad for corn and soy. The frost-free span grows by about 19 days, and the last spring frost moves about 11 days earlier and the first fall frost about 8 days later. So the growing season in MN is actually getting longer (no surprise), and we'll probably see an uptick in the amount of corn and soy MN can produce. 

{% include mn-climate-figure.html src="late-spring-frost.webp" alt="Three maps of May-June frost days. Historical values are about 1 to 4 days in the north. The future values are mostly near zero." caption="Late spring frost: days in May and June with a low below 32 °F (0 °C)." %}

Late spring frosts will become rare: May-June frost days go from about 1.1 a year to 0.3 statewide. Rare is not zero, and an earlier start makes a late frost more damaging when it does come, because more plants have already broken bud. This one is also pretty important for bug control. A late hard frost can help keep the mosquito and tick populations down, and with fewer of those happening the mosquitos and ticks will continue to get worse. Terrible news, honestly. 

### Heat reaches homes as well as fields

Days above 90 °F (32.2 °C) roughly triple, from about 4.5 to 14 a year statewide.

{% include mn-climate-figure.html src="hot-days-90f.webp" alt="Three maps of Minnesota days above 90 °F (32.2 °C). The southwest increases the most, to about 25 to 30 days per year." caption="Days above 90 °F (32.2 °C): days with a daily maximum above that threshold." %}

But hot days can be escaped to some degree (pun intended). It's the hot nights that matter more for health and grid stress. Nights that stay above 70 °F (21.1 °C) go from about 6 to 16 a year. A hot night means less opportunity for people and infrastructure to cool off after a hot day. Folks with AC run it all night, and folks without it are hit the hardest.

{% include mn-climate-figure.html src="warm-nights-70f.webp" alt="Three maps of Minnesota nights above 70 °F (21.1 °C). The south increases most, and a dark spot appears over the Twin Cities in the future and change maps." caption="Nights above 70 °F (21.1 °C): days with a daily minimum above that threshold." %}

The dark spot you see in the plots above is Mille Lacs. Sup3rCC learns fine-scale patterns from high-resolution historical data, and heating a massive body of water like Mille Lacs is like powering a heat battery. Water absorbs all that energy and then slowly dissipates it back into the air at night keeping air temps significantly higher for longer. 

Degree days are the standard way to estimate heating and cooling demand. Heating degree days, days where folks likely need to run heat in their homes/businesses, drop by about 980 (12%). Cooling degree days, days where folks likely need to run the AC in their homes/businesses, rise by about 300, a 55% increase on a much smaller base. In degree-day terms Minnesota still needs much more heating than cooling. But more homes will want air conditioning, and summer peak demand on the grid will go up. 

{% include mn-climate-figure.html src="heating-degree-days.webp" alt="Three maps of Minnesota heating degree days. The state decreases by about 750 to 1,000 °F·days (420 to 560 °C·days)." caption="Heating degree days: the annual sum of how far the daily average falls below 65 °F (18.3 °C), using the NWS convention." %}

{% include mn-climate-figure.html src="cooling-degree-days.webp" alt="Three maps of Minnesota cooling degree days. The state increases by about 200 to 450 °F·days (110 to 250 °C·days), with the largest increase in the southwest." caption="Cooling degree days: the annual sum of how far the daily average rises above 65 °F (18.3 °C), using the NWS convention." %}

### Wetter years can still have dry summers

Okay, time to talk rain. Precipitation is a tricky thing to cover with public outreach around climate science because the biggest climate change signal in precipitation is its _variability_. Instead of seeing uniformly more or less precipication, what we often see is that the distribution splits itself, but the total rainfall tends to stay approximately the same. Days where it rains just a little bit tend to down down, so you end up with more dry spells. And days where it rains _a lot_ tend to go up, so you see more deluge rain. This has all kinds of impacts from increase flash flooding, and flooding in general, to more stress on crops and infrastructure. 

Looking at the numbers for MN, annual precipitation barely moves in the median (+0.55 inches on a base of 30.5 inches, or +14 mm on 775 mm), and the three models span -1.5 to +0.75 inches (-37 to +19 mm). Less than 7% of the state has all three models agreeing on the direction. So as I mentioned above, the variability is a lot larger in the future scenario, and the variability itself is the climate change signal. 

{% include mn-climate-figure.html src="spring-precipitation.webp" alt="Three maps of Minnesota spring precipitation. The change map is mixed, with increases in the south and northwest." caption="Spring precipitation: total March-May precipitation. Models disagree on the direction of change." %}

Spring is the same: the median change is close to zero, but the seasonal split is more consistent. All three models predict drier summers statewide (a median of -0.67 inches, or -17 mm), and fall will get a bit wetter.

The clearest moisture signal comes from combining rain with heat. Summer climate water balance is summer precipitation minus how much water a warmer atmosphere could pull out of soils and plants. It drops by about 1.5 inches (38 mm), from -3.0 inches (-76 mm) to -4.3 inches (-108 mm), with every model drying (-1.0 to -2.0 inches, or -26 to -52 mm) and 90% of the state in full agreement. 

{% include mn-climate-figure.html src="summer-water-balance.webp" alt="Three maps of Minnesota summer climate water balance. The change is negative across the state, with the largest decrease in the southeast." caption="Summer climate water balance: June-August precipitation minus Hargreaves-Samani reference evapotranspiration. This is a climate stress indicator, not runoff or soil moisture." %}

The length of the longest dry spell is mixed, with a small median decrease (-1.7 days) and weak agreement. Summer dry days, on the other hand, increase by 2 to 3 per summer, and nearly the whole state agrees on that.

{% include mn-climate-figure.html src="dry-spell.webp" alt="Three maps of the longest dry spell in Minnesota. The change map is mixed, mostly between zero and a few days shorter." caption="Longest dry spell: the longest run of days with less than 0.04 inches (1 mm) of precipitation in each calendar year." %}

Like I mentioned earlier, I expected heavy rain days to go up, but the models don't really support that here. Days with at least 1 inch (25 mm) stay near 5 a year, the models split on the direction (-0.8 to +0.7), and almost no part of the state has all three agreeing. I'm keeping the figure because it is a useful negative result, not because it shows a trend.

{% include mn-climate-figure.html src="heavy-rain-days.webp" alt="Three maps of Minnesota days with at least 1 inch (25 mm) of precipitation. The change map is a mix of small increases and decreases." caption="Heavy rain days: days with at least 1 inch (25 mm) of total precipitation. Models disagree on the direction of change." %}

### Minnesota's habitats under new pressure

Minnesota has a nice and diverse set of biomes: boreal and northern hardwood forest in the northeast, prairie in the southwest, and the transition between them runs diagonally across the state. This figure combines four changes that oriented on some patterns along that divide.

{% include mn-climate-figure.html src="habitat-pressure.webp" height="560" alt="Four maps of Minnesota changes in growing degree days base 41 °F (5 °C), July temperature, summer climate water balance, and days with high vapor pressure deficit." caption="Habitat pressure: changes in thermal accumulation, July temperature, summer water balance, and drying demand. These are climate indicators, not predicted biome boundaries." %}

On the thermal side, growing degree days (base 41 °F, or 5 °C) rise by about 620 °F·days (340 °C·days) and July warms by 3.9 °F (2.2 °C). On the moisture side, the summer water balance falls as discussed above and vapor pressure deficit, a measure of how hard the air pulls water out of leaves, goes up by 0.13 kPa. Days with high drying demand nearly triple, from about 3.5 to 9.4 between April and October.

Put together, northern Minnesota gets more warmth and more summer drying at the same time. That is a pressure on spruce, fir, and paper birch, which already sit near the warm edge of their range. It doesn't mean those trees disappear by 2059. Established trees can persist for decades in a climate that no longer suits their seedlings, and soils, fire, insects, and deer browsing will shape what actually happens far more than any one map. 

In general, I expect more fires and that line between boreal and prarie to slowly creep north. 

### The next three decades are not a smooth ramp

A 30-year average hides a lot of weather. The decade maps show the warming growing from about +2.7 °F (+1.5 °C) in the 2030s to more than +3.6 °F (+2 °C) in the 2050s.

{% include mn-climate-figure.html src="temperature-decades.webp" alt="Three maps of the change in Minnesota mean temperature for 2030-2039, 2040-2049, and 2050-2059. The change increases from about 2.7 °F (1.5 °C) to more than 3.6 °F (2 °C)." caption="Mean temperature change by decade, relative to 2000-2014." %}

Individual years jump around far more than the decade averages suggest. In the panel below, each line is one model and each point is one year. About 5% of the future model years are still cooler than the 2000-2014 average. Days above 90 °F (32.2 °C) range from essentially none to 57 in a single future year. Notice, like I pointed out earlier, the _variability_ in the values across the gap. Higher variability &mdash; bigger swings, harder extremes, less stability &mdash; _is a climate signal in-and-of itself_.

{% include mn-climate-figure.html src="annual-variability.webp" width="1600" height="1231" alt="Nine time series panels for Minnesota, one line per model, from 2000 to 2014 and 2030 to 2059. Temperature metrics shift up clearly. Precipitation varies widely with no clear shift." caption="Model spread and year-to-year variability: statewide annual values for each model. The gray band marks the 2015-2029 years that are not in the comparison." %}

The pattern holds for agriculture too. The corn growing degree day map by decade grows steadily, while the year-to-year swings in the panel above are as big as the whole 30-year shift. A scenario like SSP2-4.5 describes a climate, not the weather of 2047 (for example). 

{% include mn-climate-figure.html src="corn-gdd-decades.webp" alt="Three maps of the change in Minnesota corn growing degree days for 2030-2039, 2040-2049, and 2050-2059. The change increases with each decade." caption="Corn growing degree day change by decade, relative to 2000-2014." %}

### Ask the maps a specific question

These maps are most useful when you bring them a specific place and a specific decision.

- **A farm:** compare the earlier last frost with the increase in crop heat above 84 °F (29 °C). A longer season helps only if the hot weeks don't land on pollination.
- **A home:** compare the drop in heating degree days with the rise in cooling degree days and warm nights. The heating bill likely shrinks. The case for adding cooling gets stronger.
- **A forest stand:** compare the gain in growing degree days with the drop in summer water balance. More warmth with less summer water is a recipe for stress, not growth.

<details class="mn-climate-methods" markdown="1">
<summary>How these maps were made, and what they don't measure</summary>

- **Data:** Sup3rCC v0.2.2 through the Cal-Adapt: Analytics Engine catalog, retrieved and processed with <a href="https://github.com/cal-adapt/climakitae">climakitae</a>. Hourly temperature and relative humidity, daily precipitation, about 4 km resolution.
- **Models:** EC-Earth3-CC, EC-Earth3-Veg, GFDL-CM4, MPI-ESM1-2-HR, and TaiESM1 for temperature and humidity. Precipitation uses EC-Earth3-CC, EC-Earth3-Veg, and MPI-ESM1-2-HR, because the other two records are missing March 1 in leap years.
- **Periods:** 2000-2014 (15 years, shorter than a standard 30-year normal) and 2030-2059 under SSP2-4.5. The historical period is modeled climate, not the weather Minnesota actually had.
- **Days:** calculated on UTC days, not local time. Daily highs and lows come from hourly samples. Winter means January, February, and December of the same calendar year.
- **Statewide numbers:** area-weighted means over the 2024 Census Minnesota boundary, which includes some water. Ranges are the smallest and largest model changes, not confidence intervals.
- **Units:** the text gives °F and inches first, with °C and mm in parentheses. Most map colorbars use °C and mm.
- **Not measured:** snow depth, lake ice, soil moisture, runoff, flooding, crop yield, species ranges, or urban heat islands. Evaporation demand uses the uncalibrated Hargreaves-Samani method. These climate indicators extend an energy-oriented dataset, and nobody has validated them for crop or ecological decisions.

</details>
