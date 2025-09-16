import importlib
import os
import random
task_files = os.listdir("tasks_2")
task_modules = [f[:-3] for f in task_files if f.endswith(".py")]
task_generators = [importlib.import_module("tasks_2." + m).Dataset_Generator for m in task_modules]
for _ in range(1000):
    for g in task_generators:
        now = g()
        print(now.id, now.name)
        tmp,den= now.gen_data_from_len(random.randint(2, 10))
        tmp = now.rfft_IO(tmp,den)
