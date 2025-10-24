import numpy as np
import re
from argparse import ArgumentParser, FileType
import pandas as pd
import matplotlib.pyplot as plt
import subprocess
from subprocess import DEVNULL
import shutil
import os


def file_to_str(filepath):
    """

    :param filepath: filename (path included)
    :return: content as string
    """
    with open(filepath) as file:
        content = file.read()

    return content


def str_to_file(content_str, filename):
    """

    :param content_str: receives content as string.
    :param filename:
    :return: writes file in same directory with content in it.
    """
    with open(filename, 'w') as file:
        file.write(content_str)
    #
    return filename

def switch_Na_to_Cl_or_viceversa(str_leap_input_file):

    tmp_tleap_string = ""

    reg_for_Na_or_Cl_search = re.compile("(addions|addIons|AddIons)[\s\S]+?Na\+|Cl-")

    reg_for_Na = re.compile("(addions|addIons|AddIons)[\s\S]+?(Na\+)")
    reg_for_Cl = re.compile("(addions|addIons|AddIons)[\s\S]+?(Cl\-)")

    if reg_for_Na_or_Cl_search.match is not None and re.search(reg_for_Na, str_leap_input_file):

        tmp_tleap_string = re.sub(reg_for_Na_or_Cl_search, '\\1 {}'.format("Cl-"), str_leap_input_file)
        print("<-----MESSAGE -----> The Na+ has been switched with Cl- to neutralize "
              "the protein because protein is positively charged")

    if reg_for_Na_or_Cl_search.match is not None and re.search(reg_for_Cl, str_leap_input_file):

        tmp_tleap_string = re.sub(reg_for_Na_or_Cl_search, '\\1 {}'.format("Na+"), str_leap_input_file)
        print("<-----MESSAGE -----> The Cl- has been switched with Na+ to neutralize "
              "the protein because protein is nagatively charged")

    print(tmp_tleap_string)


'''def switch_Na_to_Cl_or_viceversa(tleap_script):
    tmp_tleap_string = tleap_script

    # Regular expressions to match relevant lines and ions
    reg_for_Na_or_Cl_search = re.compile(r"(addions|addIons|AddIons)[\s\S]+?(Na\+|Cl\-)")
    reg_for_Na = re.compile(r"(addions|addIons|AddIons)[\s\S]+?Na\+")
    reg_for_Cl = re.compile(r"(addions|addIons|AddIons)[\s\S]+?Cl\-")

    # Check for Na+ or Cl- presence in the script
    if reg_for_Na_or_Cl_search.search(tleap_script):
        if reg_for_Na.search(tleap_script):
            # Replace Na+ with Cl- if Na+ is found
            tmp_tleap_string = re.sub(reg_for_Na_or_Cl_search, r'\1 Cl-', tleap_script)
            print("<-----MESSAGE -----> The Na+ has been switched with Cl- to neutralize "
                  "the protein because protein is positively charged")

        elif reg_for_Cl.search(tleap_script):
            # Replace Cl- with Na+ if Cl- is found
            tmp_tleap_string = re.sub(reg_for_Na_or_Cl_search, r'\1 Na+', tleap_script)
            print("<-----MESSAGE -----> The Cl- has been switched with Na+ to neutralize "
                  "the protein because protein is negatively charged")

    return tmp_tleap_string
'''

def check_ions_neutralization(leap_input_file, leap_log_content):
    """
    This function will search for a string to identify
    whether already-mentioned Na+ or Cl- neutralizes or not.
    :return:
    """

    tmp_tleap_string = leap_input_file

    str_to_search = "addIons: 1st Ion & target unit have charges of the same sign"

    if str_to_search in leap_log_content:
        tmp_tleap_string = switch_Na_to_Cl_or_viceversa(leap_input_file)

    return tmp_tleap_string

def calc_ratio(leap_log_content):
    """
    This function will fetch the number of probe molecules added and
    then compute the ratio to ensure the correct concentration for MixMD.

    :param leap_log_content: content of leap.log file.
    :return:
    """

    regex_pattern_for_probe_numbers = re.compile("solvateshell[\s\S]+?Added\s+?(\d+?)\s+?residues")
    regex_pattern_for_water_numbers = re.compile("solvatebox[\s\S]+?Added\s+?(\d+?)\s+?residues")

    probe_numbers, water_numbers = 0.0, 0.0

    if (re.search(regex_pattern_for_probe_numbers, leap_log_content)):
        probe_numbers = re.search(regex_pattern_for_probe_numbers, leap_log_content).group(1)
    else:
        print("solvateshell command not found in leap.log")

    if (re.search(regex_pattern_for_water_numbers, leap_log_content)):
        water_numbers = re.search(regex_pattern_for_water_numbers, leap_log_content).group(1)
    else:
        print("solvatebox command not found in leap.log")

    # print(water_numbers, probe_numbers)
    ratio = round(float(water_numbers) / float(probe_numbers),4)
    print(water_numbers,probe_numbers)
    return water_numbers,probe_numbers,ratio


def run_tleap_and_output_ratio(str_leap_input_file):
    """

    :param leap_input_file:
    :return:
    """
    run_dir = os.getcwd()

    if os.path.isfile(run_dir + "/leap.log"):
        os.remove(run_dir + "/leap.log")

    ratio = None

    filename = str_to_file(str_leap_input_file, "tmp_leap_inputfile")
    # Now run bash script command in that directory
    cmd_tleap_run = "tleap -f " + str(filename)
    print(cmd_tleap_run)
    
    tleap_run = subprocess.Popen(cmd_tleap_run, shell=True, cwd=run_dir, stdout=DEVNULL)
    tleap_run.wait()
    print("tleap return code=",tleap_run.returncode)
    if tleap_run.returncode == 0:
        print("going to the loop")
        leap_log_content = file_to_str(run_dir + "/leap.log")
        water_numbers,probe_numbers,ratio = calc_ratio(leap_log_content)
    else:
        print("something is wrong")
    print(water_numbers,probe_numbers,ratio)
    return ratio


def fetch_parameters_from_tleap_input_file(input_tleap_file_content):
    """

    :param input_tleap_file_content:
    :return:
    """
    regex_for_probe_parameters = re.compile(
        "solvateshell\s+?[0-9a-zA-Z]+?\s+?[0-9a-zA-Z]+?\s(\d+?.\d+?)\s+?(\d+?.\d+?)")
    regex_for_water_parameters = re.compile("solvatebox\s+?[0-9a-zA-Z]+?\s+?[0-9a-zA-Z]+?\s(\d+?.\d+?)\s+?(\d+?.\d+?)")

    probe_thickness_layer, probe_packing, water_thickness_layer, water_packing = 0, 0, 0, 0
    if (re.search(regex_for_probe_parameters, input_tleap_file_content)):
        probe_thickness_layer = re.search(regex_for_probe_parameters, input_tleap_file_content).group(1)
        probe_packing = re.search(regex_for_probe_parameters, input_tleap_file_content).group(2)
    else:
        print("solventshell command not found in tleap input file")

    if (re.search(regex_for_water_parameters, input_tleap_file_content)):
        water_thickness_layer = re.search(regex_for_water_parameters, input_tleap_file_content).group(1)
        water_packing = re.search(regex_for_water_parameters, input_tleap_file_content).group(2)
    else:
        print("solventshell command not found in tleap input file")

    return probe_thickness_layer, probe_packing, water_thickness_layer, water_packing


def predetermined_probe_to_water_ratio(probe_name):
    if probe_name == "EOH":
        desired_ratio = 18.37

    elif probe_name == "ACN":
        desired_ratio = 55.29

    elif probe_name == "IPA":
        desired_ratio = 81.12

    else:
        desired_ratio = None
        print("Input 3-letter probe name is not in the list")

    return desired_ratio


def find_suitable_increment(ratio, desired_ratio):
    increment = 0.0
    """

    :param ratio:
    :param desired_ratio:
    :return:
    """
    if abs(ratio - desired_ratio) > 10:
        increment = 1.0

    elif abs(ratio - desired_ratio) < 10 and abs(ratio - desired_ratio) >= 5.0:
        increment = 0.5

    elif abs(ratio - desired_ratio) < 5.0 and abs(ratio - desired_ratio) >= 2.0:
        increment = 0.2

    elif abs(ratio - desired_ratio) < 2.0 and abs(ratio - desired_ratio) >= 0.5:
        increment = 0.05

    elif abs(ratio - desired_ratio) < 0.5 and abs(ratio - desired_ratio) >= 0.1:
        increment = 0.01

    elif abs(ratio - desired_ratio) < 0.1 and abs(ratio - desired_ratio) >= 0.05:
        increment = 0.005

    return increment


def ratio_gt_desired_ratio(desired_ratio, ratio, water_thickness_layer, str_leap_input):
    # Early exit if difference is negligible
    if ratio - desired_ratio < 0.05:
        exit()

    while ratio - desired_ratio > 0.1:

        increment = find_suitable_increment(ratio, desired_ratio)
        tmp_water_thickness = round(float(water_thickness_layer) - float(increment),4)
        print("increment   ", increment, tmp_water_thickness)

        test_reg = re.compile("(solvatebox[\s\S]+?)\d+?.\d+?")

        tmp_tleap_string = re.sub(test_reg, '\\1 {}'.format(tmp_water_thickness), str_leap_input)

        tmp_ratio = run_tleap_and_output_ratio(tmp_tleap_string)

        ratio = tmp_ratio
        str_leap_input = tmp_tleap_string
        water_thickness_layer = tmp_water_thickness

        print("ratio--->", ratio)

        if ratio < desired_ratio:
            ratio_lt_desired_ratio(desired_ratio, ratio, water_thickness_layer, str_leap_input)

        if ratio - desired_ratio < 0.05:
            exit()

    return None


def ratio_lt_desired_ratio(desired_ratio, ratio, water_thickness_layer, str_leap_input):
    # Early exit if difference is negligible
    if desired_ratio - ratio < 0.05:
        exit()

    # while True:
    while desired_ratio - ratio > 0.1:

        increment = find_suitable_increment(ratio, desired_ratio)
        tmp_water_thickness = round(float(water_thickness_layer) + float(increment),4)
        print("increment   ", increment, tmp_water_thickness)

        test_reg = re.compile("(solvatebox[\s\S]+?)\d+?.\d+?")

        tmp_tleap_string = re.sub(test_reg, '\\1 {}'.format(tmp_water_thickness), str_leap_input)

        tmp_ratio = run_tleap_and_output_ratio(tmp_tleap_string)

        ratio = tmp_ratio
        str_leap_input = tmp_tleap_string
        water_thickness_layer = tmp_water_thickness

        print("ratio--->", ratio)

        if desired_ratio < ratio:
            ratio_gt_desired_ratio(desired_ratio, ratio, water_thickness_layer, str_leap_input)

        if desired_ratio - ratio < 0.05:
            exit()
        #


    return None


def fix_probe_to_water_ratio(ratio, str_leap_input, probe_name):
    probe_thickness_layer, probe_packing, water_thickness_layer, water_packing = fetch_parameters_from_tleap_input_file(
        str_leap_input)

    desired_ratio = predetermined_probe_to_water_ratio(probe_name)
    print("desired_ratio", desired_ratio, ratio)

    if ratio > desired_ratio:
        ratio_gt_desired_ratio(desired_ratio, ratio, water_thickness_layer, str_leap_input)

    if ratio < desired_ratio:
        ratio_lt_desired_ratio(desired_ratio, ratio, water_thickness_layer, str_leap_input)

    return None


def find_the_terminal_last_residue(leap_log_content):

    last_res_no = 0
    regex_pattern_for_last_res = re.compile("Terminal\/last[\s\S]+?(\d+?)\s+?")

    if (re.search(regex_pattern_for_last_res, leap_log_content)):
        last_res_no = re.search(regex_pattern_for_last_res, leap_log_content).group(1)
    else:
        print("Please check the leap.log file")

    # In tleap processing, first residue is defined as 0,
    # that's why 1 is being added to compute the no of last residue
    no_of_last_residue = int(last_res_no) + 1

    return no_of_last_residue
