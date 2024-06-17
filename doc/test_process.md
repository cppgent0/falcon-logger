# How to test falcon-logger

See [Version Info](version_info.md) for OS and Python information

## Test process

Run the following in order:

<ol>
<li><b>ensure xplat_utils is installed</b></li>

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

<li><b>remove out directory</b></li>

This step ensures the output directory has no stale data in it.

```bash
./do_clean full   # to clean out venv and pycaches
./do_clean
```

<br/><li><b>run do_install</b></li>

This step ensures additional utilities and python modules are installed correctly

```bash
./do_install full      # do this once and then periodically
./do_install
```

* **Expected**: no warnings or errors

<br/><li><b>run doxygen</b></li>

This step generates the low-level documentation

```bash
./do_doc
./do_check  # check Doxyfile content
```

* **Expected**: out/doxygen.txt is empty, has no warnings or errors
* **Expected**: the out/(project-name).pdf contains full low-level documentation

<br/><li><b>run static analysis</b></li>

This step runs various static analysis tests

```bash
./do_lint
```

* **Expected**: no warnings or errors

<br/><li><b>run publish</b></li>

This step ensures the public version matches the current tested version

```bash
# if necessary, update lib/constants.py with the new version string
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

<br/><li><b>run the project</b></li>

This step ensures sample tests of the module can be run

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

<br/><li><b>run verification</b></li>

```bash
./do_ver # must be done first to clear coverage
./do_ut  # currently unimplemented
```

* **Expected**: out/ver/summary.pdf shows all requirements tested and passed
* **Expected**: out/ver directory is created
* **Expected**: out/coverage/index.html shows high coverage, typically 95% or better

<br/><li><b>repeat these steps on the other OS platforms</b></li>

* **Expected**: all OS platforms should behave the same

</ol>
