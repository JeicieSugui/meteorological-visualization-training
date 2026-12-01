# Session 3: Isohyetal rainfall visualization

**Draft Taglish speaker script** aligned to the corresponding v6 PowerPoint, counting the cover as slide 1. Narration and code cues require scientific review and rehearsal. Practical demonstrations depend on approved, validated data and notebooks; do not treat the exploratory isohyetal pilot as a verified result. Recorded timing is provisional.

## Slide 1: Cover

Sa ikatlong session, gagamit tayo ng rainfall observations mula sa significant rainfall event ng Super Typhoon Uwan noong Nobyembre 2025 para bumuo ng isohyetal visualization gamit ang RBF. Ang surface ay estimate, hindi sukat sa bawat lokasyon.

## Slide 2: Rainfall between stations

Ang tanong: ano ang maaari nating ma-estimate sa pagitan ng mga rain gauge? May observations tayo sa stations, pero wala tayong direktang measurement sa bawat lokasyon. Ang interpolated surface ay estimate na nakadepende sa input data at sa method.

## Slide 3: Learning outcomes

Pagkatapos ng session, masusuri ninyo ang comparability ng SYNOP at AWS rainfall, maipapaliwanag ang projected distances at linear RBF, at makakagawa at makakabasa ng isohyetal map nang may malinaw na limitasyon.

## Slide 4: Session 3 pacing

May recorded explanations at coding demonstration, kasunod ang independent practice. Proposed pa ang 90 at 135 minutong allocation. Naka-assume din sa kasalukuyang plan ang 2:30 hanggang 2:45 na health break.

## Slide 5: Observations and estimates

May sukat na rainfall sa station para sa isang tiyak na period. Sa ibang lokasyon, ang inilalagay ng interpolation ay estimate. Ipakita pa rin ang stations sa final map para makita kung saan nanggaling ang observations.

## Slide 6: Source data

Sa Colab, buksan ang Session 3 notebook at gumawa ng sariling copy. I-upload ang iisang instructor-provided Sycoder JSON na ginamit sa Sessions 1 at 2; babasahin ng notebook ang isohyetal section. Temporary ang upload kaya kailangang mag-upload muli kapag nag-reset ang runtime. Ang kasalukuyang candidate ay hindi pa quality-reviewed, kaya hihinto ang notebook bago ang interpolation.

## Slide 7: Comparable rainfall periods

Bago pagsamahin ang datasets, alamin ang simula at katapusan ng bawat rainfall accumulation. Ang magkaparehong petsa sa label ay hindi awtomatikong katumbas ng magkaparehong 24-hour window. I-exclude o i-flag ang hindi tugma o hindi kumpleto.

## Slide 8: AWS daily totals and completeness

Sa na-review na Sycoder implementation, ang daily total ay suma ng available three-hour slots. Posibleng may kulang na hourly reports sa isang slot. Kahit walong slots ang makita, hindi pa iyon patunay na kumpleto ang lahat ng 24 na oras.

## Slide 9: Validate hourly coverage

Balikan ang hourly records para sa napiling window. Suriin ang inaasahang timestamps, duplicates, gaps, at non-null values. Gamitin lamang bilang complete 24-hour total kapag may sapat na ebidensya ang coverage.

## Slide 10: Rainfall quality

Tatlong magkaibang sitwasyon ang zero, trace, at missing. Ang zero ay aktuwal na zero observation; ang trace ay may sariling kahulugan; at ang missing ay walang available na value. Kailangan nating idokumento ang trace policy bago mag-interpolate.

## Slide 11: Station locations and duplicates

Suriin ang coordinates at identity ng bawat station. Kung may magkalapit o magkakaparehong lokasyon, siyasatin muna ang reports at dokumentuhin ang conflict decision. Maaaring makaapekto ang duplicates sa RBF computation.

## Slide 12: Projected distances

Ang latitude at longitude ay angular coordinates. Para sa distance-based computation, itatransform natin ang station coordinates at evaluation points sa parehong angkop na projected coordinate system. Mahalaga ito dahil projection ang magtatakda ng distances na gagamitin.

## Slide 13: RBF interpolation

Ang napiling technique sa project ay linear radial basis function gamit ang SciPy Rbf. Nakadepende ang estimated surface sa station positions, rainfall values, at method settings. RBF lamang ang saklaw ng demonstration na ito.

## Slide 14: A radial basis function

Ang linear basis ay nakabatay sa distance mula sa bawat station. Pinagsasama ng fitted model ang contributions mula sa input stations. Ang linyang nasa slide ay conceptual kernel lamang, hindi rainfall map o actual observation.

## Slide 15: Code: fit the RBF

Sa code, ipinapasa natin ang projected x at y coordinates at rainfall values sa Rbf, gamit ang linear function. Pagkatapos, ine-evaluate ang fitted model sa projected grid coordinates. I-check ang resulting values at idokumento ang anumang clipping.

## Slide 16: SciPy Rbf and this lesson

Legacy class ang Rbf sa SciPy, pero ginagamit natin ito dito dahil iyon ang napiling technique mula sa reference project. May ibang interpolators na maaaring magbigay ng ibang resulta, kaya hindi natin ipagpapalagay na interchangeable ang mga ito.

## Slide 17: Project coordinates

Gamit ang transformer, iko-convert natin mula sa geographic input CRS papunta sa napiling metric CRS. Ang parehong transformer at coordinate convention ay gagamitin sa station points at sa grid. Ang target CRS ay kailangang tukuyin at i-verify sa notebook.

## Slide 18: From stations to a surface

Ang buong sequence ay: ihanda ang comparable observations, i-project ang coordinates, i-evaluate ang RBF sa grid, at ipakita ang estimate sa napiling geographic area. Sa bawat hakbang, panatilihin ang data provenance at checks.

## Slide 19: How the model treats distance

Pagkatapos ng projection, ginagamit ng RBF ang distances sa projected plane. Mahalaga ang station distribution: kapag malayo ang isang lugar sa observations, mas mahina ang batayan ng estimate doon.

## Slide 20: Prepare the evaluation grid

Gamit ang meshgrid, gagawa tayo ng grid ng geographic locations. Iko-convert ang mga ito sa parehong projected coordinates, saka ipapasa sa fitted RBF. Ang input axes at transformer dito ay kailangang naihanda na sa notebook.

## Slide 21: Mask and draw the surface

Ang land mask ay ginagamit upang limitahan ang ipinapakitang area. Gamit ang contourf at colorbar, ipinapakita natin ang estimated rainfall values. Ang mask, levels, at iba pang variables sa code ay manggagaling sa naihandang notebook.

## Slide 22: A boundary is not evidence

Mahalagang tandaan: ang geographic boundary ay nagtatakda lamang kung saan ipinapakita ang surface. Hindi ito nagdadagdag ng stations o nagpapatunay na tama ang rainfall estimate sa mga lugar na walang observation.

## Slide 23: Colors and labels

Ilagay ang rainfall unit sa millimeters, ang accumulation period, source, at paraan ng interpolation. Pumili ng malinaw na color intervals at siguraduhing nababasa ang legend sa recorded video.

## Slide 24: Before mapping a real event

Para sa real event, ihambing ang eksaktong start at end ng SYNOP at AWS accumulation periods. Suriin ang hourly coverage at source classification. Huwag munang ipagpalagay na magkatugma ang windows dahil pareho ang date label.

## Slide 25: Inspect the result

Ihambing ang estimated values sa observations malapit sa stations at siyasatin ang implausible patterns. Tingnan ang edges at mga lugar na kakaunti ang stations. Idokumento kung ang negative estimates ay nilimitahan sa zero.

## Slide 26: Interpretation limits

Ang surface ay nakadepende sa napiling inputs at parameters. Hindi ito direktang measurement sa bawat pixel. Mahalaga ang pagtalakay sa coverage at uncertainty bago gamitin ang mapa sa anumang desisyon.

## Slide 27: Pause and practice

I-pause ang video at i-upload ang iisang approved Sycoder JSON kapag handa na ito. Suriin ang matching windows at quality, gawin ang RBF map, at ipaliwanag kung saan mas mahina ang suporta ng observations.

## Slide 28: Practice checkpoints

Maaaring magsimula sa 30 minuto para sa source windows, 30 sa coordinates at inputs, 45 sa computation at map, at 30 sa interpretation at export. Proposed timings lamang ang mga ito at kailangan pang i-rehearse.

## Slide 29: Event selection

Para sa working example, sinusuri natin ang significant rainfall event noong Super Typhoon Uwan (Fung-wong) noong Nobyembre 2025. May lokal nang exploratory image, pero kailangan pang ma-verify ang source classification, accumulation window, completeness, at permission bago ito gamitin bilang lecture example.

## Slide 30: Session 3 recap

Sa pagtatapos, magsimula sa maaasahang station observations at magkatugmang rainfall intervals. Gamitin ang napiling RBF method, ipakita ang observation locations, at laging ipaliwanag ang limitations ng estimated surface.

