"""
normalscan_freq2
~~~~~~~~~~~~~~~~
normalscan on the site's second common mode frequency (COMMON_MODE_FREQ_2, 12-13 MHz).

:copyright: 2026 SuperDARN Canada
"""

import borealis_experiments.superdarn_common_fields as scf
from utils.experiment_prototype import ExperimentPrototype


class NormalscanFreq2(ExperimentPrototype):
    cpid = 150

    def __init__(self, **kwargs):
        """
        No kwargs. Frequency is the site's COMMON_MODE_FREQ_2.
        """
        super().__init__()

        self.add_slice(
            {  # slice_id = 0, there is only one slice.
                "pulse_sequence": scf.SEQUENCE_7P,
                "tau_spacing": scf.TAU_SPACING_7P,
                "pulse_len": scf.PULSE_LEN_45KM,
                "num_ranges": scf.STD_NUM_RANGES,
                "first_range": scf.STD_FIRST_RANGE,
                "intt": scf.INTT_MS,  # duration of an integration, in ms
                "beam_angle": scf.STD_BEAM_ANGLES,
                "rx_beam_order": scf.STD_BEAM_ORDER,
                "tx_beam_order": scf.STD_BEAM_ORDER,
                "scanbound": scf.STD_SCANBOUND,
                "freq": scf.COMMON_MODE_FREQ_2,  # kHz
                "acf": True,
                "xcf": True,  # cross-correlation processing
                "acfint": True,  # interferometer acfs
                "wait_for_first_scanbound": False,
            }
        )
