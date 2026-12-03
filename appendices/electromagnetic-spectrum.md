# Appendix. Electromagnetic spectrum and space systems {#spectrum-reference}

## Overview

Space systems use the electromagnetic spectrum to communicate, navigate and measure the universe. Radio links carry commands, telemetry and user traffic; radar illuminates a target and measures the return; passive instruments measure naturally emitted or reflected radiation. Optical communications uses light to carry information rather than to form an image. A spacecraft’s communications band and its instrument’s observing band are often different. This appendix identifies the principal bands, their uses and important systems. [@NASAEMS; @ESABANDS]

## Frequency, wavelength and band names {#spectrum-conventions}

Frequency and wavelength describe the same radiation on different scales: higher frequency corresponds to shorter wavelength. Kilohertz (kHz), megahertz (MHz), gigahertz (GHz) and terahertz (THz) mean thousands, millions, billions and trillions of cycles per second. Radio specifications usually use frequency; optical and infrared instruments commonly use nanometres (nm) or micrometres (µm). Visible light spans approximately 400–700 nm. Boundaries between neighboring spectral regions are conventions rather than physical discontinuities. [@NASAEMS]

The International Telecommunication Union (ITU) divides radio frequencies into decade bands, including ultra high frequency (UHF), super high frequency (SHF) and extremely high frequency (EHF). Microwave letter names such as L, S, X and Ka come from a different nomenclature. Their nominal ranges are useful for recognition but do not themselves allocate a service or authorize transmission. Satellite-industry uses of “C-band,” “Ku-band” and “Ka-band” can span or differ from nominal radar letter-band boundaries. An actual link needs its frequency, direction, service allocation and jurisdiction. [@ITUV431; @ESABANDS; @ITU]

## Radio-frequency families {#spectrum-radio}

The decade bands below provide a framework from long-wave timing broadcasts through millimetre-wave communications and sensing. “Radio frequency” (RF) includes microwave and millimetre-wave frequencies; these are not separate physical kinds of radiation. The examples identify principal roles, not exclusive frequency assignments. [@ITUV431; @NASAEMS]

| Band | Conventional frequency range | Space-related use and significant examples |
|---|---|---|
| Very low frequency (VLF) | 3–30 kHz | Terrestrial long-wave communications and ionospheric studies; not a principal broadband satellite link band. Space instruments can study these natural and artificial waves. |
| Low frequency (LF) | 30–300 kHz | Terrestrial timing and navigation references. The U.S. National Institute of Standards and Technology’s WWVB broadcasts time at 60 kHz; it complements satellite-derived time rather than being a satellite constellation. [@NISTTIME] |
| Medium frequency (MF) and high frequency (HF) | 0.3–3 MHz and 3–30 MHz | Mainly terrestrial broadcasting and communications, including ionospheric propagation at HF. These provide context for alternative communications and space-weather effects, not the principal modern satellite broadband bands. |
| Very high frequency (VHF) | 30–300 MHz | Maritime Automatic Identification System (AIS) messages can be collected from orbit, extending reception beyond coastal stations. The spacecraft is receiving vessel transmissions, not imaging the vessel. [@AIS] |
| Ultra high frequency (UHF) | 0.3–3 GHz | Includes military narrowband satellite communications, navigation signals and mobile satellite services. The Mobile User Objective System (MUOS) serves mobile military users; GPS, Galileo and Iridium operate in portions identified more specifically by letter-band names below. [@MUOS; @GPSMOD; @S47; @IR] |
| Super high frequency (SHF) | 3–30 GHz | Most familiar radar and high-capacity satellite links occupy portions of this range. Wideband Global SATCOM (WGS), Starlink, OneWeb, Sentinel-1 and many commercial GEO networks are important examples. [@WGS; @SX; @EUT; @SENTRAD] |
| Extremely high frequency (EHF) | 30–300 GHz | Millimetre-wave communications, radar and atmospheric sensing. Advanced Extremely High Frequency (AEHF) uses protected links, including an EHF uplink; its name does not mean every link operates in the EHF range. [@AEHF; @ESABANDS] |

Frequencies above 300 GHz extend into submillimetre and infrared observing regimes. Atmospheric absorption strongly shapes the useful windows. The “microwave” label conventionally spans roughly 300 MHz–300 GHz and overlaps UHF, SHF and EHF. [@NASAEMS]

## L- and S-band: navigation, mobile links and mission support {#spectrum-l-s}

The following are nominal microwave letter-band ranges. Particular satellite allocations occupy only parts of them. [@ESABANDS]

| Band | Nominal range | Principal uses and systems |
|---|---|---|
| L-band | 1–2 GHz | Global navigation satellite systems, mobile satellite services and radar. GPS L1, L2 and L5 are centered at 1,575.42, 1,227.60 and 1,176.45 MHz respectively. Galileo and BeiDou also transmit navigation services in L-band. Iridium and Inmarsat use L-band for mobile connectivity. [@GPSMOD; @GNSS; @IR; @NEX] |
| S-band | 2–4 GHz | Spacecraft tracking, telemetry and command, data relay and some mobile services. NASA’s Tracking and Data Relay Satellites (TDRS) support S-band links. NISAR’s Indian-supplied S-band radar complements its U.S.-supplied L-band radar. [@TDRS; @S46] |

L-band’s propagation and terminal characteristics suit mobile users and weak navigation signals, although interference remains consequential. In Earth observation, NISAR’s L- and S-band instruments observe land, ice and change through many cloud conditions. Radar frequency affects interaction with vegetation and surfaces; it should not be confused with the frequency of the spacecraft’s data downlink. [@GPSMOD; @S46]

## C-, X- and Ku-band: broadband, radar and military networks {#spectrum-c-x-ku}

C-, X- and Ku-band cover substantial commercial and government activity. Antenna performance, available bandwidth, weather and interference conditions help determine where each is useful. The nominal ranges below follow microwave letter-band usage; satellite link assignments must be read separately. [@ESABANDS]

| Band | Nominal range | Principal uses and systems |
|---|---|---|
| C-band | 4–8 GHz | Established fixed satellite services and radar. Commercial GEO fleets carry broadcast and connectivity traffic. Copernicus Sentinel-1 uses C-band synthetic aperture radar for land, ocean and ice observations. [@EUT; @SENTRAD] |
| X-band | 8–12 GHz | Military communications, deep-space links and radar imaging. WGS provides X-band communications; ICEYE uses X-band radar for commercial observations. NASA’s Deep Space Network (DSN) supports X-band spacecraft links. [@WGS; @ICEYE; @DSNBANDS] |
| Ku-band | 12–18 GHz | Direct broadcast, fixed broadband, aviation and maritime connectivity; important user links for Starlink and OneWeb. The industry’s Ku-band downlink allocations commonly extend below the nominal 12 GHz boundary. [@SX; @EUT; @ESABANDS] |

A familiar fixed-satellite C-band arrangement uses approximately 4 GHz downlinks and 6 GHz uplinks. Ku-band service commonly uses approximately 11–12 GHz downlinks and 14 GHz uplinks. These shorthand pairs identify link families; they are not comprehensive allocation tables. Satellite communications also shares or coordinates spectrum with terrestrial users in many bands. [@ESABANDS; @ITU]

## K-, Ka-, Q/V- and W-band {#spectrum-ka-higher}

Higher frequencies support substantial bandwidth and narrow beams, but atmospheric absorption, rain attenuation and pointing become more important. Operators combine coding, power control, gateway diversity and other measures to maintain service. High frequency alone does not guarantee high throughput or availability. [@ESABANDS]

| Band or designation | Nominal range or convention | Principal uses and systems |
|---|---|---|
| K-band | 18–27 GHz | Atmospheric sounding and selected links. Water-vapor absorption near 22 GHz shapes use of this region. The Global Precipitation Measurement (GPM) Microwave Imager includes channels near 18.7 and 23.8 GHz as part of its wider precipitation-sensing suite. [@GPMBANDS] |
| Ka-band | 27–40 GHz nominally | High-capacity satellite communications and deep-space links. O3b mPOWER, ViaSat-3 and WGS are major examples. Satellite “Ka-band” commonly pairs downlinks around 20 GHz with uplinks around 30 GHz; the downlink is below the nominal radar Ka boundary. [@SES; @VIA; @WGS; @DSNBANDS] |
| Q/V-band | Overlapping conventions: Q often denotes roughly 33–50 GHz and V roughly 40–75 GHz | Satellite usage commonly refers to feeder links around 40 GHz down and 50 GHz up. Alphasat’s Aldo Paraboni payload demonstrated Q/V propagation and communications research; this is a technology-development example, not a fleet-wide operational claim. [@ALPHASATQV] |
| W-band | 75–110 GHz | Radar and atmospheric research. NASA’s CloudSat used a 94 GHz cloud-profiling radar, illustrating an observing role rather than a broadband communications service. [@CLOUDSAT] |

AEHF illustrates why a program name cannot substitute for a link specification. Its protected architecture includes an approximately 44 GHz uplink and approximately 20 GHz downlink, alongside other links. The system’s military purpose and resistance to disruption distinguish it from a commercial Ka-band capacity service. [@AEHF]

## Infrared and visible light {#spectrum-optical-ir}

**Infrared (IR)** extends approximately from 0.7 µm to 1 mm; **visible light** occupies roughly 400–700 nm. Near-, shortwave-, midwave- and longwave-infrared boundaries vary by discipline. For Earth observation, the atmospheric windows around 3–5 µm and 8–14 µm are especially useful thermal regions. Visible and reflected near-infrared observations depend on illumination, while thermal emission supports observations at night. Cloud and atmospheric effects remain important. [@NASAEMS]

| Region or application | Significant systems | Principal significance |
|---|---|---|
| Visible and reflected near-/shortwave-infrared | Landsat, Sentinel-2, PlanetScope and WorldView | Land cover, vegetation, mapping and change. Multispectral measurements separate a scene into selected bands; hyperspectral instruments such as EMIT sample many adjacent bands. [@LAND; @COPERNICUS; @PLANETW; @S27; @EMIT] |
| Thermal infrared | Landsat’s Thermal Infrared Sensor 2 (TIRS-2), GOES and Meteosat | Surface temperature, clouds and weather. Infrared missile-warning systems such as SBIRS use a different mission architecture and processing chain. [@LAND; @GOES; @MTG; @S8] |
| Infrared astronomy | James Webb Space Telescope | Imaging and spectroscopy of galaxies, stars and planetary systems; instruments cover approximately 0.6–28.5 µm, including the red edge of visible light. [@WEBBM] |
| Optical communications | European Data Relay System (EDRS) | Laser links carry data from Earth-observation spacecraft to relay satellites. Optical describes the carrier; the receiving system is decoding information rather than producing an image of the transmitter. [@EDRS] |

Laser communications can use near-infrared wavelengths and narrow beams for high-rate links. Space-to-space optical links avoid cloud blockage; an optical link to the ground must account for cloud and atmospheric conditions. The telescope aperture, pointing, link geometry and ground network are as important as the spectral label. [@EDRS; @NASAOPTICAL]

## Ultraviolet, X-rays and gamma rays {#spectrum-high-energy}

These shorter-wavelength regions primarily support space science and observations of energetic processes rather than routine communications. Earth’s atmosphere blocks much of this radiation, making space observatories essential. Region boundaries vary, and X-rays and gamma rays can overlap in energy; their physical origin is also used to distinguish them. [@NASAEMS]

| Region | Approximate wavelength guide | Principal uses and significant systems |
|---|---|---|
| Ultraviolet (UV) | About 10–400 nm | Hot stars, gas, planetary atmospheres and solar activity. Hubble includes ultraviolet instruments alongside its visible and near-infrared capability; SOHO’s instruments observe several solar spectral regions, including extreme ultraviolet. [@HUBBLE; @SOHO] |
| X-rays | Roughly 0.01–10 nm | High-energy astrophysics, including hot gas and matter near compact objects. Chandra’s X-ray measurements complement the visible and infrared views from other observatories. [@CHANDRA] |
| Gamma rays | Generally shorter than about 0.01 nm | Energetic transients, pulsars and particle processes. NASA’s Fermi Gamma-ray Space Telescope surveys this high-energy sky. [@FERMI] |

## Allocations and practical interpretation {#spectrum-allocation}

A band name is the start of a system description. Identify whether the frequency is an uplink, downlink, crosslink or sensing channel; whether the instrument is active or passive; and which user service it supports. A radar can transmit and receive in one band while sending its observations to Earth in another. A network can use different bands for user terminals and gateways. [@S46; @TDRS; @ESABANDS]

National administrations authorize radio use within an international allocation and coordination framework. In the United States, the Federal Communications Commission regulates non-federal use and the National Telecommunications and Information Administration manages federal use. ITU coordination helps manage cross-border interference. Passive sensing and radio astronomy also depend on protection from interfering emissions; an apparently unused frequency may support a sensitive receiving service. [@FCC; @NTIA; @ITU; @ITUV431]

## Summary

Spectrum links mission function to propagation, instruments and users. Lower radio bands support timing, mobile services and navigation; microwave bands carry much of satellite communications and radar sensing; infrared and visible light support Earth observation, astronomy and laser links; ultraviolet through gamma rays reveal energetic phenomena. Letter-band names, ITU decade bands and service allocations describe different things. Interpret the actual link or measurement before comparing systems.
