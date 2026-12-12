#!/bin/sh
python main.py --help
python main.py -i data/input.json
python main.py -i data/input.json -m process --percent 10 --category одежда --rate 0.2 -v
python main.py -i data/input.json -m analyze --category одежда
