# Chapter 7. Earth observation, weather, and environmental services

After a flood, a county may receive a map bearing three dates. One marks the satellite observation, one the processing run, and one the map’s release. For a road that reopened this morning, the first date matters most. Planet, a commercial imagery provider, publishes an example that derives water extent from PlanetScope imagery. The spacecraft recorded reflected light. Someone on the ground selected a scene, identified water in it, and turned that result into a map. A road-closure decision also needs local information about the road. One delivered map thus draws on several kinds of evidence. [@PLANETW]

## 7.1 Landsat and NISAR see different changes

Landsat 9 carries the Operational Land Imager 2 (OLI-2) and the Thermal Infrared Sensor 2 (TIRS-2). A researcher following an irrigated field can examine reflected light for changes in vegetation and thermal observations for changes in surface temperature. The U.S. National Aeronautics and Space Administration (NASA) was responsible for the space segment and launch. The U.S. Geological Survey (USGS) operates the satellite and archives and distributes the observations. For a researcher comparing growing seasons, the public archive and the consistency of the record matter as much as the newest scene. [@LAND]

NASA and the Indian Space Research Organisation (ISRO) took a different approach with the NASA–ISRO Synthetic Aperture Radar mission (NISAR). Its instruments transmit radio waves and measure the returns. NASA supplied the L-band radar and ISRO supplied the S-band radar. Those letters identify frequency bands. Repeated observations can reveal movement of land or ice, including in areas obscured by clouds. The mission launched in 2025 and began routine science in January 2026. A change map made from two passes describes the interval between them. The time it took to release the map is a separate question. [@S46]

## 7.2 Weather and climate products

A forecaster following a developing storm needs frequent views of the same region. The U.S. National Oceanic and Atmospheric Administration (NOAA) assigned GOES-19 to the GOES East role on April 7, 2025. GOES means Geostationary Operational Environmental Satellite. Visible and infrared observations let forecasters follow clouds over successive images. In Europe, the European Organisation for the Exploitation of Meteorological Satellites (EUMETSAT) operates Meteosat spacecraft developed with the European Space Agency. In China, Fengyun names a meteorological satellite family. These names identify the systems behind products that may appear together on a weather desk. [@GOES; @MTG; @S30]

Global Precipitation Measurement (GPM), a U.S.–Japanese mission and international observing effort, draws on multiple satellites. Passive microwave instruments measure naturally emitted radiation that helps scientists estimate rain and snow. NASA distributes both near-real-time precipitation products and climate-oriented products that use more complete supporting data. A flood forecaster may value an early estimate. Someone studying a long-term rainfall trend may prefer a later, consistently processed record. Both can cite GPM and still be using different products. [@GPMPROD]

## 7.3 Three measurements a picture cannot convey

| Name in a product description | What the user actually receives |
| ----------------------------- | -------------------------------------------------------------- |
| Earth Surface Mineral Dust Source Investigation (EMIT) | NASA’s instrument on the International Space Station measures many adjacent spectral bands. Comparing those spectra with laboratory references lets researchers map surface minerals in dust-producing regions. The mineral identification and its uncertainty are derived products. [@EMIT] |
| Global navigation satellite system radio occultation (GNSS-RO) | A receiver observes how the atmosphere bends a navigation satellite’s signal as it passes near Earth’s limb. The Earth Radio Occultation archive includes vertical profiles of atmospheric properties, indexed by mission and processing center. The useful observation here is a profile through the atmosphere. [@RODATA] |
| Automatic Identification System (AIS) | Equipped vessels broadcast identification, position, and voyage information by radio. A satellite receiver can collect these transmissions for maritime monitoring. A point on the resulting map is a report from a transmitter. Establishing the presence of an unreported vessel would require another observation. [@AIS] |

## 7.4 Reading the credit line on an image

A map credited to USGS may use data from a spacecraft whose development NASA managed. A PlanetScope scene may come with a commercial license, while a water-extent layer derived from the scene also reflects its analyst’s choices. Vantor, the name adopted by Maxar Intelligence in October 2025, is associated with WorldView imagery and spatial intelligence products. The name change matters when comparing a recent product with an older contract. For any of these cases, record the collection provider, the observation time, and the author of the interpretation. Those three details tell a later reader whom to ask about the measurement, its currency, or the conclusion drawn from it. [@LAND; @PLANETW; @S27]
