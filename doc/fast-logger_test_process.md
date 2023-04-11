# How to test fast-logger

There are 3 platforms that fast-logger should run correctly on:

* Ubuntu
* Windows with MSYS2 terminal
* macOS

## Test process

Run the following in order:

#### 1. remove out, venv directorys 

This step ensures the output directory has no stale data in it

```bash
./do_clean
```

#### 2. run the do_install_xx appropriate for the current OS

see doc/installation_xx.md for first-time information
This step ensures addtional utilities are installed correctly

* **Expected**: no warnings or errors

#### 3. run doxygen

This step generates the low-level documentation

```bash
./do_doc
```

* **Expected**: out/doxygen.txt is empty, has no warnings or errors
* **Expected**: out/fast-logger.pdf contains full low-level documentation

TODO @@@ HERE

#### 4. run publish

This step ensures the public version of fast-logger matches the current tested version

```bash
# if necessary, update lib/version.json with the new version string
./do_publish
# wait 10s
./do_update
# ... or repeat do_update until the new version is installed
```

* **Expected**: no warnings or errors to stdout/stderr

#### 5. run static analysis

This steps runs various python tests including PEP8 static analysis

```bash
./do_lint
```

* **Expected**: no warnings or errors to stdout/stderr


#### 6. do_update

This step updates the local fast-logger module in venv

```bash
./do_update
```

* **Expected**: no warnings or errors to stdout/stderr
* **Expected**: should be a series of "Requirement already satisfied" lines
* **Expected**: fast-logger should be the latest published version

#### 6. run sample test


```bash
./doit
```

* **Expected**: no failures or other warnings, PASSED only
* **Expected**: out/ver directory is created

#### 8. run ver

TODO needs update from here on

```bash
# order is important; do_ver clears out coverage data and do_ut appends to existing data
./do_ver
./do_ut
```

* **Expected**: VER report shows 100.0% pass
* **Expected**: VER requirements summary shows 100.0% Total Tested
* **Expected**: out/coverage/index.html shows 98% or higher coverage

#### 9. repeat these steps on the other OS platforms

* **Expected**: all OS platforms should behave the same
