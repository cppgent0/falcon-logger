#! /usr/bin/env bash

# uncomment to debug
# echo "DBG  OSTYPE     : ${OSTYPE}"
# echo "DBG  pwd        : $(pwd)"

if [ "$OSTYPE" = 'msys' ]; then
  export pyexe=python
  export pybin=venv/Scripts
elif [ $(uname) = 'Darwin' ]; then
  # macos
  export pyexe=python3.10
  export pybin=venv/bin
elif [ "$OSTYPE" = 'linux-gnu' ]; then
  # ubuntu
  export pyexe=python3.10
  export pybin=venv/bin
else
  echo "ERR  set_env: OS/terminal must be one of MSYS2, MacOS or Ubuntu"
  echo "ERR  set_env: invalid OS: $OSTYPE $(uname)"
  echo "ERR  set_env: exiting"
  exit 1
fi

echo "OK   set_env: rc=0"
return 0
