# Session 2: Station maps

**Draft Taglish speaker script** aligned to `session_02_station_maps_colab.pptx`, counting the cover as slide 1. Narration and code cues require scientific review and rehearsal. Practical demonstrations depend on approved, validated data and notebooks; do not treat the exploratory isohyetal pilot as a verified result. Recorded timing is provisional.

## Slide 1: Cover

Sa ikalawang session, ilalagay natin ang station observations sa geographic context gamit ang Cartopy at Folium. I-scan ang QR code para buksan ang Session 2 Colab notebook, at gumawa ng sarili ninyong Drive copy.

## Slide 2: A map begins with observations

Ang bawat station observation ay nagsisimula sa isang lokasyon at oras. Sa point map, bawat marker ay tumutukoy sa station. Mahalaga ang pagkakaibang ito sa isang estimated surface na tatalakayin natin mamaya.

## Slide 3: Learning outcomes

Pagkatapos ng session, maipapaliwanag ninyo ang data CRS at map projection, makakagawa ng Philippine basemap at station point maps, at makakapagdagdag ng interactive popup gamit ang Folium.

## Slide 4: Session 2 pacing

Susundan natin ang recorded examples at pagkatapos ay gagawa kayo ng sarili ninyong maps. Ang 45 minutong recording at 60 minutong practice sa slide ay proposed allocation pa lamang.

## Slide 5: The station table

I-upload ang parehong approved Sycoder JSON na ginamit sa Session 1 at gumawa ng station table. Tingnan muna ang station ID at pangalan, latitude at longitude, observation time, variable, at units. Ihiwalay o i-flag ang invalid coordinates at missing values sa halip na hulaan ang mga ito.

## Slide 6: Latitude and longitude

Sa karaniwang WGS84 geographic coordinates, longitude ang x at latitude ang y. Mahalaga pa ring i-verify ang coordinate reference ng pinanggalingang data bago ito gamitin.

## Slide 7: CRS and map projection

Ang data CRS ay nagsasabi kung paano iintindihin ang input coordinates. Ang map projection naman ang ginagamit para ipakita ang mapa. Sa Cartopy, sinasabi natin ang data transform upang mailagay ang points sa tamang lokasyon.

## Slide 8: Cartopy basemap

Magsisimula tayo sa geographic frame para sa Pilipinas, pagkatapos ay magdadagdag ng coastlines at boundaries. Ang nasa slide ay geographic reference image, hindi output ng code. Dapat ding subukan kung available ang boundary resources sa fresh Colab runtime.

## Slide 9: Code: Cartopy basemap

Gumagawa tayo ng figure at isang Cartopy Axes na may Plate Carrée projection. Itinatakda natin ang extent at idinadagdag ang coastlines. Ang extent na nasa slide ay panimulang halimbawa at dapat i-review sa actual map.

## Slide 10: Station locations

Kapag handa na ang basemap, mag-plot tayo ng isang marker para sa bawat valid na station location. Ang points sa slide ay conceptual lamang at hindi tunay na station coordinates.

## Slide 11: Code: station markers

Dito, longitude muna at latitude ang ipinapasa sa scatter. Ang transform na Plate Carrée ay nagsasabi kung paano iinterpret ang geographic input coordinates. Idagdag ang station title at suriin kung tama ang lokasyon ng points.

## Slide 12: Observed temperature map

Maaari nating gamitin ang kulay para ipakita ang temperature sa bawat station. Ilagay ang colorbar at degrees Celsius, pati ang shared observation time at source. Ang station na walang value ay hindi dapat lumabas bilang zero.

## Slide 13: Observed rainfall map

Ang rainfall point map ay conditional exercise lamang dahil hindi pa verified ang accumulation interval. Bago ito gawin, siguraduhing pareho ang accumulation period ng mga ikinukumparang values. Ihiwalay ang trace, missing, at actual zero. Mga station points pa rin ang ipinapakita natin dito, hindi continuous rainfall field.

## Slide 14: Map reading and design

Bago natin basahin ang pattern, tingnan ang timestamp, source, unit, at distribution ng stations. Kapag malalayo ang stations sa isa’t isa, mas kaunti ang alam natin tungkol sa mga lugar sa pagitan nila.

## Slide 15: Interactive mapping with Folium

Sa Folium, puwede tayong gumawa ng interactive map na may clickable station marker. Sa popup, ilagay ang pangalan ng station, oras, value, at units. I-share lamang ang HTML at data kapag awtorisado.

## Slide 16: Code: a station popup

Gumagawa tayo ng Folium map na nakasentro sa Pilipinas. Para sa marker, latitude muna bago longitude. Ang notebook ay gumagawa ng CircleMarker para sa bawat station sa snapshot at naglalagay ng pangalan, temperatura at oras sa popup.

## Slide 17: Pause and practice

I-pause ang video at i-upload ang approved shared JSON. Pumili ng ibang UTC time at patakbuhin muli ang temperature point map. Idagdag ang station ID sa Folium popup at suriin ang station coverage. Gawin lamang ang rainfall map kapag verified na ang common accumulation interval.

## Slide 18: Practice checkpoints

Bilang panimulang gabay: 15 minuto para sa coordinates at basemap, 20 para sa observed points, 15 para sa Folium popups, at 10 para sa interpretation at export. I-aadjust ang timing pagkatapos ng rehearsal.

## Slide 19: Session 2 recap

Mahalaga ang tamang CRS, observation time, at unit sa bawat mapa. Ang station points ay actual observations sa mga lokasyong iyon. Sa susunod na session, pag-uusapan natin ang pag-estimate sa pagitan ng stations.

