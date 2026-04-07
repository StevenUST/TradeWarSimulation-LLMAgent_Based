#!/usr/bin/env bash

python main.py --scenario TradeWar --model o3-mini --idx 1 &
python main.py --scenario B_TradeWar --model o3-mini --temp 1.0 &
python main.py --scenario D_TradeWar --model o3-mini --temp 1.0 &
python main.py --scenario Energy --model o3-mini

wait