# Chapter 28. Planetary exploration and space science

## Overview

Space science uses observatories, probes and returned samples to investigate the universe, the Sun and the origin and evolution of planetary systems. The main portfolios are astrophysics, heliophysics and planetary science. Their observing strategies range from repeated surveys serving large research communities to a brief encounter with a distant object. Scientific significance depends on the question answered, the measurement and its context—not simply the distance traveled or the latest launch.

The U.S. National Aeronautics and Space Administration (NASA), European Space Agency (ESA), Japan Aerospace Exploration Agency (JAXA), Indian Space Research Organisation (ISRO) and China's space and research institutions lead overlapping international portfolios. Universities, laboratories, contractors and archives make distinct contributions. This chapter maps the principal missions and developing architectures, their useful specifications and the route from an observation to reusable evidence. Dated accomplishments are distinguished from mission objectives; the evidence cutoff remains December 1, 2026. [@NASASCIENCE; @JUICE; @CASMISSIONS; @ASTROSAT]

## 28.1 Scientific questions and mission forms {#science-mission-map}

Astrophysics investigates objects and physical processes beyond the solar system; heliophysics investigates the Sun and its influence; planetary science compares worlds, their environments and their history. Astrobiology connects chemistry, geology and biology to the origins and possible distribution of life. A mission studying habitability examines conditions that might support life; that objective does not establish a life detection. [@NASASCIENCE; @ASTROBIOLOGY]

Different mission forms answer different questions. The table compares what each produces, rather than ranking missions by launch mass or cost.

| Mission form | Scientific strength | Representative programs |
|---|---|---|
| Observatory or sky survey | Repeated measurements, catalogs, spectra and time histories | Hubble, Webb, Euclid, Gaia and the high-energy observatories |
| Solar or plasma mission | Remote observations and/or local particles and fields | SOHO, Parker Solar Probe, Solar Orbiter and Aditya-L1 |
| Planetary orbiter | Regional/global mapping, atmospheric measurements and repeated encounters | Mars Express, Mars Reconnaissance Orbiter, BepiColombo and Europa Clipper |
| Lander, rover or atmospheric probe | Local geology, chemistry, interiors or vertical atmospheric structure | Curiosity, Perseverance, InSight and proposed Venus descent investigations |
| Flyby | Detailed encounter with distant or multiple targets | New Horizons, Voyager and Lucy's encounter architecture |
| Sample return | Laboratory analysis and preserved material for future methods | OSIRIS-REx, Hayabusa2 and Chang'e sample-return missions |

The agency sponsoring a spacecraft need not operate every instrument or lead each scientific investigation. A principal investigator defines an investigation; a spacecraft team acquires and downlinks measurements; calibration and processing teams produce scientific data; archives preserve those products. International participation may concern one instrument or ground service rather than joint ownership of the whole mission. [@WEBBINST; @WEBBCAL; @JHUAPL; @PDS]

## 28.2 Astronomy: complementary observatories and surveys {#science-astronomy}

### Hubble, Webb and wide-field infrared astronomy

The Hubble Space Telescope combines a 2.4-metre primary mirror in low Earth orbit (LEO) with ultraviolet, visible and near-infrared instruments. Its distinctive value includes precise imaging, spectroscopy, a long temporal baseline and a reusable archive. The James Webb Space Telescope (JWST) is a NASA–ESA–Canadian Space Agency infrared observatory with a 6.5-metre segmented primary mirror. It operates around Sun–Earth L2, approximately 1.5 million km from Earth, using a large sunshield and cold instruments to investigate early galaxies, star formation and planetary atmospheres. [@HUBBLE; @WEBBM; @WEBBTHERMAL]

Webb's imaging and spectroscopy connect a faint source to its physical properties, including the composition of some planetary atmospheres. Hubble retains access to shorter wavelengths that Webb does not duplicate. Instrument modes, calibration and observing time determine what either can measure. The Space Telescope Science Institute (STScI) supplies major operations, processing and research-community services; the telescope and its scientific archive form one enduring research infrastructure. [@WEBBINST; @WEBBCAL; @MAST]

ESA's Euclid uses a 1.2-metre telescope near Sun–Earth L2 to combine visible imaging and near-infrared observations over a large area. Its central contribution is statistical: galaxy shapes and distributions constrain cosmic structure and expansion. NASA's Nancy Grace Roman Space Telescope uses a 2.4-metre mirror in a wide-field infrared architecture, with an additional coronagraph technology demonstration. Roman's survey design and Webb's detailed observations are complementary uses of aperture and observing time. These program characteristics do not establish the commissioning date of a developing instrument. [@EUCLID; @ROMAN]

NASA's Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx) occupies another survey niche: repeated all-sky spectral measurements of galaxies and interstellar material. Its wide spectral map connects cosmological populations, background light and ices rather than reproducing a large pointed telescope's detailed observation of one target. [@SPHEREX]

### Astrometry, exoplanets and transient discovery

ESA's Gaia created a major astrometric and photometric catalog, measuring stellar positions, distances and motions from the Sun–Earth L2 region. Its data releases remain valuable beyond the observing campaign: researchers can reconstruct stellar populations, Galactic structure and the motion of selected solar-system objects. A catalog release is a calibrated scientific product, distinct from an individual exposure or a claim that the spacecraft is still taking new data. [@GAIA]

NASA's Transiting Exoplanet Survey Satellite (TESS) searches bright stars for repeated brightness decreases associated with transits. Its approximately 13.7-day highly elliptical Earth orbit supports an extended observing and downlink cycle. ESA's Characterising Exoplanet Satellite (CHEOPS) emphasizes precise measurements of selected known planetary systems from a Sun-synchronous LEO architecture. ESA's PLAnetary Transits and Oscillations of stars (PLATO) mission design combines multiple cameras with stellar oscillation measurements to connect planets to well-characterized host stars. Discovery, radius measurement, mass measurement and atmospheric characterization are different steps, often requiring ground observatories and several spacecraft. [@TESS; @CHEOPS; @PLATO]

ESA's Atmospheric Remote-sensing Infrared Exoplanet Large-survey (Ariel) design adds comparative atmospheric measurements across a population. Transit discovery, precise photometry and atmospheric spectroscopy therefore form a connected portfolio; one attractive image or candidate transit does not establish a planet's composition. [@ARIEL]

### High-energy and international astronomy

Chandra and ESA's X-ray Multi-Mirror Mission–Newton (XMM-Newton) supply complementary X-ray imaging and spectroscopy. Fermi's gamma-ray measurements address energetic sources and transients. The Imaging X-ray Polarimetry Explorer (IXPE), a NASA–Italian Space Agency mission, adds polarization information about geometry and physical processes. JAXA's X-Ray Imaging and Spectroscopy Mission (XRISM), with NASA and ESA participation, emphasizes high-resolution X-ray spectroscopy. Space access is essential because the atmosphere prevents most of these wavelengths from reaching instruments on the ground. [@CHANDRA; @XMM; @FERMI; @IXPE; @XRISM]

China's Chinese Academy of Sciences (CAS) portfolio includes the Dark Matter Particle Explorer (DAMPE), the Hard X-ray Modulation Telescope (HXMT, also called Insight-HXMT), Einstein Probe and international transient astronomy. Einstein Probe combines wide-field X-ray discovery with follow-up; the China–France Space-based multi-band astronomical Variable Objects Monitor (SVOM) connects gamma-ray-burst investigations across bands. India's AstroSat combines several astronomical instruments, while its X-ray Polarimeter Satellite (XPoSat) supplies another polarization investigation. These programs broaden both measurement types and international scientific participation. [@CASMISSIONS; @EINSTEIN; @SVOM; @ASTROSAT; @XPOSAT]

The compact comparison below distinguishes the principal observing products. A common orbit or a larger mirror does not make the instruments interchangeable.

| Program or family | Characteristic measurement | Principal scientific contribution |
|---|---|---|
| Hubble / Webb | Shorter-wavelength imaging and spectra / cold infrared observations | Complementary investigations of galaxies, stars and planetary systems |
| Euclid / Roman | Wide-field surveys | Statistical populations, cosmic structure and repeated survey observations |
| Gaia / TESS / CHEOPS / PLATO | Astrometry, photometry and stellar/planetary variability | Stellar context, transit discovery and planetary-system characterization |
| Chandra / XMM-Newton / XRISM | X-ray images and spectra | Hot plasma, compact objects and energetic environments |
| Fermi / SVOM / Einstein Probe | Gamma-ray or X-ray sources and transients | Energetic events, discovery and coordinated follow-up |
| IXPE / XPoSat | X-ray polarization | Additional constraints on magnetic fields and source geometry |
| Laser Interferometer Space Antenna (LISA) | Planned gravitational-wave measurement | A different physical messenger from electromagnetic astronomy |

ESA's LISA architecture uses three spacecraft in a heliocentric formation with nominal 2.5-million-km separations to measure gravitational waves through laser interferometry. NASA supplies contributions to the international effort. This is a developing observatory concept with a distinct measurement band defined by gravitational-wave frequency; the lasers are the measurement system, not the astronomical signal being observed. [@LISA]

## 28.3 Solar science, heliophysics and the space environment {#science-solar-portfolio}

Solar missions combine images and spectra with direct measurements of plasma, energetic particles and magnetic fields. The scientific problem is to connect conditions at the Sun with structures moving through space and their interactions with planets. A local plasma measurement and an image of the solar atmosphere supply different pieces of that connection. [@PARKER; @SOLARORBITER; @SOHO]

The Solar and Heliospheric Observatory (SOHO), an ESA–NASA mission in the Sun–Earth L1 environment, established a long solar-observing record. NASA's Solar Dynamics Observatory (SDO) supplies detailed time histories from geosynchronous Earth orbit. India's Aditya-L1 combines solar remote sensing and in-situ investigations around Sun–Earth L1. China's Advanced Space-based Solar Observatory (ASO-S, Kuafu-1) adds coordinated solar magnetic-field, flare and eruption observations from Earth orbit. These records support related research without all being identical operational warning services. [@SOHO; @SDO; @ADITYA; @ASOS]

Parker Solar Probe approaches the Sun to sample its environment directly. Its December 2024 close encounter reached roughly 6.1 million km above the visible solar surface, a distance reference different from distance to the Sun's center. Solar Orbiter, an ESA mission with NASA participation, combines remote imaging and local measurements on a trajectory enabling views outside the familiar near-ecliptic perspective. The missions' significance is the link between the origin of solar structures and their measured evolution, rather than a record distance alone. [@PARKER; @SOLARORBITER]

NASA's Interstellar Mapping and Acceleration Probe (IMAP) architecture uses Sun–Earth L1 to connect energetic-particle sampling with energetic-neutral-atom views of the heliosphere. The joint ESA–CAS Solar wind Magnetosphere Ionosphere Link Explorer (SMILE) combines remote observations of Earth's magnetic interaction with local solar-wind measurements. These different perspectives link solar input, the surrounding heliosphere and Earth's response. [@IMAP; @SMILE]

Research findings feed models and forecast systems, but science access, instrument availability, latency and continuity determine operational usefulness. Space-weather services in Chapter 20 combine such measurements with other monitoring and prediction infrastructure. A mission can make important scientific contributions even when it is not designed as the sole continuous warning source.

## 28.4 Mars, Mercury and Venus {#science-terrestrial-planets}

### Mars as an observing and communications system

Mars science combines orbiters, rovers, landers, relays and ground laboratories. NASA's Mars Reconnaissance Orbiter (MRO) supplies high-resolution imaging, sounding and atmospheric observations; its High Resolution Imaging Science Experiment (HiRISE) instrument provides detailed local context. Mars Atmosphere and Volatile Evolution (MAVEN) addresses atmospheric escape and the interaction with the solar environment. ESA's Mars Express and ExoMars Trace Gas Orbiter (TGO) supply different atmospheric and surface measurements. The United Arab Emirates' Emirates Mars Mission, Hope, adds a different atmospheric sampling strategy. [@MRO; @MAVEN; @MARSEXPRESS; @EXOMARS; @HOPE]

Curiosity, NASA's Mars Science Laboratory rover, investigates past environments and habitability at Gale crater. Perseverance, the Mars 2020 rover, investigates Jezero crater and seals selected samples for possible later recovery. The scientific distinction is between measuring a rock in place and preserving a documented sample for laboratories on Earth. NASA's InSight, whose surface mission ended in 2022, contributed seismic evidence about the interior from one stationary site. These are complementary observing strategies, not successive models of one interchangeable rover. [@CURIOSITY; @MARSROVER; @INSIGHT]

China's Tianwen-1 mission combined an orbiter, lander and Zhurong rover, expanding the national planetary architecture through Mars arrival and landing in 2021. The China National Space Administration (CNSA) and industrial/research teams occupy different program and technical roles. Zhurong's demonstrated surface measurements should be distinguished from a fresh claim that it is currently traversing the surface. India's Mars Orbiter Mission supplies another historical national entry into Mars exploration; its contribution belongs to the mission record rather than an assumed current relay inventory. [@S30; @CNSACN; @ISROBUS]

Orbiters can also relay data from surface missions, giving them operational value beyond their own instrument results. Actual relay availability depends on spacecraft health, interfaces and scheduling, so an old list of Mars orbiters is not a common-date service inventory. Proposed NASA–ESA Mars Sample Return (MSR) architectures must connect collection, ascent, orbital transfer, Earth return and controlled receiving. ESA's Rosalind Franklin rover design addresses another scientific niche through access to subsurface material. Their scope and development decisions require current program evidence; cached Perseverance samples have not thereby been returned to Earth. [@MARSRELAY; @MSR; @ROSALIND]

JAXA's Martian Moons eXploration (MMX) design targets the Martian moons, including sample return from Phobos. The scientific objective concerns the moons' origins and evolution, and the returned material would have a different provenance from a sealed Mars-surface sample. A national sample-return capability does not imply that every target requires the same collection or protection architecture. [@MMX]

### Mercury and Venus

BepiColombo is an ESA–JAXA Mercury mission launched in 2018. Its architecture combines ESA's Mercury Planetary Orbiter (MPO), emphasizing the planet, and JAXA's Mercury Magnetospheric Orbiter, named Mio, emphasizing the magnetic and plasma environment. The two investigations connect surface, interior and space environment through different instruments and orbital designs. Cruise, planetary flybys, arrival and science commissioning are separate milestones; the mission's objectives alone do not establish its current orbital phase. [@BEPICOLOMBO]

Venus offers a contrasting atmosphere, surface and evolutionary history. JAXA's Akatsuki contributed atmospheric observations from a Venus-orbiting architecture. NASA's Deep Atmosphere Venus Investigation of Noble gases, Chemistry, and Imaging (DAVINCI) concept emphasizes atmospheric composition and a descent profile; Venus Emissivity, Radio science, InSAR, Topography, and Spectroscopy (VERITAS) emphasizes orbital geophysics and radar mapping. Here InSAR means interferometric synthetic aperture radar. ESA's EnVision adds a complementary Venus orbital investigation. These selected/developing mission concepts address different parts of the planet and should not be counted as an already operating new fleet. [@AKATSUKI; @VENUSPROGRAMS; @ENVISION]

## 28.5 Giant planets, ocean worlds and distant exploration {#science-outer-planets}

The outer solar system connects giant-planet formation, magnetospheres, icy-moon geology and possible subsurface oceans. NASA's Juno established close Jupiter observations of the atmosphere, gravity and magnetic environment from a highly elliptical polar architecture. The Cassini–Huygens mission, a NASA–ESA–Italian collaboration ending in 2017, supplied a long Saturn-system record and the Huygens descent to Titan. Those scientific legacies remain important independently of whether a spacecraft is currently returning observations. [@JUNO; @CASSINI]

Europa Clipper, launched in October 2024, is NASA's Jupiter-system mission designed for approximately 50 close Europa encounters. Its radar, imaging, composition, thermal, magnetic and plasma measurements investigate the moon's ice shell, ocean and habitability. It orbits Jupiter for the encounter campaign rather than becoming a continuously low Europa orbiter. NASA's Jet Propulsion Laboratory (JPL), Johns Hopkins Applied Physics Laboratory (APL) and instrument teams have distinct development, integration and investigation roles. [@CLIPPER; @JHUAPL]

ESA's Jupiter Icy Moons Explorer (Juice), launched in 2023, studies Jupiter and its large icy moons through flybys and a planned final orbit around Ganymede. International instrument contributions broaden the investigation of the moons' interiors and environments. Clipper's Europa focus and Juice's broader icy-moon/Ganymede architecture supply complementary context for ocean-world science. Their future destination objectives are different evidence from completed cruise maneuvers or accepted science operations. [@JUICE]

NASA's Dragonfly mission design uses an eight-rotor lander to move between sites on Titan, combining local sampling with measurements of chemistry, geology and environmental conditions. APL leads the mission for NASA. Its radioisotope-powered architecture addresses a destination where sunlight is weak and surface mobility has a different meaning from wheeled Mars exploration. The aim is to investigate prebiotic chemistry and habitability, not to promise a life-detection result. [@DRAGONFLY; @MMRTG; @JHUAPL]

New Horizons returned close observations of Pluto in 2015 and the Kuiper Belt object Arrokoth in 2019. Voyager 1 and Voyager 2 combined historic outer-planet encounters with later measurements beyond the heliopause. Interstellar-space measurements in this context do not mean the spacecraft have passed every gravitationally associated part of the solar system. Sparse power, communications and encounter opportunities make their observations particularly valuable, while present instrument availability requires its own dated record. [@NEWHORIZONS; @VOYAGER]

## 28.6 Small bodies, returned material and planetary defense {#science-small-body-portfolio}

Asteroids and comets preserve evidence about early material, collisions and volatile transport. Missions can map an object, encounter several objects, disturb its surface or return material. The most useful comparison identifies the target, measurement and sample context rather than treating every small-body mission as a mining or defense project. [@OSIRISREX; @HAYABUSA2; @LUCY; @PSYCHE]

NASA's Origins, Spectral Interpretation, Resource Identification, and Security–Regolith Explorer (OSIRIS-REx) returned Bennu material to Earth in September 2023. NASA reported approximately 121.6 g after final collection accounting in February 2024. JAXA's Hayabusa2 returned about 5.4 g from Ryugu in December 2020. Those are recovered laboratory sample masses, not total spacecraft payload or the full amount disturbed at the asteroid. Curated material supports multiple techniques and future investigations that the original spacecraft could not carry. [@OSIRISREX; @OSIRISSAMPLE; @HAYABUSA2; @HAYASAMPLE; @CURATION]

The reused OSIRIS spacecraft's Apophis Explorer extension, OSIRIS-APEX, targets a different encounter investigation rather than another planned sample return. China's Tianwen-2 architecture combines sample-return objectives at the near-Earth asteroid Kamoʻoalewa with later small-body exploration. NASA's Lucy follows a multiple-encounter architecture toward Jupiter Trojan asteroids, while Psyche targets a metal-rich main-belt asteroid. These mission names denote distinct scientific strategies; their encounter schedules and present funding require dated mission records. [@APEX; @TIANWEN; @LUCY; @PSYCHE]

Planetary defense adds discovery, orbit determination, characterization and possible response. NASA's Double Asteroid Redirection Test (DART) struck Dimorphos in September 2022 and measurably shortened its period around Didymos; neither body threatened Earth. ESA's Hera is the follow-up investigation designed to characterize the system and the impact outcome. Near-Earth Object Surveyor (NEO Surveyor) is an infrared survey architecture intended to improve discovery and characterization, a different task from deflecting a known target. [@DARTRES; @HERA; @NEOSURVEYOR]

| Program | Target or measurement | Distinguishing result or objective |
|---|---|---|
| OSIRIS-REx | Bennu | Returned sample with mapped collection context |
| Hayabusa2 | Ryugu | Returned material and an extended spacecraft-mission lineage |
| Tianwen-2 | Kamoʻoalewa and later exploration | Chinese small-body sampling and onward-investigation architecture |
| Lucy / Psyche | Trojan populations / metal-rich asteroid | Comparative encounters / detailed investigation of one unusual body |
| DART / Hera | Didymos–Dimorphos system | Demonstrated impact and designed follow-up characterization |
| NEO Surveyor | Near-Earth object population | Planned infrared discovery and characterization capability |

Defense effectiveness depends on warning time, orbital knowledge, target properties and response options. A successful kinetic-impact experiment establishes evidence for one configuration; it does not eliminate the discovery problem or demonstrate the same outcome for every asteroid.

## 28.7 Lunar science and its exploration connections {#science-lunar-portfolio}

The Moon supports orbital mapping, local field measurements, geophysics and sample return within much shorter travel times than most planetary targets. NASA's Lunar Reconnaissance Orbiter (LRO) supplies a major mapping and environmental record. India's Chandrayaan-2 orbiter and Chandrayaan-3 surface mission contribute different measurement perspectives; Chandrayaan-3's August 2023 landing is a demonstrated milestone separate from the lifetime of each instrument. [@LRO; @ISROBUS; @CHANDRAYAAN3]

South Korea's Danuri lunar orbiter and JAXA's Smart Lander for Investigating Moon (SLIM) add other observing and surface-access approaches. SLIM's January 2024 landing demonstrated precision-landing technology alongside local science; an orbiter's mapping campaign and a lander's site measurements provide different evidence. [@DANURI; @SLIM]

China's Chang'e program progresses across orbiters, landers, rovers, relays and sampling. Chang'e-5 returned near-side samples in 2020; Chang'e-6 returned approximately 1.94 kg of far-side material in June 2024 with Queqiao-2 relay support. The scientific distinction is access to a different geologic context, not simply another national landing. Commercial delivery and internationally contributed instruments can broaden the available sites and measurements. Detailed lunar campaigns, infrastructure and political partnerships belong to Part IX. [@LUNAR; @S31; @LUNARDELIVERY]

Relays, navigation references, landing maps and ground communications are enabling scientific infrastructure. Their development can benefit later crews and commercial services, but an instrument delivery, a sustained relay and a resource-extraction business establish different capabilities. This is where the science portfolio connects to the wider exploration economy without every scientific mission becoming a commercial demonstration.

## 28.8 Instruments, protection, curation and data access {#science-evidence-access}

A payload turns a scientific question into a measurement: cameras supply spatial context, spectrometers constrain composition, radar and gravity investigations reveal structure, and local particle or field instruments characterize an environment. Combining instruments helps distinguish competing explanations. Scientific leadership can sit at a university or laboratory, with a contractor building the spacecraft and a separate institution operating a detector or processing pipeline. Calibration, uncertainty and observation geometry accompany the final product. [@WEBBINST; @WEBBCAL; @CLIPPER; @PDS]

Planetary protection addresses biological contamination of other worlds and, for relevant return missions, protection of Earth. NASA's Office of Planetary Protection and the Committee on Space Research (COSPAR) policy framework distinguish requirements by target and mission type. Forward contamination can compromise both an environment and the interpretation of future measurements; backward-contamination controls concern potentially hazardous returned material. These requirements differ from orbital-debris mitigation and from preserving a sample's chemical cleanliness. [@PLANETPROTECT; @COSPARPP]

Sample curation preserves identity, collection context, custody and contamination knowledge. Asteroid and lunar samples can support later instruments and new questions, giving a small recovered mass enduring value. Mars return concepts add different biological and receiving-facility issues; a sealed rover tube is one element, not a completed Earth-return and curation system. NASA Johnson Space Center's astromaterials organization and international partner laboratories supply different parts of that infrastructure. [@CURATION; @MSR]

Readers can follow many investigations beyond a press release through the archives below. Access rules, proprietary periods and processing levels vary; a dataset's existence does not imply every result is immediately public.

| Archive or portal | Responsible institution | What to look for |
|---|---|---|
| Planetary Data System (PDS) | NASA and discipline nodes | Planetary observations, calibration, geometry, labels and supporting documentation |
| Mikulski Archive for Space Telescopes (MAST) | STScI | Hubble, Webb, TESS and other mission products and documentation |
| High Energy Astrophysics Science Archive Research Center (HEASARC) | NASA | High-energy mission data, analysis support and catalogs |
| ESASky and mission archives | ESA | Cross-mission astronomy discovery and links to instrument products |
| Data Archives and Transmission System (DARTS) | JAXA's Institute of Space and Astronautical Science (ISAS) | Japanese space-science observations and mission resources |

Use the observation identifier, instrument/mode, acquisition time, calibration or pipeline version and publication reference to trace a scientific claim. Raw measurements, calibrated observations, derived maps and catalog inferences are different evidence. Archives and retained samples let later researchers test interpretations and connect missions across decades, extending their value long after a flight campaign ends. [@PDS; @MAST; @HEASARC; @ESASKY; @DARTS]

## Summary

Space science is a portfolio of complementary measurements. Observatories connect wavelength, field of view and time coverage to astrophysical questions; solar missions connect remote structures to local plasma; planetary missions combine global context, local access and returned material. Major programs matter for the scientific gap they fill and the evidence they leave behind. Identify the target, instrument, responsible team, demonstrated phase and accessible data or samples; keep future objectives separate from completed results and preserve the context needed to evaluate each claim.
