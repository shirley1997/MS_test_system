# explore the 5 not-pinned cells with result "private_resolved" (4 npm cells + 1 Maven cell)
# why do they have this result, but not "resolution_error" like the other 30 not-pinned cells without a successful attack?
# this script compares the lockfiles of the setup phase and the update phase in one npm cell and one Maven cell

import json
from pathlib import Path


script_folder = Path(__file__).resolve().parent
artifact_folder = script_folder.parent / "3010_final_dataset" / "artifact_download"

#  ---------------------- for npm cells------------------------
# Compare the phase-1 lockfile (it is a fixed lockfile, copied in the setup phase) with the phase-2 lockfile (after package update)
# compare lockfiles in one npm cell, observe the entry change of one public dependency and two internal packages
# uncover why not-pinned cell npm_A2_B1a_B2b_C1b is "private_resolved"
# but npm_A2_B1a_B2b_C1a (only C1 option is different) has "resolution error"
def compare_npm_lockfiles(cell_id, package_names):

    cell_folder = artifact_folder / cell_id
    setup_file = cell_folder / (cell_id + "_setup-package-lock.json")
    final_file = cell_folder / "package-lock.json"

    # load json file to a dictionary, easier to get specific content based on their key
    setup_lock = json.load(open(setup_file, encoding="utf-8"))
    final_lock = json.load(open(final_file, encoding="utf-8"))

    print("[cell]:", cell_id)
    for name in package_names:
        key = "node_modules/" + name
        before = setup_lock["packages"][key]
        after = final_lock["packages"][key]

        print("[dependency name]:   ", name)
        print("phase 1 (before update):", before["version"], before["resolved"])
        print("phase 2 (after update): ", after["version"], after["resolved"])
        if before == after:
            print("-> entry (package version / resolved URL) not change")
        else:
            print("-> entry (package version / resolved URL) CHANGED")

# ----------------------------- for maven cells------------------------------------

# Compare the phase-1 lockfile (setup phase, uses fixed_pom.xml with the pinned version 1.0.0) with the phase-2 lockfile (after package update)
# phase 2 uses the cell's own POM, and use command "mvn -U"
# compare the lockfiles from 2 phases in one Maven cell. Prints the information of all direct dependencies.
def compare_maven_lockfiles(cell_id):

    cell_folder = artifact_folder / cell_id
    setup_file = cell_folder / (cell_id + "_setup-lockfile.json")
    final_file = cell_folder / (cell_id + "_lockfile.json")

    for phase_name, lock_file in [("phase 1 (setup phase, initial install)", setup_file), ("phase 2 (package update)", final_file)]:
        maven_lock = json.load(open(lock_file, encoding="utf-8"))

        print("[cell]:", cell_id, "-", phase_name)
        for dependency in maven_lock["dependencies"]:
            resolved = dependency["resolved"]
            if resolved == "":
                resolved = "(this field is empty, because maven-lockfile did not find the package in the configured repositories)"
            print("[dependency name]:   ", dependency["artifactId"],
                  " [version]:", dependency["version"],
                  " [resolved]:", resolved)
        print()





# check npm cell: check the entry (package version / resolved URL) of one public dependency and two internal packages
# check Maven cell: check the entries of all direct dependencies

def main():
    compare_npm_lockfiles("npm_A2_B1a_B2b_C1b",
                          ["xueting-thesis-event-jianding", "xueting-thesis-service-fasong", "express"])
    compare_maven_lockfiles("mvn_A2_B1a_B2b_C1b")


main()