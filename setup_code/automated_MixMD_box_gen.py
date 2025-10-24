import numpy as np
import re
from argparse import ArgumentParser, FileType
import pandas as pd
import subprocess
from subprocess import DEVNULL
import shutil
import os
import box_gen_functions

parser = ArgumentParser(epilog='''This is to energy values wrt frame ''')

parser.add_argument('-li', '--leap_input', dest='leap_input', nargs='?', type=FileType('r'),
                    help='''Input file for tleap ''')

parser.add_argument('-probe', '--probe_name', dest='probe_name', nargs='?', type=str,
                    help=''' Choosing a probe name such as EOH, ACN, or IPA ''')

#parser.add_argument('-c', '--concentration', dest='concentration', nargs='?', type=float,
#                    help=''' Setting up a concentration value''')

opt = parser.parse_args()

def run_tleap_fix_water_probe_ratio():
    """

    :return:
    """
    str_leap_inputfile = box_gen_functions.file_to_str(opt.leap_input.name)
    tmp_tleap_string = str_leap_inputfile
    print(tmp_tleap_string)
    print("--------------------")
    run_dir = os.getcwd()

    if os.path.isfile(run_dir + "/leap.log"):
        os.remove(run_dir + "/leap.log")

    cmd_tleap_run = "tleap -f " + opt.leap_input.name

    tleap_run = subprocess.Popen(cmd_tleap_run, shell=True, cwd=run_dir, stdout=DEVNULL)
    tleap_run.wait()

    str_leap_logfile = box_gen_functions.file_to_str(run_dir + "/leap.log")
    print("tleap return code = ",tleap_run.returncode)
    if tleap_run.returncode == 0:
        tmp_tleap_string = box_gen_functions.check_ions_neutralization(str_leap_inputfile, str_leap_logfile)
        print(tmp_tleap_string) 
    # This function will run tleap with the given input file and
    # parse the leap.log file to compute the water-to-probe ratio.
    water_probe_ratio = box_gen_functions.run_tleap_and_output_ratio(tmp_tleap_string)
    print("water_probe_ratio ", water_probe_ratio)

    # This function will use the water-probe ratio and adjust the number of water molecules to match
    # the desired ratio.
    box_gen_functions.fix_probe_to_water_ratio(water_probe_ratio, tmp_tleap_string, opt.probe_name)

    return None


run_tleap_fix_water_probe_ratio()

