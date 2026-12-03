# Chapter 7. Earth observation, weather and environmental services

## Overview

Earth observation supplies repeated measurements of the land, oceans, atmosphere and human activity. Its value is the combination of broad geographic reach, systematic revisit and measurement continuity. Weather services need timely global and regional observations; environmental monitoring needs consistent records over years; commercial and security users may need detailed or rapidly tasked collection over particular places. These requirements create complementary public and commercial systems rather than one universally best imaging constellation.

The portfolio extends well beyond photographs. Optical and infrared instruments measure reflected sunlight and thermal emission; radar measures the response to transmitted signals; microwave instruments sense precipitation and atmospheric properties; altimeters and laser instruments measure height; gravity missions reveal mass redistribution; radio-frequency receivers collect navigation-signal distortions or emissions from human activity. This chapter surveys those capabilities, the dominant programs and operators, and the information services built on them.

## 7.1 Observation methods and the information chain {#observation-methods-and-principal-applications}

The first distinction is what the sensor measures. Different instruments can observe the same region while answering different questions. An optical image, a radar change map, a temperature estimate and a vessel transmission are not interchangeable evidence. Their utility depends on coverage, calibration, timing and processing as well as the spacecraft. [@LAND; @S46; @GOES; @AIS]

| Measurement family | Principal applications | Significant systems |
|---|---|---|
| Visible and near-infrared imaging | Land cover, mapping, agriculture, infrastructure and change | Landsat, Sentinel-2, PlanetScope, WorldView and BlackSky. |
| Thermal infrared | Surface temperature, cloud properties, fires and weather | Landsat TIRS-2, GOES and Meteosat. |
| Synthetic aperture radar | Surface structure, deformation, ice, maritime and disaster monitoring | Sentinel-1, NISAR, ICEYE and Capella Space. |
| Hyperspectral and atmospheric spectroscopy | Minerals, gases, aerosols and environmental composition | EMIT and Sentinel-5P. |
| Passive microwave | Precipitation, atmospheric sounding and environmental variables | GPM and polar weather instruments. |
| Altimetry, laser ranging and gravity | Sea level, inland water, ice elevation and mass redistribution | SWOT, ICESat-2 and GRACE Follow-On. |
| Radio occultation and radio-frequency reception | Atmospheric profiles, vessel reports and emission-related information | GNSS-RO missions, Spire, satellite AIS and HawkEye 360. |

A useful service connects collection to a product. Raw measurements require calibration, geolocation, processing and quality assessment. Archives support comparisons over time; analytics turn observations into quantities such as water extent, crop condition or infrastructure change. Delivery time and licensing determine whether a user can employ the result in an operational workflow. Public agencies, commercial collectors and downstream information providers can each occupy different parts of this chain. [@PLANETW; @EMIT; @GPMPROD]

Spatial resolution describes detail, but revisit describes opportunity and latency describes how quickly a result reaches the user. Swath describes the width observed in a pass. A constellation can revisit more often than one satellite’s repeat ground track, while cloud can reduce the useful optical observations within those opportunities. These distinctions explain why a broad-area weather system, a detailed commercial imager and a radar constellation can all be indispensable for different tasks. [@LAND; @GOES; @S46]

## 7.2 Public land-monitoring and radar programs {#landsat-and-nisar-see-different-changes}

### Landsat

Landsat is a foundational public record of land-surface change. NASA develops and launches the space segment, while the U.S. Geological Survey operates the satellites and manages the archive and distribution. Landsat 9 operates near 705 km in a Sun-synchronous orbit with a 16-day repeat ground track. Its Operational Land Imager 2 (OLI-2) and Thermal Infrared Sensor 2 (TIRS-2) support complementary reflected-light and temperature observations. [@LAND]

Landsat 9 provides 30-metre multispectral and 15-metre panchromatic observations across a roughly 185 km swath; its thermal measurements have a different native spatial sampling. These characteristics favor systematic landscape monitoring rather than identification of the smallest individual objects. [@LAND]

Its significance is continuity as well as image quality. Agriculture, water use, forests, urban growth and ecosystem change require observations that can be compared across seasons and years. A stable public archive supports research and commercial products well beyond the original mission team. Landsat therefore functions as infrastructure for environmental information rather than simply a provider of the newest scene. [@LAND]

### Copernicus Sentinel missions

The European Union’s Copernicus program combines dedicated Sentinel spacecraft, contributing observations and thematic services. Sentinel-1 supplies C-band synthetic aperture radar; Sentinel-2 provides multispectral land observations; Sentinel-3 supports ocean and land measurements; and Sentinel-5P measures atmospheric composition. The program’s significance is systematic coverage and data access that many other organizations turn into applications. [@COPERNICUS; @SENTRAD; @SENT3; @SENT5P]

Sentinel-1’s radar supports observations through cloud and darkness, useful for flooding, maritime conditions, ice and surface change. Sentinel-2’s reflected-light measurements support vegetation, agriculture and mapping, using 13 spectral bands sampled at 10, 20 or 60 metres across a roughly 290 km swath. The band-dependent sampling is part of the product specification; “10-metre imagery” does not describe every channel. [@SENTORB] Their different spectral and geometric characteristics make them complementary. A service combining both can obtain information that neither supplies alone, while still accounting for differences in measurement and observation time. [@SENTRAD; @SENTORB]

### NISAR

The NASA–ISRO Synthetic Aperture Radar mission (NISAR) combines NASA’s L-band radar with the Indian Space Research Organisation’s S-band radar. It operates near 747 km with a 12-day repeat cycle. The mission launched in 2025 and began routine science in January 2026 according to the mission overview used in this edition. [@S46]

NISAR’s importance lies in systematic radar measurements of ecosystems, ice and deformation. Repeated observations can reveal changes in land or ice, including in regions where cloud limits optical collection. Its two radar bands respond differently to vegetation and surfaces, broadening the scientific measurement set. It is a coordinated public observatory with a defined mission and archive, distinct from commercially tasked radar collection. [@S46]

### Other major national observing portfolios

China's Gaofen family is a major part of its high-resolution Earth-observation effort, spanning optical and radar missions rather than one standard sensor. Haiyang missions address ocean observations, complementing the Fengyun weather portfolio. Their significance is the breadth of national measurement infrastructure and its public-service applications. Individual missions and access policies should be identified before assigning a common resolution or user community to an entire family. [@S30]

India's Resourcesat and Cartosat families emphasize resource monitoring and mapping, while Oceansat supports ocean observations and RISAT identifies a radar-imaging family. Together with weather spacecraft, these programs connect national development, agriculture, disaster management and environmental information. Japan's Advanced Land Observing Satellite (ALOS) program includes major land-observation and L-band radar capabilities, while the Greenhouse gases Observing SATellite (GOSAT) program focuses on atmospheric greenhouse gases. These portfolios broaden the survey beyond the U.S.–European open-data systems and the commercial imaging market. [@ISROEO; @ALOS; @GOSAT]

## 7.3 Weather systems: persistent views and global sounding {#weather-and-climate-products}

Weather forecasting uses both geostationary and polar-orbiting observations. GEO instruments follow rapidly changing conditions over the same broad region, while polar systems provide global measurements and atmospheric soundings that feed numerical forecast models. These roles are complementary: continuous regional imagery does not replace global vertical information about the atmosphere. [@GOES; @JPSS; @METOP]

| System family | Responsible organizations | Principal role |
|---|---|---|
| GOES | NOAA, with NASA development and acquisition participation | Persistent observations of the Americas and adjacent oceans, including clouds, storms and environmental conditions. |
| Joint Polar Satellite System (JPSS) | NOAA and NASA | Global polar-orbiting imagery and soundings for weather forecasting and environmental monitoring. |
| Meteosat | EUMETSAT, ESA and European industry | Geostationary observations supporting European, African and surrounding-region weather services. |
| Metop | EUMETSAT and ESA | Polar observations and atmospheric measurements supporting global forecasting. |
| Himawari | Japan Meteorological Agency | Geostationary observations of East Asia, the western Pacific and surrounding regions. |
| Fengyun | China’s meteorological satellite program | A family including polar and geostationary systems serving weather and environmental needs. |

GOES-19 assumed the GOES East role in April 2025. “GOES-19” identifies the spacecraft; “GOES East” identifies its operational assignment. From geostationary altitude, its repeated regional views support monitoring of evolving clouds and storms. Meteosat and Himawari perform analogous regional roles within different institutional and geographic settings. [@GOES; @MTG; @HIMAWARI]

JPSS and Metop illustrate the polar contribution. Their observations help characterize atmospheric temperature, moisture and other conditions used by forecast models, while their changing ground tracks build global coverage. The value often appears in improved forecasts rather than in a single recognizable image. Long-term continuity, calibration and data exchange are therefore central program requirements. [@JPSS; @METOP]

China’s Fengyun portfolio similarly combines orbit families rather than one spacecraft type. Its importance includes national forecasting, environmental monitoring and international data use. A global survey should treat these public observing networks as major infrastructure, alongside the more visible commercial imaging sector. [@S30]

## 7.4 Oceans, water, ice and atmospheric composition {#three-measurements-a-picture-cannot-convey}

### Precipitation and the water cycle

Global Precipitation Measurement (GPM) is a U.S.–Japanese mission and wider international observing effort. Its instruments and partner measurements support estimates of rain and snow, while NASA distributes products at different processing stages. Rapid products support flood and weather applications; more consistently reprocessed records support climate and long-term water-cycle analysis. These products share observations but serve different decision timescales. [@GPMPROD; @GPMBANDS]

Surface Water and Ocean Topography (SWOT), led by NASA and the French space agency CNES with partners, measures water-surface elevation across oceans and inland water bodies. Its nominal orbit is near 890 km at about 78° inclination. Its importance is connecting sea-surface structure with lakes, reservoirs and rivers in a global observing framework. Radar interferometry supplies a different measurement from an optical map of water extent; the two can be used together to describe changing water conditions. [@SWOT]

### Ice elevation and mass change

NASA’s Ice, Cloud and land Elevation Satellite-2 (ICESat-2), in a near-polar orbit around 500 km, uses laser altimetry to measure surface elevation, including ice sheets, glaciers, sea ice and vegetation. Its observations support assessment of height and change along the measurement tracks. The U.S.–German Gravity Recovery and Climate Experiment Follow-On (GRACE-FO) instead measures changes in Earth’s gravity field through a paired-spacecraft architecture, revealing large-scale redistribution of mass associated with water and ice. Height change and mass change are related but distinct quantities. [@ICESAT2; @GRACEFO]

These missions show why environmental monitoring cannot be reduced to image resolution. A gravity mission does not produce a detailed photograph of a reservoir, yet it can reveal regional water-storage changes. A laser altimeter provides precise track measurements, while broader imaging supplies geographic context. Combining techniques is often necessary to explain a physical change. [@GRACEFO; @ICESAT2; @LAND]

### Atmospheric and surface composition

Sentinel-5P’s atmospheric measurements support analysis of trace gases and air quality. NASA’s Earth Surface Mineral Dust Source Investigation (EMIT), mounted on the International Space Station, measures many adjacent spectral bands to characterize surface minerals in dust-source regions. Hyperspectral observations provide information about composition that ordinary color imagery cannot supply. The resulting maps depend on retrieval methods, reference information and uncertainty assessment. [@SENT5P; @EMIT]

Radio occultation supplies atmospheric profiles by observing how signals from navigation satellites pass through the atmosphere. Global navigation satellite system radio occultation (GNSS-RO) measurements contribute to weather and climate applications through mission-specific processing and quality control. Commercial suppliers such as Spire participate in this observation market alongside public missions. [@RODATA; @SPIRE]

## 7.5 Commercial imaging, radar and information services {#reading-the-credit-line-on-an-image}

### Optical imaging and monitoring

Planet’s PlanetScope emphasizes repeated land observations and broad monitoring applications. PlanetScope’s approximately 3-metre-class products favor frequent broad-area monitoring, while delivered sampling and image quality depend on the product and spacecraft generation. Frequent imagery supports agriculture, water, environmental and infrastructure analysis. Its value lies in the time series and the processing workflow as well as any one scene. Vantor, the name adopted by Maxar Intelligence in October 2025, is associated with WorldView imagery and spatial intelligence, including detailed observation and mapping. These businesses serve overlapping users through different collection and product portfolios. [@PLANETW; @S27]

BlackSky combines satellite collection with monitoring and analytics oriented toward rapidly changing activity. The broader commercial market includes both collectors and firms that produce information from several providers’ observations. A customer may therefore buy a finished assessment without owning or directly tasking the sensor responsible for every input. [@BLACKSKY; @NGA]

### Commercial radar

ICEYE and Capella Space are prominent commercial synthetic aperture radar providers. Radar collection through cloud and darkness creates opportunities that complement optical imagery, particularly for disasters, maritime applications and time-sensitive monitoring. ICEYE also develops information products such as flood intelligence, connecting collection to decisions about exposure and response. [@ICEYE; @CAPELLA]

Radar is not a universal substitute for optical imaging. Frequency, polarization, viewing geometry and processing affect what the observation reveals. Customer requirements concerning delivery time, coverage and licensing can be as consequential as the nominal sensor resolution. The major commercial contribution is additional collection and service choice around these different capabilities. [@ICEYE; @SENTRAD; @S46]

### Radio-frequency and maritime services

The Automatic Identification System (AIS) is a vessel broadcast system carrying identification, position and voyage-related information. Satellite receivers extend the collection area beyond coastal reception. AIS data are reports from equipped transmitters; they should not be treated as an independent image-based inventory of every vessel present. [@AIS]

HawkEye 360 provides radio-frequency geospatial information, while Spire supplies atmospheric observations from navigation-signal radio occultation. Maritime data businesses and contracts should be identified by their dated ownership, rather than assuming a provider retains every historical service line. Radio-frequency observations can complement optical and radar collection by adding information about emissions and reporting activity. Interpretation still depends on the measurement, processing and context, particularly where the user seeks to attribute activity to a particular platform or organization. [@HAWKEYE; @SPIRE]

| Commercial service family | Major examples | Principal customer value |
|---|---|---|
| Frequent optical monitoring | Planet | Time series and broad-area change information. |
| Detailed imagery and spatial intelligence | Vantor / WorldView | Mapping and detailed observation combined with analysis products. |
| Rapid monitoring and analytics | BlackSky | Repeated collection and information delivery for changing activity. |
| Radar imagery and derived products | ICEYE, Capella Space | Collection through cloud and darkness, including disaster and maritime applications. |
| Radio-frequency and maritime information | HawkEye 360, Spire and satellite AIS providers | Information from emissions, broadcasts and atmospheric signal measurements. |

## 7.6 Applications, public infrastructure and service limitations {#earth-observation-applications}

Agriculture and water management combine vegetation, temperature, rainfall and water-extent information. Disaster response uses observations before and after floods, fires, storms and earthquakes. Climate analysis depends on long, consistently processed records. Maritime monitoring combines vessel reports, imagery, radar and environmental information. Intelligence and security users add their own requirements for tasking, timeliness, access and integration. The same observation can contribute to several applications, but the decision context determines the needed product. [@LAND; @GPMPROD; @PLANETW; @NGA]

Public and commercial systems are mutually important. Public missions sustain archives and environmental measurements whose benefits extend beyond direct paying customers. Commercial operators add collection opportunities, tasking options, specialized delivery and customer support. Downstream providers combine both with terrestrial information. This division of labor explains why commercial growth does not make national weather or environmental missions redundant. [@COPERNICUS; @JPSS; @ICEYE]

A credible comparison states the observation date, resolution or footprint, revisit opportunity, processing level, delivery time and geographic coverage. It also distinguishes a measured quantity from an inferred product. These are not merely caveats: they explain why a system is useful for one task and insufficient for another. The strongest services make the measurement-to-decision chain understandable to the user. [@EMIT; @GPMPROD; @PLANETW]

## Summary

Earth observation is a diverse measurement infrastructure. Landsat and Copernicus sustain public land records; geostationary and polar weather systems supply complementary forecasting inputs; radar, altimetry, gravity and atmospheric missions reveal properties that photographs cannot capture. Commercial optical, radar and radio-frequency providers broaden collection and delivery choices, while analytics convert observations into usable information.

The most significant systems are important because of their measurement, coverage, continuity and user dependence. A complete survey therefore follows the instrument and orbit through processing, archives and service delivery. Matching those capabilities to the application is more informative than comparing spacecraft or images by a single resolution number.
