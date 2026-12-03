# Chapter 6. Navigation and timing programs

## Overview

Satellite navigation supplies position, velocity and precise time to transport, surveying, telecommunications, finance and military operations. GPS, BeiDou, Galileo and GLONASS provide global services, supplemented by regional constellations, correction networks and terrestrial references. Their significance comes from the many systems that use a common position or clock as an input, including users who never see a navigation display.

## 6.1 Global and regional navigation constellations {#which-constellation-does-a-receiver-use}

Global navigation satellite system (GNSS) is the general term for these constellations. Multi-constellation receivers can combine observations from several systems, improving the availability of usable signals. GPS has a particularly large civil and military installed base. BeiDou and Galileo give China and Europe independently governed global services, while GLONASS supplies Russia’s global capability. These systems provide both public services and more restricted capabilities for authorized users. [@GNSS; @S47; @S30; @GPSMOD]

| Name in a briefing | Who provides it and what the name tells you |
| ----------------------- | ------------------------------------------------------------- |
| GPS | The U.S. Space Force operates the global navigation and timing service. Its public signals underpin extensive civil use, while military modernization supports authorized users. [@GPSORB; @GNSS; @S5] |
| BeiDou (BDS) | China provides the BeiDou Navigation Satellite System. Its 2022 space white paper records completion and commissioning of the third-generation system, BDS-3, in 2020. An older regional-service description can therefore understate the geographical scope. [@S30; @GNSS] |
| Galileo | The European Union owns Galileo. The EU Agency for the Space Programme manages service provision, and the European Space Agency contributes to system development. A Galileo service notice and a spacecraft development announcement can consequently come from different institutions. [@S47] |
| GLONASS | Russia provides the Global Navigation Satellite System. GLONASS abbreviates the Russian name *Globalnaya navigatsionnaya sputnikovaya sistema*. It is a separate global constellation that a suitably equipped receiver can use alongside GPS. [@GNSS] |

India’s Navigation with Indian Constellation (NavIC) serves India and its surrounding region. Japan’s Quasi-Zenith Satellite System (QZSS) provides regional positioning signals and augmentation services. In a receiver brochure, support for either name is worth reading alongside the geographic service area and the receiver model. A feature intended for use in Japan may have little bearing on a customer buying the same model elsewhere. [@GNSS; @NAVIC]

## 6.2 Applications and strategic dependence {#applications-and-strategic-dependence}

Transport uses navigation for routes, situational awareness and coordinated movement. Surveying and mapping require accurate, repeatable positions. Telecommunications and other distributed infrastructure use timing to synchronize equipment and records. Military users combine these services with weapons, platforms and command systems. The same constellation thus supports both visible navigation applications and less visible infrastructure dependencies. [@GPSAPP; @S5; @GPSMOD]

GPS’s medium Earth orbit architecture places satellites near 20,200 km altitude with a baseline of 24 slots in six planes. Broad visibility allows users across the globe to receive signals from multiple spacecraft. Control stations maintain the system’s orbital and timing information, while receiver capabilities determine which signals and services a user can exploit. [@GPSORB; @GPSMOD]

## 6.3 Augmentation and alternative timing {#what-does-the-customer-buy}

Once a receiver has a navigation signal, its user may still need better accuracy or a timely alert about signal quality. Consider the Wide Area Augmentation System (WAAS), operated by the U.S. Federal Aviation Administration. Reference stations at surveyed locations monitor GPS signals. The service broadcasts corrections and information about whether users can rely on those signals. For an aircraft using an approved approach, timely notice that a signal should be excluded is part of the service. A WAAS receiver still uses GPS. Counting WAAS as another independent global constellation would count the underlying navigation service twice. [@WAAS]

Trimble CenterPoint RTX (Real-Time eXtended) supplies commercial corrections for compatible receivers, supporting precise positioning applications. Its role is to improve a position derived from satellite observations. Terrestrial time broadcasts provide another kind of resource. The U.S. National Institute of Standards and Technology operates WWVB, a radio time and frequency service. Independent clocks and terrestrial references are important where uninterrupted timing must continue through satellite reception problems. [@RTX; @NISTTIME]

## 6.4 Modernization, interference and resilience {#what-has-been-modernized}

GPS modernization spans spacecraft, ground control and receivers. GPS III is a spacecraft generation acquired through U.S. Space Systems Command. M-code, meaning military code, supports authorized military users and requires compatible equipment. The significance of modernization is the usable service across this whole chain, including the signals and receiver population able to employ them. [@S5; @GPSMOD]

Resilient positioning, navigation and timing requires several complementary measures. Multiple constellations increase signal choices, monitoring can identify degraded reception, and independent sensors or clocks can sustain some functions through outages. Jamming interferes with reception, while spoofing introduces misleading signals. The appropriate backup depends on whether the user needs continuous position, navigation or time and how long an interruption must be tolerated. [@GPSMOD; @GPSAPP; @NISTTIME; @DIA]

## Summary

Global navigation constellations provide widely shared infrastructure for position and time. Regional systems and augmentation add coverage, accuracy or integrity for particular users. Modernization strengthens the signals, control networks and receivers that deliver those services. Their broad economic and military use makes interference monitoring and independent continuity measures strategically important.
