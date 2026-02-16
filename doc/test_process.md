# How to test falcon-logger

## Test process

Run the following in order:

1. **ensure xplat_utils is installed**

    The first time after cloning this project, run:

    ```bash
    # note: any changes done in xplat_utils will be deleted
    # only do once!
    ./do_subm_update full
    ```

    If there is an update to xplat_utils, use:

    ```bash
    ./do_subm_update
    ```

1. **remove out directory**

    This step ensures the output directory has no stale data in it.

    ```bash
    ./do_clean full   # to clean out venv and pycaches
    ./do_clean
    ```

1. **run do_install**

    This step ensures additional utilities and python modules are installed correctly

    ```bash
    ./do_install full      # do this once and then periodically
    ./do_install
    ```

    * **Expected**: no warnings or errors

1. **run doxygen**

    This step generates the low-level documentation

    ```bash
    ./do_doc
    ./do_check  # check Doxyfile content
    ```

    * **Expected**: out/doxygen.txt is empty, has no warnings or errors
    * **Expected**: the out/(project-name).pdf contains full low-level documentation

1. **run static analysis**

    This step runs various static analysis tests

    ```bash
    ./do_lint       # python linter
    ./do_lint ruff  # python linter
    ```

    * **Expected**: no warnings or errors

1. **run publish**

    This step ensures the public version matches the current tested version

    ```bash
    # if necessary, update xplat.cfg with a new version string
    ./do_publish
    # for development; allow publish if even there are open git operations
    ./do_publish allow

    # wait 10s
    ./do_update
    # ... or repeat do_update until the new version is installed
    ```

    * **Expected**: no warnings or errors to stdout/stderr
    * **Expected**: Pypi version should be the same the version as in lib/version.json
    * **Expected**: this module's installed version should be the same the version as in lib/version.json

1. **run the project**

    This step ensures the app runs correctly

    ```bash
    ./doit falcon
    ./doit stdout
    ./doit normal
    ./doit rsyslog

    # to compare, start with stdout, this is the fastest possible time since it does not write to file
    ./doit stdout --numlines 100000 #  115 ms
    # then do falcon
    ./doit falcon --numlines 100000 #  414 ms
    # then do normal python logging
    ./doit normal --numlines 100000 # 4106 ms
    # then do rsyslog logging
    ./doit normal --numlines 100000 # 6111 ms
    ```

    * **Expected**: no failures or other warnings, PASSED only

1. **run verification**

    ```bash
    ./do_ver   # must be done first to clear coverage
    ./do_ut    # currently unimplemented
    ```

    * **Expected**: out/ver/summary.pdf shows all requirements tested and passed
    * **Expected**: out/ver directory is created
    * **Expected**: out/coverage/index.html shows high coverage, typically 95% or better

1. **repeat these steps on the other OS platforms**

    * **Expected**: all OS platforms should behave the same
