#!/usr/bin/python

"""
cyp_noise_scan
~~~~~~~~~~~~~~
Modified twofsound using cfs_range instead of static operating frequencies. Alternates transmitting
between two different frequency ranges.

Spectrum data collected by CFS can be used to select optimum operating frequencies.

:copyright: 2026 SuperDARN Canada
"""

import copy

from utils.experiment_prototype import ExperimentPrototype
import borealis_experiments.superdarn_common_fields as scf


class cyp_noise_scan_2(ExperimentPrototype):
    cpid = 3750

    def __init__(self, **kwargs):

        # Change freq ranges as needed
        freq_range_1 = [13620, 13820] 
        freq_range_2 = [15650, 15950]

        slice_1 = {  # slice_id = 0, the first slice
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
            "cfs_range": freq_range_1,  # kHz
            "acf": True,
            "xcf": True,  # cross-correlation processing
            "acfint": True,  # interferometer acfs
        }

        slice_2 = copy.deepcopy(slice_1)
        slice_2["cfs_range"] = freq_range_2   # kHz

        super().__init__(comment_string="Cyprus 2-freq spectrum test with cfs")

        self.add_slice(slice_1)

        self.add_slice(slice_2, interfacing_dict={0: "SCAN"})
