min-eVOLVER Server Code
===================

This code sits on the computer and handles communications between the DPU and the SAMD21 microcontroller that monitors and actuates experimental parameters. Calibrations, experiment commands, and data transmission are all handled by this code using `python socket-io <https://python-socketio.readthedocs.io/en/latest/>`_ and `pyserial <https://pythonhosted.org/pyserial/>`_.

Installation & Running the Server
============

Please refer to the min-eVOLVER `Wiki <https://khalil-lab.gitbook.io/evolver/extensions/min-evolver/setup/>`_ subsection for installing and running the server

Command-line arguments
----------------------

The server can now be launched with per-instance configuration files by passing
command-line arguments:

.. code-block:: bash

   python evolver.py \
       --config ~/.min_evolver/server-configs/server-a.yml \
       --serial-port /dev/cu.usbmodem1101 \
       --port 5555

``--config`` points to any ``conf.yml`` clone (the GUI creates these automatically),
``--serial-port`` overrides the board detected in the config, and ``--port`` overrides
the TCP server port so that multiple min-eVOLVERs can run simultaneously on the same
computer.
