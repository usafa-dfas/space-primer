# Chapter 6. Navigation and timing programs

## Overview

Navigation programs supply three related services. They provide a position, help moving between places, and a common time reference. A constellation broadcasts signals, an operator maintains them, and a receiver determines what the user can obtain. Global and regional systems, corrections, and independent timing services fit at different points in that chain.

A telecom operator asks for a “GPS alternative.” A surveyor requests the same thing. The operator may already know exactly where its antenna sits and need a time reference to synchronize equipment. The surveyor may need coordinates accurate enough to return to the same boundary marker. The U.S. Global Positioning System (GPS) serves both through its broadcasts. The phrase *positioning, navigation, and timing* (PNT) names three jobs. A substitute that keeps a clock on time can satisfy one customer while leaving the other without a position. [@GPSAPP; @NISTTIME]

## 6.1 Which constellation does a receiver use?

*Global navigation satellite system* (GNSS) is the family name. When a phone reports a position, its receiver may have used signals from several constellations for that one fix. The provider of the map displayed on the phone can be a different company again. A procurement document that specifies GPS identifies one system. A specification for a multi-constellation GNSS receiver leaves open which signals the device supports. [@GNSS; @GPSAPP]

| Name in a briefing | Who provides it and what the name tells you |
| ----------------------- | ------------------------------------------------------------- |
| GPS | The U.S. Space Force operates GPS in medium Earth orbit at approximately 20,200 km altitude. Its baseline constellation has 24 slots in six orbital planes. Extra spacecraft can be in service beyond that design figure. [@GPSORB; @GNSS; @S5] |
| BeiDou (BDS) | China provides the BeiDou Navigation Satellite System. Its 2022 space white paper records completion and commissioning of the third-generation system, BDS-3, in 2020. An older regional-service description can therefore understate the geographical scope. [@S30; @GNSS] |
| Galileo | The European Union owns Galileo. The EU Agency for the Space Programme manages service provision, and the European Space Agency contributes to system development. A Galileo service notice and a spacecraft development announcement can consequently come from different institutions. [@S47] |
| GLONASS | Russia provides the Global Navigation Satellite System. GLONASS abbreviates the Russian name *Globalnaya navigatsionnaya sputnikovaya sistema*. It is a separate global constellation that a suitably equipped receiver can use alongside GPS. [@GNSS] |

India’s Navigation with Indian Constellation (NavIC) serves India and its surrounding region. Japan’s Quasi-Zenith Satellite System (QZSS) provides regional positioning signals and augmentation services. In a receiver brochure, support for either name is worth reading alongside the geographic service area and the receiver model. A feature intended for use in Japan may have little bearing on a customer buying the same model elsewhere. [@GNSS; @NAVIC]

## 6.2 What does the customer buy?

Once a receiver has a navigation signal, its user may still need better accuracy or a timely alert about signal quality. Consider the Wide Area Augmentation System (WAAS), operated by the U.S. Federal Aviation Administration. Reference stations at surveyed locations monitor GPS signals. The service broadcasts corrections and information about whether users can rely on those signals. For an aircraft using an approved approach, timely notice that a signal should be excluded is part of the service. A WAAS receiver still uses GPS. Counting WAAS as another independent global constellation would count the underlying navigation service twice. [@WAAS]

A survey crew might instead buy access to Trimble CenterPoint RTX (Real-Time eXtended), a commercial correction service for compatible receivers. Here the company sells the information needed to refine a GNSS position. A customer comparing that offer with a timing backup should ask what happens when the receiver loses its satellite observations. A correction subscription and an independent time broadcast address different problems. The U.S. National Institute of Standards and Technology, for example, operates WWVB, the call sign of a terrestrial radio station that broadcasts time and frequency information. [@RTX; @NISTTIME]

## 6.3 What has been modernized?

In January 2026 U.S. Space Systems Command described preparations for a GPS III launch. The Roman numeral labels the spacecraft generation. **M-code** means military code, a GPS signal for authorized military users. The space segment must broadcast the signal, the control segment must support it, and fielded user equipment must be able to receive it. An announcement about a spacecraft consequently dates a different event from a receiver entering use. [@S5; @GPSMOD]

That distinction matters in a service-interruption report. If independent receivers in an area lose satellite signals, a second display connected to the same antenna offers little additional evidence. If a clock continues to keep time after its receiver loses the signal, the clock may be carrying forward its previous reference. A useful report identifies the affected function, the source it normally uses, and how long the user could continue the job. This gives “resilient PNT” a meaning that can be checked against the customer’s requirement. [@GPSAPP; @NISTTIME]

## Summary

A global constellation supplies a reference. Augmentation improves a specified use of that reference, and a terrestrial time source can serve a clock independently. When assessing a modernization or a backup, identify the function the customer needs, the receiver it has, and the event that demonstrates usable service.
