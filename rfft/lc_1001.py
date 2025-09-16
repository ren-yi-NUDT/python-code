
import numpy as np
import random
from prompt import Prompt
from copy import deepcopy

class Dataset_Generator:
    def __init__(self) -> None:
        self.id = 1001 # 题目编号
        self.name = problem_name # 题目名称
        self.description = # 题目描述，简洁明了
        self.url=# 题目链接
        # 下面是各种你自己定义的 prompt
        self.rule = '''def isPalindrome(x):... '''
        self.initialize = '''...'''
        ...

    def gen_data_from_len(self, length: int) -> dict:
        '''
        return datapoint of given length
        
        return {...}
        '''
            
        
    def rfft_IO(self, data: dict) -> dict:
        '''
        data: a datapoint from gen_data_from_len
        return rfft input-output of given data
        
        return {"input": rfft_input,
                "output": rfft_output,
                "answer": ground_truth_answer}
        '''
        
