import importlib,os
V=[]
for n in ('v5','v6','v7','v8'):
    if os.path.exists(n+'.py'): V+=importlib.import_module(n).V
