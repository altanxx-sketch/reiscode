"""Yalnızca güvenilen kaynak kodu çalıştırır."""
import json
import os
import random
import time
from datetime import datetime
from pathlib import Path

def new_namespace():
    return dict(__name__="__main__", json=json, os=os, random=random,
                time=time, datetime=datetime, Path=Path)

def run_python_code(code, filename="<reiscode>", namespace=None):
    if namespace is None:
        namespace = new_namespace()
    exec(compile(code, filename, "exec"), namespace, namespace)
