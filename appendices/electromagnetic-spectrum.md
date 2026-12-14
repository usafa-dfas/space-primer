# Electromagnetic spectrum and space systems {#spectrum-reference}

## Overview

The electromagnetic spectrum supplies both the information carried by space systems and much of the information they collect. Communications satellites relay deliberately transmitted signals; navigation satellites broadcast timing and ranging signals; radar illuminates a target and measures its return; passive instruments observe naturally emitted or reflected radiation. Optical communications uses light as a carrier, while optical imaging uses it to characterize a scene. A satellite's instrument and its communications link can occupy entirely different spectral regions. [@NASAEMS; @ESABANDS]

Three questions organize this survey: what is being transmitted or measured, which spectral region supports it, and why that region is useful. The principal systems span military and commercial radio networks, navigation constellations, weather and mapping instruments, missile-warning sensors and astronomical observatories. Band names are useful shorthand, but service quality also depends on antennas, bandwidth, geometry, processing, interference and the atmosphere. No band name alone establishes throughput, accuracy, resolution or resilience.

| Mission function | Principal spectral regions | Representative systems |
|---|---|---|
| Navigation and mobile connectivity | Mainly portions of UHF, especially L-band, with other bands for particular services | GPS, Galileo, BeiDou, Iridium, Inmarsat and MUOS |
| Broadband and protected communications | Microwave bands, including C, X, Ku and Ka; selected higher-frequency and optical links | WGS, AEHF, Starlink, OneWeb, O3b mPOWER and ViaSat-3 |
| Earth and atmospheric measurement | Microwave through visible, infrared and ultraviolet | NISAR, Sentinel-1, Landsat, GOES and Sentinel-5P |
| Missile warning | Infrared observations, with separate communications links | SBIRS and Next Generation Overhead Persistent Infrared |
| Astronomy and solar science | Radio through gamma rays, depending on the physical phenomenon | Hubble, Webb, Chandra, Fermi and SOHO |

These are mission families rather than exclusive allocations. A single spacecraft can carry several sensors and communicate in several other bands. The following sections separate naming conventions from actual uses. [@GNSS; @S46; @S10; @NASAEMS]

## Frequency, wavelength and band names {#spectrum-conventions}

Frequency and wavelength describe the same radiation on different scales. Higher frequency means shorter wavelength. Kilohertz (kHz), megahertz (MHz), gigahertz (GHz) and terahertz (THz) denote thousands, millions, billions and trillions of cycles per second. Radio-system descriptions usually state frequency, optical instruments often use nanometres (nm) or micrometres (µm), and high-energy observatories commonly quote photon energies. Comparing values requires recognizing which quantity and units a source uses. [@NASAEMS]

Two radio naming systems frequently overlap. The International Telecommunication Union (ITU) defines decade bands such as ultra high frequency (UHF), super high frequency (SHF) and extremely high frequency (EHF). Microwave letter bands such as L, S, C and Ka use different boundaries. Satellite-industry shorthand can also differ from nominal radar letter ranges: a service called Ka-band commonly pairs a downlink near 20 GHz with an uplink near 30 GHz. The lower frequency is outside the nominal 27–40 GHz radar Ka range. [@ITUV431; @ESABANDS]

An **allocation** assigns a frequency range to one or more radio services under a regulatory framework. It is different from a band label, an operator's license or a particular channel assignment. The same broad band can contain communications, radar and passive scientific services. For a precise comparison, identify actual frequencies, uplink or downlink direction, bandwidth, service and jurisdiction. This appendix provides recognition ranges rather than an authorization table. [@ITU; @FCC; @NTIA]

## Radio-frequency families {#spectrum-radio}

**Radio frequency (RF)** includes microwave and millimetre-wave radiation; these are overlapping descriptive regions, not different physical phenomena. The decade bands below connect common terminology to space applications and to terrestrial services that interact with them. [@ITUV431; @NASAEMS]

| Band | Conventional frequency range | Principal relevance |
|---|---|---|
| Very low frequency (VLF) | 3–30 kHz | Long-wave terrestrial communications and studies of the ionosphere and magnetosphere |
| Low frequency (LF) | 30–300 kHz | Terrestrial timing and navigation; WWVB broadcasts U.S. standard time at 60 kHz |
| Medium frequency (MF) | 0.3–3 MHz | Mainly terrestrial broadcasting and propagation studies |
| High frequency (HF) | 3–30 MHz | Ionospheric terrestrial communications and space-weather sensitivity |
| Very high frequency (VHF) | 30–300 MHz | Selected space links and reception of terrestrial maritime transmissions, including AIS |
| Ultra high frequency (UHF) | 0.3–3 GHz | Military narrowband communications, navigation and mobile satellite services |
| Super high frequency (SHF) | 3–30 GHz | Much of commercial broadband, military wideband communications and radar sensing |
| Extremely high frequency (EHF) | 30–300 GHz | Millimetre-wave communications, atmospheric sounding and radar |

The National Institute of Standards and Technology's WWVB provides a terrestrial timing reference, not a satellite service. Automatic Identification System (AIS) reception from orbit collects vessel broadcasts in VHF; it does not form an image or independently establish the identity of every vessel. These examples show why a frequency and platform description must be paired with the measurement or service actually provided. [@NISTTIME; @AIS]

Propagation differs across this span. The ionosphere strongly affects lower-frequency radio paths and influences navigation measurements; precipitation and atmospheric absorption become central to many higher-frequency links. These are tendencies with frequency-dependent details, not a universal boundary between “weatherproof” and “weather-sensitive.” Space-weather disturbances can affect the propagation medium, spacecraft and ground systems simultaneously. [@NASAEMS; @ESABANDS; @GPSAPP]

## L- and S-band: navigation, mobile links and mission support {#spectrum-l-s}

**L-band**, nominally 1–2 GHz, hosts major navigation and mobile satellite services. GPS, Galileo, BeiDou and GLONASS use signals in this region. GPS L1, L2 and L5 are signal-family labels centered at 1,575.42, 1,227.60 and 1,176.45 MHz respectively; the numbers are identifiers, not frequencies in GHz. Modernized services add signal structures and capabilities within the wider navigation architecture. A receiver's supported signals, corrections and operating conditions determine its result. [@GPSMOD; @GNSS]

Navigation signals carry timing and orbit information rather than broadband internet traffic. Their weak received power makes interference a practical concern. Multiple frequencies help estimate ionospheric effects, while multiple constellations can improve geometry and availability. Neither feature guarantees resistance to all jamming or deception. Augmentation services may transmit additional integrity or correction information using compatible signals. [@GPSAPP; @WAAS; @S47]

Iridium and Inmarsat use L-band for mobile services, including maritime, aviation and remote users. Modest user-terminal dimensions and useful propagation characteristics support mobility, but their service architectures differ: Iridium uses a polar LEO constellation, while Inmarsat's established mobile services use GEO spacecraft. MUOS uses UHF narrowband links for military mobile users. UHF is broader than L-band, and the system's user link should not be confused with its feeder or ground-network links. [@IR; @NEX; @MUOS]

**S-band**, nominally 2–4 GHz, supports tracking, telemetry and command, relay and selected mobile services. NASA's Tracking and Data Relay Satellites provide S-band services among other links. NavIC includes an S-band navigation signal in its architecture, showing that satellite navigation is not confined exclusively to L-band. [@TDRS; @NAVIC]

L- and S-band also support active sensing. NISAR combines a NASA L-band synthetic aperture radar with an Indian Space Research Organisation S-band radar. Longer radar wavelengths can interact differently with vegetation, soil and ice than shorter wavelengths; the result also depends on polarization, viewing geometry and processing. Japan's ALOS radar missions are another major L-band land-observation example. The radar's measurement frequency is separate from the spacecraft's data-return link. [@ALOS] [@S46]

## C-, X- and Ku-band: broadband, radar and military networks {#spectrum-c-x-ku}

These microwave bands support several of the most prevalent satellite businesses and government missions. Antenna size, available bandwidth, weather, coordination and established terminal populations shape their use. The nominal ranges below are a recognition aid; actual link allocations can cross those boundaries. [@ESABANDS]

| Band | Nominal range | Major applications and systems |
|---|---|---|
| C-band | 4–8 GHz | Fixed satellite communications and broadcast; Sentinel-1 radar Earth observation |
| X-band | 8–12 GHz | WGS military communications, Deep Space Network links, ICEYE and Capella radar imaging |
| Ku-band | 12–18 GHz | Broadcast, broadband and mobility; major user links in Starlink and OneWeb networks |

Established fixed-satellite C-band service commonly uses approximately 4 GHz downlinks and 6 GHz uplinks. It remains important where propagation, coverage and installed terminals favor it, including regions with heavy rainfall. That does not make C-band immune to weather or interference. Sentinel-1's C-band radar is a different use: it illuminates Earth to measure surface properties and change through many cloud conditions, rather than conveying a customer's communications traffic. [@ESABANDS; @EUT; @SENTRAD]

X-band connects military and scientific applications with commercial radar. Wideband Global SATCOM provides X-band as well as Ka-band capacity. NASA's Deep Space Network uses X-band for spacecraft communications and radiometric measurements. ICEYE and Capella use X-band synthetic aperture radar for commercial Earth observation. Their product resolution cannot be inferred from “X-band” alone; antenna geometry, bandwidth, observation mode and processing matter. [@WGS; @DSNBANDS; @ICEYE; @CAPELLA]

Ku-band has an extensive terminal and service ecosystem spanning television distribution, fixed access, aviation and maritime connectivity. Satellite shorthand commonly pairs roughly 11–12 GHz downlinks with 14 GHz uplinks, so some “Ku-band” downlinks fall below the nominal 12 GHz boundary. Starlink and OneWeb illustrate its use in moving LEO networks. Terminal tracking and handover are architectural requirements independent of the letter-band name. [@ESABANDS; @SX; @EUT]

## K-, Ka-, Q/V- and W-band {#spectrum-ka-higher}

Higher microwave frequencies support substantial bandwidth and narrow beams, but bring stronger concerns about rain attenuation, atmospheric absorption and pointing. Operators use suitable modulation and coding, power management, gateway diversity and network design to meet availability goals. Reconfigurable payload and platform offerings such as Boeing 702X and Airbus OneSat connect frequency planning to an operator’s changing coverage needs; supported hardware and authorizations still bound that flexibility. [@BOEPLAT; @ONESAT]

The amount of spectrum assigned and reused matters alongside frequency; a higher carrier frequency alone does not establish a higher delivered data rate. [@ESABANDS]

| Band or designation | Nominal range or common convention | Significant uses and examples |
|---|---|---|
| K-band | 18–27 GHz | Atmospheric measurement and selected links; water-vapor absorption near 22 GHz is particularly important |
| Ka-band | 27–40 GHz nominal radar range | High-capacity communications and deep-space links; satellite services commonly include downlinks near 20 GHz |
| Q/V-band | Q often about 33–50 GHz; V about 40–75 GHz, with overlapping conventions | Experimental and developing high-capacity feeder links, often described around 40 GHz down and 50 GHz up |
| W-band | 75–110 GHz | Cloud and atmospheric radar; CloudSat's 94 GHz cloud-profiling instrument |

O3b mPOWER, ViaSat-3 and WGS are prominent Ka-band communications examples with different customers and orbit architectures. O3b mPOWER concentrates managed capacity from MEO; ViaSat-3 uses large GEO platforms; WGS supplies military wideband service. Their shared spectrum terminology does not imply interchangeable terminals, access permissions or protection. [@SES; @VIA; @WGS]

Advanced Extremely High Frequency (AEHF) illustrates the distinction between a program name and its links. Its protected communications architecture includes an approximately 44 GHz uplink and approximately 20 GHz downlink, alongside other links. Both military purpose and the complete system design distinguish it from a commercial capacity service. It is incorrect to infer that every AEHF transmission falls within the ITU EHF decade band. [@AEHF]

Alphasat's Aldo Paraboni payload demonstrated Q/V-band propagation and communications research. This is evidence of technology development, not proof that an operator's entire fleet uses those feeder links. CloudSat's 94 GHz radar demonstrates a sensing role at still higher frequency. The Global Precipitation Measurement mission's Microwave Imager combines channels including approximately 18.7 and 23.8 GHz with higher-frequency channels to characterize precipitation and atmospheric conditions. A sensing instrument can deliberately observe a region of atmospheric absorption that a communications designer would seek to avoid. [@ALPHASATQV; @CLOUDSAT; @GPMBANDS]

## Infrared and visible light {#spectrum-optical-ir}

**Visible light** spans approximately 400–700 nm. **Infrared (IR)** extends from roughly 0.7 µm to 1 mm, with near-, shortwave-, midwave- and longwave subdivisions whose boundaries differ by discipline. Reflected sunlight supports land-cover and vegetation measurements; emitted thermal radiation supports temperature and cloud observations, including at night. Common atmospheric windows around 3–5 µm and 8–14 µm are especially useful for thermal applications. Clouds, illumination, calibration and atmospheric correction still shape usable products. [@NASAEMS]

| Measurement or application | Major systems | Why the spectral coverage matters |
|---|---|---|
| Visible and reflected near-/shortwave-infrared imaging | Landsat, Sentinel-2, PlanetScope and WorldView | Mapping, vegetation, land use and change; bands distinguish different surface responses |
| Thermal infrared Earth observation | Landsat's Thermal Infrared Sensor 2, GOES, Meteosat and Himawari | Surface temperature, cloud properties and weather monitoring |
| Atmospheric composition | Sentinel-5P and EMIT's distinct spectroscopy applications | Spectral features help identify gases or surface materials within each instrument's scope |
| Missile warning | SBIRS, Next Generation Overhead Persistent Infrared and the Proliferated Warfighter Space Architecture Tracking Layer | Detection and characterization of infrared signatures within a warning architecture |
| Infrared astronomy | James Webb Space Telescope | Imaging and spectroscopy of distant galaxies, stars and planetary systems |
| Optical data transfer | European Data Relay System and other laser-link architectures | Light carries encoded data between terminals |

Multispectral instruments measure selected bands; hyperspectral instruments sample many adjacent spectral intervals. More channels do not automatically mean finer spatial detail. Landsat emphasizes a consistent calibrated record, commercial imagers may emphasize fine detail and revisit, and geostationary weather systems emphasize frequent regional measurements. Their products are complementary because the instruments and observation strategies answer different questions. [@LAND; @COPERNICUS; @PLANETW; @S27; @GOES; @MTG]

Sentinel-5P measures atmospheric composition across ultraviolet, visible and infrared regions. EMIT, the Earth Surface Mineral Dust Source Investigation, was designed to map mineral composition and also demonstrated greenhouse-gas plume observations. Japan's GOSAT program provides another major dedicated greenhouse-gas observing effort. None of these examples makes every optical satellite a gas-monitoring system. [@GOSAT] Likewise, an infrared weather instrument is not interchangeable with a missile-warning payload: spectral response, pointing, sensitivity, processing and operational support differ. [@SENT5P; @EMIT; @S10]

Webb observes approximately 0.6–28.5 µm, extending from the red edge of visible light into the mid-infrared. Its wavelength coverage, aperture, instruments and cold observing environment support science that complements Hubble's ultraviolet, visible and near-infrared work. The spectrum provides access to different physical processes and epochs rather than a simple hierarchy of telescope quality. [@WEBBM; @HUBBLE]

Astronomical brightness measurements also support transit searches and stellar variability: TESS and CHEOPS emphasize different target and observing strategies, while Euclid and Roman address wide-field populations. Wavelength, time sampling and field of view must be considered together. Chapter 28 maps the science objectives and data archives. [@TESS; @CHEOPS; @EUCLID; @ROMAN]

Optical communications often uses near-infrared lasers. Narrow beams can deliver high rates, but require precise acquisition and pointing. Space-to-space links avoid cloud obstruction; a link to the ground must account for cloud and atmospheric conditions. The European Data Relay System illustrates optical relay of Earth-observation data. In that role the receiver decodes a signal rather than taking an image of the transmitter. [@EDRS; @NASAOPTICAL]

## Ultraviolet, X-rays and gamma rays {#spectrum-high-energy}

The shorter-wavelength spectrum reveals energetic processes that are difficult or impossible to observe from Earth's surface. Much ultraviolet, X-ray and gamma-ray radiation is absorbed by the atmosphere, making space observatories essential. These regions primarily support science and environmental measurement rather than routine user communications. Their boundaries are conventional, and X-rays and gamma rays can also be distinguished by their physical production processes. [@NASAEMS]

| Region | Approximate wavelength guide | Major systems and scientific use |
|---|---|---|
| Ultraviolet (UV) | About 10–400 nm | Hubble studies hot stars, gas and planetary atmospheres; solar instruments on SOHO and SDO observe ultraviolet and extreme-ultraviolet emissions |
| X-rays | Roughly 0.01–10 nm | Chandra and XMM-Newton provide imaging/spectroscopy, XRISM emphasizes spectral detail, and IXPE/XPoSat add polarization |
| Gamma rays | Generally shorter than about 0.01 nm | Fermi surveys energetic transients, pulsars and particle processes |

Observatory comparisons must account for field of view, spectral sensitivity and observing strategy. A broad gamma-ray survey and a pointed X-ray exposure can contribute to the same astrophysical event without measuring the same emission. Solar ultraviolet imagery similarly provides information about the Sun's atmosphere rather than the visible surface alone. Coordinating observations across the spectrum often reveals more than treating each mission as an isolated flagship. [@FERMI; @CHANDRA; @SOHO; @SDO]

Polarization, spectral resolution and transient response distinguish high-energy observatories even within one wavelength region. XRISM, IXPE and XPoSat illustrate those complementary measurements. Gravitational waves and charged particles are different physical messengers: LISA's laser interferometry measures gravitational-wave effects, while DAMPE measures high-energy particles. Neither should be assigned an astronomical electromagnetic band merely because optical or electronic detectors are used. [@XRISM; @IXPE; @XPOSAT; @LISA; @CASMISSIONS]

## Allocations and practical interpretation {#spectrum-allocation}

Launch telemetry, tracking, command and range coordination are distinct uses from the payload’s later communications or sensing bands. Their authorization and operating arrangements belong to the launch campaign; a spacecraft service license alone does not define the range links. [@FAASAFETY; @F9GUIDE]

Spectrum is both a physical resource and a governed operating environment. In the United States, the Federal Communications Commission regulates non-federal radio use and the National Telecommunications and Information Administration manages federal use. International allocations and coordination through the ITU help manage cross-border use. A license or coordination filing is evidence about authorized or proposed operations; it does not establish that the associated spacecraft, gateways or customer service are operational. [@FCC; @NTIA; @ITU]

Passive sensing and radio astronomy require particular care because a receiver may be measuring extremely weak natural emissions. A frequency that appears quiet can support an important scientific service. Active systems also share bands with other space and terrestrial users under defined conditions. Coexistence depends on the actual assignments, locations, emission characteristics and applicable protections, not merely on two systems having different product names. [@ITU; @ITUV431]

When interpreting a system description, identify the user link, feeder link, crosslink and command link separately. Ask whether an instrument is transmitting and receiving, or only receiving; identify the relevant atmospheric window or absorption feature; distinguish planned capabilities from accepted service. A radar's band, its spacecraft's downlink band and its end user's terrestrial network may all differ. These distinctions keep a comparison tied to the mission. Sharing a radio band or optical wavelength is also insufficient for interoperability: framing, coding, protocols, selected options and operational agreements must align. Chapter 13 surveys the CCSDS and other standards that support those agreements. [@CCSDSPUB] [@S46; @TDRS; @ESABANDS]

## Instrument names and measurement roles {#spectrum-instruments}

Chapter 11 connects spectral regions to the instruments behind familiar products. GOES's Advanced Baseline Imager and Meteosat's Flexible Combined Imager divide visible and infrared radiation into weather channels; GPM's Dual-frequency Precipitation Radar actively probes precipitation at Ku- and Ka-band; and Webb's NIRCam, NIRSpec and MIRI supply complementary astronomical measurements. A channel count, radar band or wavelength range belongs to that instrument's measurement strategy rather than to every payload on the spacecraft. [@ABI; @FCI; @GPMINST; @WEBBINST]

Transport and servicing vehicles require tracking, command, navigation and payload-data links throughout their mission phases. A launch radio, a client-rendezvous sensor and a hosted experiment’s downlink have different functions. Standardized data exchange and compatible terminals support cooperation; sharing an orbit or a frequency label does not establish interoperability. [@F9GUIDE; @CCSDSPUB; @CONFERS]

Ground-network support must identify the antenna, direction, band and supported waveform rather than assume every station can receive every spacecraft. User terminals also need network acceptance, not just a matching frequency label. DSN's antenna configurations, commercial contact services and hub/terminal products illustrate distinct purchases in Chapter 18. [@DSNBANDS; @KSAT; @HUG; @IDIRECT]

Constellations reuse and coordinate spectrum across beams, spacecraft and terrestrial networks. More spacecraft do not automatically create additional authorized bandwidth or remove interference constraints. Direct-to-device services add mobile-network and handset compatibility; navigation and remote sensing have different signal and measurement requirements. Chapter 19 connects these spectral uses to the fleet architectures. [@ITU; @CELL; @GPSMOD]

Propagation disturbances, interference and cybersecurity failures are different operational problems. Space weather can affect radio paths and navigation measurements; link-security protocols address specified data protections rather than eliminating radio interference. Chapter 20 places forecasts, diagnostics and recovery within the operator’s mission authority. [@SWPC; @GPSAPP; @NISTSPACE; @CCSDSPUB]

Civil program comparisons should identify the measured quantity as well as the agency. Landsat's reflected and thermal channels, NISAR's L/S radar and Webb's infrared instruments serve different scientific and public-service objectives. Chapter 21 maps those capabilities to the national portfolio and its partners. [@LAND; @S46; @WEBBM]

Protected communications, radar surveillance and infrared warning illustrate different national-security uses of the spectrum. Their classification and user permissions do not follow simply from the band name. Chapter 22 connects AEHF, Space Fence and warning portfolios to their public acquisition and operating contexts. [@AEHF; @SPACEFENCE; @S10]

China's science portfolio also spans distinct measurements: DAMPE investigates high-energy particles, Insight-HXMT and Einstein Probe observe X-rays, and SVOM combines bands for transient astronomy. A particle measurement is not simply another electromagnetic imaging channel. Chapter 23 maps the scientific programs and their partnerships. [@CASMISSIONS; @EINSTEIN; @SVOM]

International program strengths span radar observation (RADARSAT, COSMO-SkyMed and SAOCOM), X-ray astronomy (XRISM and XPoSat) and multi-band missions. Their partner workshare and delivered measurements, rather than a common spectral label, explain the contribution. Chapter 24 supplies the national and international program map. [@RCM; @COSMO; @CONAE; @XRISM; @XPOSAT]

Commercial information businesses also differ by observable. GHGSat's greenhouse-gas measurements, Pixxel's hyperspectral observations and Synspective's radar products require different instruments and processing. A company selling information is not necessarily the manufacturer of every detector or antenna in its chain. Chapter 25 maps the sector roles. [@GHGSAT; @PIXXEL; @SYNSPECTIVE]

Detector, optical and antenna suppliers contribute different elements of a spectral measurement. A Teledyne infrared array, a Hamamatsu detector, a Leonardo instrument contribution and a photonic component do not establish the same complete capability. Chapter 26 connects those equipment roles to integration, calibration and verification. [@TELEDYNE; @HAMAMATSU; @LEONARDOSPACE; @GANDH]

Crewed destinations use radio links for command, voice, video and research data while also managing crew exposure to energetic particles and ionizing radiation. These are different uses of the word radiation: solar and trapped charged particles are not electromagnetic frequency bands. Station shielding and medical exposure management cannot be inferred from the frequency of its communications link. Chapter 27 supplies the habitation, life-support and research context. [@ISS; @HUMANRESEARCH]

## Summary

Spectrum choices connect a system to the information it must carry or measure. Lower radio bands support timing, mobile access and navigation; microwave bands dominate much broadband and radar activity; visible and infrared instruments characterize Earth and the universe and also support optical data links; ultraviolet through gamma rays reveal energetic phenomena. Nominal letter bands, ITU decade bands and service allocations answer different questions. The useful comparison identifies the actual link or instrument, its users, its operating conditions and the capability demonstrated by the complete system.
