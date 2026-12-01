# Session 1: From Weather Data to Meaningful Visuals

**Taglish speaker script** aligned to the locked Session 1 notebook and updated deck, counting the cover as slide 1. Narration and code cues require scientific review and rehearsal. Practical demonstrations depend on approved, validated data and notebooks; do not treat the exploratory isohyetal pilot as a verified result. Recorded timing is provisional.

## Slide 1: Cover

Magandang araw! Sa unang session, gagamit tayo ng Python para gawing malinaw na visualizations ang meteorological observations. Magsisimula tayo sa tanong, saka pipili ng chart na makakatulong sa pagsagot. I-scan ang QR code para buksan ang Session 1 Colab notebook at gumawa ng sarili ninyong copy.

## Slide 2: Why visualize weather data?

Sa mga nakaraang araw, nagtrabaho na tayo sa data gamit ang Python. Ngayon, tanungin natin: kapag nasa table na ang ating weather observations, bakit kailangan pa natin ng chart?

Isipin natin ang temperature observations ng isang station sa loob ng isang araw. Sa table, madali nating mahahanap ang eksaktong temperature sa isang partikular na oras. Pero kung gusto nating makita kung paano ito nagbago sa buong araw, kailangan nating basahin at ikumpara ang maraming values.

Kapag inilagay natin ang parehong observations sa isang line chart, mas madali nating makikita kung kailan tumaas o bumaba ang temperatura, at kung may pagbabago na kailangan nating suriin.

Parehong mahalaga ang table at chart. Ginagamit natin ang table para makita ang detalye, at ang visualization para mas madaling makita at maipaliwanag ang pattern.

Sa session na ito, gagamit tayo ng Python para gumawa ng charts na tumutulong sumagot sa mga tanong natin tungkol sa weather observations.

## Slide 3: Learning outcomes

Pagkatapos ng session na ito, makakapili kayo ng angkop na chart, makakagawa ng line, bar, at scatter plots, at makakapagbuo ng multi-panel station figure.

## Slide 4: Session 1 pacing

May recorded explanations at demonstrations tayo, at may hiwalay na oras para kayo mismo ang gumawa. I-pause ang video sa practice prompts. Ang timing na nakalagay ay proposal pa at ibe-verify natin sa rehearsal.

## Slide 5: PAGASA data and Python in practice

Bago tayo magsimula sa code, tingnan natin ang ilang halimbawa ng maaaring gawin gamit ang PAGASA data at Python. Sa kaliwa, ikinukumpara ang GSMaP gridded rainfall at SYNOP at AWS observations. Sa gitna, makikita ang monthly climate normals ng Science Garden: maximum at minimum temperature, rainfall amount, at rainy days. Sa kanan naman ang isohyetal rainfall analysis gamit ang mga available na station observations. Magkakaiba ang data at tanong na sinasagot ng bawat visualization. Ang climate data source ay ang Climate and Data Section ng Climatology and Agrometeorology Division ng PAGASA.

## Slide 6: Establishing the Data - from an API call to a Working Table

Para sa Colab, ilo-load natin mula sa Google Drive ang nakahandang all-station Sycoder JSON para sa rolling 24-hour window na nagtatapos sa 10 November 2025 00 UTC. Gagawin ng parser ang response bilang Pandas table. Ang nasa slide ay excerpts; sundan ang buong cells sa notebook. Optional ang direct API request at kailangan nito ng runtime na may access sa internal Sycoder server. Ang Google-hosted Colab ay hindi karaniwang may access doon.

## Slide 7: Perform Data Cleaning - Time and missing observations

Gagamitin natin dito ang parehong data-cleaning concepts na natalakay ninyo sa ibang lessons. I-convert natin ang timestamps at numeric values sa tamang data types at panatilihing malinaw ang UTC. Huwag gawing zero ang missing observations. Suriin ang duplicate station at oras, reporting cadence, at rainfall trace bago gumawa ng charts.

## Slide 8: Choosing a chart

Para sa pagbabago sa oras, line plot. Para ikumpara ang reported maximum temperatures ng mga station, bar chart. Para sa magkaparis na pressure at wind observations, scatter plot. Ang chart guide ay may business examples; ilalapat natin ang pagpili sa meteorological observations.

## Slide 9: More ways to show weather data

Bukod sa line, bar, at scatter, may iba pang charts para sa ibang tanong. Histogram para sa distribution ng observations; map para sa lokasyon; at heatmap para sa patterns sa stations at oras. Ang pie o donut ay para sa bahagi ng isang malinaw na kabuuan. Ang bubble at radar charts ay maaaring magpakita ng karagdagang variables, pero piliin lang kapag mas madaling maintindihan ang datos. Sa activity na ito, line, bar at scatter ang pangunahing gagawin natin.

## Slide 10: Matplotlib figure and axes

Sa Matplotlib, ang figure ang buong canvas. Sa loob nito ay may Axes, kung saan makikita ang mismong plot. Ang axes at kanilang mga scale at ticks ang tumutulong sa atin na basahin ang values.

## Slide 11: A temperature time series

Tingnan natin ang temperature laban sa observation time. Ang mga numerong nasa slide ay illustrative lamang, hindi actual Sycoder observations. Sa tunay na figure, ilagay ang station, time zone, at temperature unit na degrees Celsius.

## Slide 12: Code: first line plot

Sa section 3, nire-reindex natin ang station observations sa hourly timeline para manatiling gaps ang missing values. Gumagawa ang plt.subplots ng figure at Axes, at ipinapasa sa ax.plot ang hourly timestamps at dry-bulb temperature. Bawat tatlong oras ang grid labels kahit hourly ang mga observation. Ang slide ay excerpt; kumpletong labels at formatting ang nasa notebook.

## Slide 13: Reported 24-hour rainfall

Sa section 4, ikumpara natin ang reported maximum temperatures ng Luzon stations sa report time na 9 November 2025 12 UTC. Reported maximum ito mula sa API, hindi simpleng pinakamataas na hourly reading. Kailangan pang kumpirmahin ang reporting period at local-day convention. Nagsisimula sa 15 degrees Celsius ang axis kaya truncated ang bar lengths; basahin din ang printed values.

## Slide 14: Code: daily rainfall

Pinipili natin ang pinakamataas na ranked station reports at ginagamit ang barh para sa horizontal bars. Idinadagdag ang numeric labels at binabaligtad ang order para nasa itaas ang pinakamataas. Ang 15-degree axis baseline ay nangangahulugang truncated ang bars. Kung may multiple maximum reports sa parehong station, humihinto ang notebook para ma-review muna ang reporting periods.

## Slide 15: Scatter plots

Bawat point ay pares ng mean sea level pressure at wind speed mula sa parehong station at observation time sa nationwide rolling window. Sa sample, negative ang correlation, pero exploratory ito at hindi patunay ng sanhi. Ang hangin ay tumutugon sa pressure gradients, hindi sa pressure ng isang station lamang. Paulit-ulit na observations ng isang station ay hindi independent. Ang r at R-squared ay naka-print sa notebook, sa labas ng figure; ang wind speed ay metres per second.

## Slide 16: Multiple panels

Sa guided exercise, pumili ng station gamit ang official station ID. Sa itaas ay reported minimum at maximum temperature at highest available gust sa knots. Sa ibaba ay dalawang panel: temperature line at observed rainfall reports sa three-hourly timestamps. Hindi pa verified ang accumulation duration ng rainfall, kaya huwag tawaging confirmed three-hour totals. Ang trace ay T; hiwalay ang missing, at hindi pinipili ang ambiguous multiple reports. Suriin din ang reporting times at temperature periods.

## Slide 17: Legibility and interpretation

Bago i-export, tingnan ang title, units, source, observation period, at readability. Kapag may biglang pagbabago sa linya, isipin muna kung meteorological signal iyon o posibleng gap o issue sa data.

## Slide 18: Pause and practice

I-pause muna ang video. Gamit ang shared JSON, pumili ng station at gawin ang hourly temperature line. Ihambing ang Luzon maximum reports at suriin ang pressure–wind scatter. Pagkatapos, buuin ang two-panel monitoring figure na may tatlong summary cards. Ipaliwanag ang isang pattern at isang limitasyon, kabilang ang hindi pa verified na rainfall duration.

## Slide 19: Export and review

Gamit ang savefig, maaari nating i-export ang figure bilang PNG. Buksan ang output at tingnan kung nababasa ang labels at kung walang naputol sa layout. I-review ito sa laki na makikita ng audience.

## Slide 20: Practice checkpoints

Bilang gabay, maglaan ng 15 minuto sa pag-load, pagpili ng station at temperature line; 20 minuto sa maximum-temperature comparison at axis; 15 minuto sa pressure–wind scatter; at 20 minuto sa monitoring figure. Proposed timing ito at puwedeng balikan ang demonstration kung kailangan.

## Slide 21: Session 1 recap

Sa recap: line para sa pagbabago sa oras, bars para sa paghahambing ng reported values, at scatter para sa magkaparis na observations. Mahalaga ang units, oras, reporting period at mga limitasyon sa pagbasa ng bawat chart.
