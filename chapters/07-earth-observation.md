# Chapter 7. Earth observation, weather, and environmental services

## Overview

Earth observation supplies imagery, measurements and derived information about the land, oceans and atmosphere. Optical and thermal systems support mapping and environmental monitoring, radar observes surface structure and change, and meteorological systems supply frequent coverage for forecasting. Government programs provide long-running public records while commercial operators sell imagery and information services. The most important distinctions are the measurement, spatial and temporal coverage, and the product delivered to users.

## 7.1 Observation methods and principal applications {#observation-methods-and-principal-applications}

| Measurement | Representative systems | Main value to users |
| ----------------- | ------------------------- | ------------------------------------ |
| Visible and near-infrared imaging | Landsat 9, PlanetScope, WorldView | Mapping land cover, agriculture, infrastructure and change. Frequent observations and detailed imagery serve different customer needs. [@LAND; @PLANETW; @S27] |
| Thermal infrared | Landsat’s TIRS-2 and GOES instruments | Surface temperature, clouds and environmental conditions relevant to water management and weather. [@LAND; @GOES] |
| Synthetic aperture radar | NISAR | Day-and-night radar observations of land, ice and deformation, including through many cloud conditions. [@S46] |
| Hyperspectral measurements | EMIT | Many adjacent spectral bands support identification of surface materials and minerals. [@EMIT] |
| Passive microwave and radio occultation | GPM and GNSS-RO measurements | Precipitation estimates and atmospheric profiles for weather and climate. [@GPMPROD; @RODATA] |
| Radio-frequency reception | Satellite AIS receivers | Maritime reports from equipped vessels support tracking and monitoring. [@AIS] |

Spatial detail, revisit interval, swath and delivery time describe different aspects of utility. A broad-area weather product can be indispensable to forecasting even when it shows less ground detail than commercial imagery. Long, consistently processed archives are especially valuable for environmental trends. [@GOES; @LAND; @GPMPROD]

## 7.2 Land monitoring and surface change {#landsat-and-nisar-see-different-changes}

Land managers need consistent observations of the same ground across seasons. Landsat 9 follows a near-polar orbit roughly 705 km above Earth and repeats its ground track every 16 days. It carries the Operational Land Imager 2 (OLI-2) and the Thermal Infrared Sensor 2 (TIRS-2). A researcher following an irrigated field can examine reflected light for changes in vegetation and thermal observations for changes in surface temperature. The U.S. National Aeronautics and Space Administration (NASA) was responsible for the space segment and launch. The U.S. Geological Survey (USGS) operates the satellite and archives and distributes the observations. For a researcher comparing growing seasons, the public archive and the consistency of the record matter as much as the newest scene. [@LAND]

NASA and the Indian Space Research Organisation (ISRO) took a different approach with the NASA–ISRO Synthetic Aperture Radar mission (NISAR). From an orbit about 747 km above Earth, NISAR observes a given ground track on a 12-day repeat cycle. Its instruments transmit radio waves and measure the returns. NASA supplied the L-band radar and ISRO supplied the S-band radar. Those letters identify frequency bands. Repeated observations can reveal movement of land or ice, including in areas obscured by clouds. The mission launched in 2025 and began routine science in January 2026. A change map made from two passes describes the interval between them. The time it took to release the map is a separate question. [@S46]

The European Union’s Copernicus program provides a major public Earth-observation infrastructure. Sentinel-1 supplies radar imagery and Sentinel-2 supplies multispectral land observations, supporting mapping, agriculture, environmental monitoring and emergency response. Their importance includes systematic coverage and access to data that other organizations turn into services. Commercial radar operators such as ICEYE complement public missions with customer-oriented collection and products, including flood information. [@COPERNICUS; @ICEYE]

## 7.3 Weather and climate products {#weather-and-climate-products}

A forecaster following a developing storm needs frequent views of the same region. GOES-19, a Geostationary Operational Environmental Satellite operated by the U.S. National Oceanic and Atmospheric Administration (NOAA), observes from roughly 35,800 km above the equator. Its fixed view lets forecasters follow cloud movement in successive visible and infrared images. In Europe, the European Organisation for the Exploitation of Meteorological Satellites (EUMETSAT) operates Meteosat spacecraft developed with the European Space Agency. In China, Fengyun names a meteorological satellite family. These names identify the systems behind products that may appear together on a weather desk. [@GOES; @MTG; @S30]

Global Precipitation Measurement (GPM), a U.S.–Japanese mission and international observing effort, draws on multiple satellites. Passive microwave instruments measure naturally emitted radiation that helps scientists estimate rain and snow. NASA distributes both near-real-time precipitation products and climate-oriented products that use more complete supporting data. A flood forecaster may value an early estimate. Someone studying a long-term rainfall trend may prefer a later, consistently processed record. Both can cite GPM and still be using different products. [@GPMPROD]

## 7.4 Specialized environmental and maritime observations {#three-measurements-a-picture-cannot-convey}

A mineral map, an atmospheric profile and a vessel report can all appear as layers on a geographic display. Their evidence comes from different sources. The inputs are reflected sunlight, the bending of a radio signal, or information broadcast by a vessel.

| Name in a product description | What the user actually receives |
| ----------------------------- | -------------------------------------------------------------- |
| Earth Surface Mineral Dust Source Investigation (EMIT) | NASA’s instrument on the International Space Station measures many adjacent spectral bands. Comparing those spectra with laboratory references lets researchers map surface minerals in dust-producing regions. The mineral identification and its uncertainty are derived products. [@EMIT] |
| Global navigation satellite system radio occultation (GNSS-RO) | A receiver observes how the atmosphere bends a navigation satellite’s signal as it passes near Earth’s limb. The Earth Radio Occultation archive includes vertical profiles of atmospheric properties, indexed by mission and processing center. The useful observation here is a profile through the atmosphere. [@RODATA] |
| Automatic Identification System (AIS) | Equipped vessels broadcast identification, position, and voyage information by radio. A satellite receiver can collect these transmissions for maritime monitoring. A point on the resulting map is a report from a transmitter. Establishing the presence of an unreported vessel would require another observation. [@AIS] |

## 7.5 Commercial operators and information services {#reading-the-credit-line-on-an-image}

Planet’s PlanetScope imagery supports repeat observations of land, including agricultural and water monitoring. Vantor, the name adopted by Maxar Intelligence in October 2025, is associated with WorldView imagery and spatial intelligence. These commercial offerings complement public archives by providing imagery, licensing and delivery arrangements tailored to customer needs. Processing and analytics turn observations into products such as mapped water extent or infrastructure assessments. [@PLANETW; @S27; @LAND]

Public operators remain central to sustained national and international coverage. USGS manages the Landsat archive, NOAA supplies U.S. weather observations, EUMETSAT operates European weather satellites, and China’s Fengyun family supports its meteorological services. Their enduring importance is continuity of observations and availability to scientific and operational users. [@LAND; @GOES; @MTG; @S30]

## Summary

Earth observation combines complementary sensing methods. Landsat and NISAR characterize land and surface change, geostationary weather systems track evolving conditions, and microwave and occultation measurements describe the atmosphere. Commercial imagery and analytics expand the available products and delivery options. Matching a system’s coverage, repeat cycle and measurement to the user’s problem determines its practical value.
