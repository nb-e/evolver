#!/usr/local/bin/env python3.6
import argparse
import os
import time
from pathlib import Path

import asyncio
import yaml

from multi_server import MultiServer
import evolver_server

conf = {}
CONF_FILENAME = 'conf.yml'
CONF_PATH = os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(__file__), CONF_FILENAME))


def start_background_loop(loop):
    asyncio.set_event_loop(loop)
    loop.run_forever()


def parse_args():
    parser = argparse.ArgumentParser(description='min-eVOLVER server launcher')
    parser.add_argument('--config', default=CONF_PATH,
                        help='Path to a conf.yml file (default: %(default)s)')
    parser.add_argument('--serial-port', dest='serial_port',
                        help='Override the serial port defined in the config')
    parser.add_argument('--port', type=int,
                        help='Override the socket server port defined in the config')
    parser.add_argument('--name', default=None,
                        help='Optional label for logging/multiprocess tools')
    return parser.parse_args()


if __name__ == '__main__':
    args = parse_args()
    config_path = Path(args.config).expanduser().resolve()

    # Update globals so other modules reference the chosen config file
    CONF_PATH = str(config_path)
    CONF_FILENAME = config_path.name

    with open(config_path, 'r') as ymlfile:
        conf = yaml.safe_load(ymlfile)

    if args.serial_port:
        conf['serial_port'] = args.serial_port
    if args.port:
        conf['port'] = args.port
    conf['_config_path'] = str(config_path)
    if args.name:
        conf['_server_name'] = args.name

    # Set up the server
    server_loop = asyncio.new_event_loop()
    ms = MultiServer(loop=server_loop)
    app1 = ms.add_app(port=int(conf['port']))
    evolver_server.attach(app1, conf, config_path=str(config_path))
    ms.run_all()

    # Set up data broadcasting
    bloop = asyncio.new_event_loop()
    last_time = None
    running = False
    while True:
        current_time = time.time()
        commands_in_queue = evolver_server.get_num_commands() > 0

        if (last_time is None or current_time - last_time > conf['broadcast_timing'] or commands_in_queue) and not running:
            if last_time is None or current_time - last_time > conf['broadcast_timing']:
                last_time = current_time
            try:
                running = True
                bloop.run_until_complete(evolver_server.broadcast(commands_in_queue))
                running = False
            except:
                pass
