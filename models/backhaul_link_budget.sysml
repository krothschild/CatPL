package BackhaulLinkBudget {
    private import ScalarValues::Real;

    part def Radio {
        attribute txPower_dBm : Real;
        attribute threshold_dBm : Real;
    }
    part def Antenna {
        attribute gain_dBi : Real;
    }
    part def Path {
        attribute fspl_dB : Real;
        // water vapor plus miscellaneous losses
        attribute otherLoss_dB : Real;
    }

    part def BackhaulLink {
        part txRadio : Radio;
        part rxRadio : Radio;
        part txAntenna : Antenna;
        part rxAntenna : Antenna;
        part path : Path;
        attribute rxPower_dBm : Real =
            txRadio.txPower_dBm
            + txAntenna.gain_dBi
            + rxAntenna.gain_dBi
            - path.fspl_dB
            - path.otherLoss_dB;
        attribute margin_dB : Real =
            rxPower_dBm - rxRadio.threshold_dBm;
    }

    requirement def FadeMarginRequirement {
        doc /* The 4096-QAM tier shall retain at least
               the fade margin needed for 99.99 %
               availability (ITU-R P.530;
               Worked Example 17.3). */
        subject link : BackhaulLink;
        attribute requiredMargin_dB : Real;
        require constraint {
            link.margin_dB >= requiredMargin_dB
        }
    }

    part hop23GHz : BackhaulLink {
        part :>> txRadio {
            attribute :>> txPower_dBm = 17.0;
        }
        part :>> rxRadio {
            attribute :>> threshold_dBm = -51.0;
        }
        part :>> txAntenna {
            attribute :>> gain_dBi = 41.0;
        }
        part :>> rxAntenna {
            attribute :>> gain_dBi = 41.0;
        }
        part :>> path {
            attribute :>> fspl_dB = 129.2;
            attribute :>> otherLoss_dB = 1.6;
        }
    }

    requirement tier4096Margin : FadeMarginRequirement {
        subject :>> link = hop23GHz;
        attribute :>> requiredMargin_dB = 18.3;
    }

    satisfy tier4096Margin by hop23GHz;
}
