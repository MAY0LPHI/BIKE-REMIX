#!/usr/bin/env python3
import os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open("server.py",encoding="utf-8").read())
