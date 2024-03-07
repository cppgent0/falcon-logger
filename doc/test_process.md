# How to test falcon-logger

See [Version Info](doc/version_info.md) for OS and Python information

## Test process

Run the following in order:

<ol>
<li><b>remove out directory</b></li>

This step ensures the output directory has no stale data in it.
It deletes the build_info.py file to ensure its content will be accurate.

```bash
./do_clean full   # to clean out venv and pycaches
./do_clean
```

<br/><li><b>run the do_install</b></li>

see doc/installation.md for first-time information
This step ensures additional utilities are installed correctly

```bash
./do_install full      # do this once and then periodically
./do_install
```

<br/><li><b>Check install</b></li>

```bash
./do_check
```

* **Expected**: no warnings or errors

<br/><li><b>run doxygen</b></li>

This step generates the low-level documentation

```bash
./do_doc
./do_check  # check Doxyfile content
```

* **Expected**: out/doxygen.txt is empty, has no warnings or errors
* **Expected**: out/falcon-logger.pdf contains full low-level documentation

<br/><li><b>run static analysis</b></li>

This steps runs various python tests including PEP8 static analysis

```bash
./do_lint
```

* **Expected**: no warnings or errors to stdout/stderr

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

* **Expected**: falcon_logger/lib/build_info.py is generated and contains correct information
* **Expected**: falcon-logger should be the same version as in lib/version.json
* **Expected**: no warnings or errors to stdout/stderr
* **Expected**: should be a series of "Requirement already satisfied" lines

<br/><li><b>run sample module test</b></li>

This step ensures that sample tests can be run
and that the build_info.py file is created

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

* **Expected**: falcon_logger/build_info file is generated
* **Expected**: build_info.py content shows correct versions, branch, commit SHA, etc.
* **Expected**: no failures or other warnings, PASSED only
* **Expected**: out/ver directory is created

<br/><li><b>run verification</b></li>

```bash
./do_ver # must be done first to clear coverage
./do_ut  # currently unimplemented
```

* **Expected**: out/ver/summary.pdf shows all requirements tested and passed
* **Expected**: out/ver directory is created
* **Expected**: out/coverage/index.html shows 94% or higher coverage

<br/><li><b>repeat these steps on the other OS platforms</b></li>

* **Expected**: all OS platforms should behave the same

</ol>
