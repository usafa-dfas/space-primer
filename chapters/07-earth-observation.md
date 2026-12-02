# Chapter 7. Earth observation, weather, and environmental services

## Overview

Earth observation connects an instrument reading to a decision on the ground. Land imagers, weather satellites and atmospheric sounders can observe the same region and produce very different evidence. A flood map illustrates the importance of knowing who collected a measurement, when it was made, and how an analyst turned it into a product.

A county evaluating a flooded road needs the observation time as well as the map’s release date. Planet’s example of mapping water extent from PlanetScope imagery shows why. The satellite records reflected light. On the ground an analyst selects a scene and identifies water. Only local information can establish whether the road has since reopened. [@PLANETW]

## 7.1 Landsat and NISAR see different changes

Land managers need consistent observations of the same ground across seasons. Landsat 9 follows a near-polar orbit roughly 705 km above Earth and repeats its ground track every 16 days. It carries the Operational Land Imager 2 (OLI-2) and the Thermal Infrared Sensor 2 (TIRS-2). A researcher following an irrigated field can examine reflected light for changes in vegetation and thermal observations for changes in surface temperature. The U.S. National Aeronautics and Space Administration (NASA) was responsible for the space segment and launch. The U.S. Geological Survey (USGS) operates the satellite and archives and distributes the observations. For a researcher comparing growing seasons, the public archive and the consistency of the record matter as much as the newest scene. [@LAND]

NASA and the Indian Space Research Organisation (ISRO) took a different approach with the NASA–ISRO Synthetic Aperture Radar mission (NISAR). From an orbit about 747 km above Earth, NISAR observes a given ground track on a 12-day repeat cycle. Its instruments transmit radio waves and measure the returns. NASA supplied the L-band radar and ISRO supplied the S-band radar. Those letters identify frequency bands. Repeated observations can reveal movement of land or ice, including in areas obscured by clouds. The mission launched in 2025 and began routine science in January 2026. A change map made from two passes describes the interval between them. The time it took to release the map is a separate question. [@S46]

## 7.2 Weather and climate products

A forecaster following a developing storm needs frequent views of the same region. GOES-19, a Geostationary Operational Environmental Satellite operated by the U.S. National Oceanic and Atmospheric Administration (NOAA), observes from roughly 35,800 km above the equator. Its fixed view lets forecasters follow cloud movement in successive visible and infrared images. In Europe, the European Organisation for the Exploitation of Meteorological Satellites (EUMETSAT) operates Meteosat spacecraft developed with the European Space Agency. In China, Fengyun names a meteorological satellite family. These names identify the systems behind products that may appear together on a weather desk. [@GOES; @MTG; @S30]

Global Precipitation Measurement (GPM), a U.S.–Japanese mission and international observing effort, draws on multiple satellites. Passive microwave instruments measure naturally emitted radiation that helps scientists estimate rain and snow. NASA distributes both near-real-time precipitation products and climate-oriented products that use more complete supporting data. A flood forecaster may value an early estimate. Someone studying a long-term rainfall trend may prefer a later, consistently processed record. Both can cite GPM and still be using different products. [@GPMPROD]

## 7.3 Three measurements a picture cannot convey

A mineral map, an atmospheric profile and a vessel report can all appear as layers on a geographic display. Their evidence comes from different sources. The inputs are reflected sunlight, the bending of a radio signal, or information broadcast by a vessel.

| Name in a product description | What the user actually receives |
| ----------------------------- | -------------------------------------------------------------- |
| Earth Surface Mineral Dust Source Investigation (EMIT) | NASA’s instrument on the International Space Station measures many adjacent spectral bands. Comparing those spectra with laboratory references lets researchers map surface minerals in dust-producing regions. The mineral identification and its uncertainty are derived products. [@EMIT] |
| Global navigation satellite system radio occultation (GNSS-RO) | A receiver observes how the atmosphere bends a navigation satellite’s signal as it passes near Earth’s limb. The Earth Radio Occultation archive includes vertical profiles of atmospheric properties, indexed by mission and processing center. The useful observation here is a profile through the atmosphere. [@RODATA] |
| Automatic Identification System (AIS) | Equipped vessels broadcast identification, position, and voyage information by radio. A satellite receiver can collect these transmissions for maritime monitoring. A point on the resulting map is a report from a transmitter. Establishing the presence of an unreported vessel would require another observation. [@AIS] |

## 7.4 Reading the credit line on an image

A map credited to USGS may use data from a spacecraft whose development NASA managed. A PlanetScope scene may come with a commercial license, while a water-extent layer derived from the scene also reflects its analyst’s choices. Vantor, the name adopted by Maxar Intelligence in October 2025, is associated with WorldView imagery and spatial intelligence products. The name change matters when comparing a recent product with an older contract. The contract and the image metadata together identify what the provider promised and what was delivered. [@LAND; @PLANETW; @S27]

## Summary

An image can document light reflected from a surface, radar can reveal movement between passes, and a navigation signal can yield an atmospheric profile. Each product has an observation time, a processing history and a responsible producer. Those details determine whether it can answer a forecaster’s immediate question or support a long-term comparison.
