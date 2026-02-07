import re

class MIPSAssembler:
    def __init__(self):
        # 寄存器映射（$0-$31，常用别名）
        self.reg_map = {
            '$0': 0, '$zero': 0,
            '$1': 1, '$at': 1,
            '$2': 2, '$v0': 2, '$3': 3, '$v1': 3,
            '$4': 4, '$a0': 4, '$5': 5, '$a1': 5, '$6': 6, '$a2': 6, '$7': 7, '$a3': 7,
            '$8': 8, '$t0': 8, '$9': 9, '$t1': 9, '$10': 10, '$t2': 10, '$11': 11, '$t3': 11,
            '$12': 12, '$t4': 12, '$13': 13, '$t5': 13, '$14': 14, '$t6': 14, '$15': 15, '$t7': 15,
            '$16': 16, '$s0': 16, '$17': 17, '$s1': 17, '$18': 18, '$s2': 18, '$19': 19, '$s3': 19,
            '$20': 20, '$s4': 20, '$21': 21, '$s5': 21, '$22': 22, '$s6': 22, '$23': 23, '$s7': 23,
            '$24': 24, '$t8': 24, '$25': 25, '$t9': 25,
            '$26': 26, '$k0': 26, '$27': 27, '$k1': 27,
            '$28': 28, '$gp': 28, '$29': 29, '$sp': 29, '$30': 30, '$fp': 30, '$s8': 30,
            '$31': 31, '$ra': 31
        }

        # 指令格式映射（opcode、func、指令类型、操作数个数、操作数类型）
        # 操作数类型说明：R=寄存器, I=立即数, A=地址/标签, S=移位立即数(0-31), M=内存寻址(offset($rs))
        self.instr_map = {
            # R类型指令（opcode=000000）
            'add': {'type': 'R', 'opcode': '000000', 'func': '100000', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'sub': {'type': 'R', 'opcode': '000000', 'func': '100010', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'and': {'type': 'R', 'opcode': '000000', 'func': '100100', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'or': {'type': 'R', 'opcode': '000000', 'func': '100101', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'xor': {'type': 'R', 'opcode': '000000', 'func': '100110', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'nor': {'type': 'R', 'opcode': '000000', 'func': '100111', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'slt': {'type': 'R', 'opcode': '000000', 'func': '101010', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'sll': {'type': 'R', 'opcode': '000000', 'func': '000000', 'argc': 3, 'arg_types': ['R', 'R', 'S']},
            'srl': {'type': 'R', 'opcode': '000000', 'func': '000010', 'argc': 3, 'arg_types': ['R', 'R', 'S']},
            'sra': {'type': 'R', 'opcode': '000000', 'func': '000011', 'argc': 3, 'arg_types': ['R', 'R', 'S']},
            'sllv': {'type': 'R', 'opcode': '000000', 'func': '000100', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'srlv': {'type': 'R', 'opcode': '000000', 'func': '000110', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'srav': {'type': 'R', 'opcode': '000000', 'func': '000111', 'argc': 3, 'arg_types': ['R', 'R', 'R']},
            'jr': {'type': 'R', 'opcode': '000000', 'func': '001000', 'argc': 1, 'arg_types': ['R']},
            'jalr': {'type': 'R', 'opcode': '000000', 'func': '001001', 'argc': [1, 2], 'arg_types': ['R', 'R']},
            'mult': {'type': 'R', 'opcode': '000000', 'func': '011000', 'argc': 2, 'arg_types': ['R', 'R']},
            'mfhi': {'type': 'R', 'opcode': '000000', 'func': '010000', 'argc': 1, 'arg_types': ['R']},
            'mflo': {'type': 'R', 'opcode': '000000', 'func': '010010', 'argc': 1, 'arg_types': ['R']},
            'mthi': {'type': 'R', 'opcode': '000000', 'func': '010001', 'argc': 1, 'arg_types': ['R']},
            'mtlo': {'type': 'R', 'opcode': '000000', 'func': '010011', 'argc': 1, 'arg_types': ['R']},

            # I类型指令
            'addi': {'type': 'I', 'opcode': '001000', 'argc': 3, 'arg_types': ['R', 'R', 'I']},
            'slti': {'type': 'I', 'opcode': '001010', 'argc': 3, 'arg_types': ['R', 'R', 'I']},
            'andi': {'type': 'I', 'opcode': '001100', 'argc': 3, 'arg_types': ['R', 'R', 'I']},
            'ori': {'type': 'I', 'opcode': '001101', 'argc': 3, 'arg_types': ['R', 'R', 'I']},
            'xori': {'type': 'I', 'opcode': '001110', 'argc': 3, 'arg_types': ['R', 'R', 'I']},
            'lui': {'type': 'I', 'opcode': '001111', 'argc': 2, 'arg_types': ['R', 'I']},
            'beq': {'type': 'I', 'opcode': '000100', 'argc': 3, 'arg_types': ['R', 'R', 'A']},
            'bne': {'type': 'I', 'opcode': '000101', 'argc': 3, 'arg_types': ['R', 'R', 'A']},
            'bltz': {'type': 'I', 'opcode': '000001', 'argc': 2, 'arg_types': ['R', 'A']},
            'blez': {'type': 'I', 'opcode': '000110', 'argc': 2, 'arg_types': ['R', 'A']},
            'lb': {'type': 'I', 'opcode': '100000', 'argc': 2, 'arg_types': ['R', 'M']},
            'lh': {'type': 'I', 'opcode': '100001', 'argc': 2, 'arg_types': ['R', 'M']},
            'lw': {'type': 'I', 'opcode': '100011', 'argc': 2, 'arg_types': ['R', 'M']},
            'sb': {'type': 'I', 'opcode': '101000', 'argc': 2, 'arg_types': ['R', 'M']},
            'sh': {'type': 'I', 'opcode': '101001', 'argc': 2, 'arg_types': ['R', 'M']},
            'sw': {'type': 'I', 'opcode': '101011', 'argc': 2, 'arg_types': ['R', 'M']},

            # J类型指令
            'j': {'type': 'J', 'opcode': '000010', 'argc': 1, 'arg_types': ['A']},
            'jal': {'type': 'J', 'opcode': '000011', 'argc': 1, 'arg_types': ['A']}
        }

        # 伪指令列表
        self.pseudo_ops = ['nop', 'li', 'mv', 'not', 'neg']

        # 机器指令列表（最终转换结果）
        self.machine_codes = []

        # 标签映射（标签名: 指令地址（索引*4））
        self.labels = {}

        # 指令行号映射（用于标签地址计算）
        self.instr_line_info = []

        # 新增：错误信息列表（存储(行号, 错误原因)）
        self.errors = []

    def _preprocess_line(self, line):
        """
        预处理单行汇编代码：去除注释、空格、换行，转为小写，拆分标签
        返回：(是否为空行, 标签名, 处理后的指令行)
        """
        # 去除#后的所有注释
        comment_index = line.find('#')
        if comment_index != -1:
            line = line[:comment_index]
        # 去除首尾空白，转为小写，合并中间多余空格
        line = re.sub(r'\s+', ' ', line.strip()).lower()
        if not line:
            return (True, None, "")

        # 检查是否包含标签（以:结尾）
        label = None
        if ':' in line:
            label_part, instr_part = line.split(':', 1)
            label_part = label_part.strip()
            instr_part = instr_part.strip()
            # 验证标签合法性（只能以字母开头，包含字母、数字、下划线）
            if re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', label_part):
                label = label_part
            else:
                raise Exception(f"无效的标签格式：{label_part}（标签需以字母/下划线开头，仅包含字母、数字、下划线）")
            line = instr_part

        return (False, label, line)

    def _is_valid_register(self, reg_str):
        """
        验证是否为合法寄存器
        """
        return reg_str in self.reg_map

    def _parse_immediate(self, imm_str):
        """
        解析立即数（支持十进制、十六进制0x开头），返回32位补码整数
        """
        try:
            if imm_str.startswith('0x'):
                return int(imm_str, 16)
            else:
                return int(imm_str)
        except ValueError:
            raise Exception(f"无效的立即数：{imm_str}（仅支持十进制、十六进制0x开头格式）")

    def _check_immediate_range(self, imm, is_16bit=True):
        """
        检查立即数范围
        is_16bit: True=16位补码（-32768~32767），False=5位移位立即数（0~31）
        """
        if is_16bit:
            min_val = -0x8000  # -32768
            max_val = 0x7FFF   # 32767
            if not (min_val <= imm <= max_val):
                raise Exception(f"立即数{imm}（0x{imm:04X}）超出16位补码范围（{min_val}~{max_val}）")
        else:
            min_val = 0
            max_val = 31
            if not (min_val <= imm <= max_val):
                raise Exception(f"移位立即数{imm}超出5位无符号数范围（{min_val}~{max_val}）")

    def _collect_labels(self, input_file):
        """
        第一次遍历：收集所有标签，记录标签对应的指令地址
        标签收集阶段的错误仍终止（标签错误影响全局地址计算）
        """
        self.labels.clear()
        self.instr_line_info.clear()
        instr_count = 0

        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            for line_num, line in enumerate(lines, 1):
                try:
                    is_empty, label, processed_line = self._preprocess_line(line)
                    if is_empty:
                        continue

                    # 记录指令行信息（用于后续处理）
                    self.instr_line_info.append((line_num, processed_line))

                    # 若有标签，记录标签对应的地址（当前指令数*4，MIPS指令占4字节）
                    if label:
                        if label in self.labels:
                            raise Exception(f"标签{label}重复定义（已在第{self.labels[label]['line']}行定义）")
                        self.labels[label] = {
                            'address': instr_count * 4,
                            'line': line_num
                        }

                    # 处理伪指令，统计实际指令数（影响标签地址）
                    if not processed_line:
                        continue

                    parts = processed_line.split(' ')
                    instr = parts[0]
                    args = parts[1:] if len(parts) > 1 else []

                    # 清洗参数
                    cleaned_args = []
                    for arg in args:
                        cleaned_arg = arg.replace(',', '').strip()
                        if cleaned_arg:
                            cleaned_args.append(cleaned_arg)
                    args = cleaned_args

                    # 统计伪指令展开后的指令数
                    if instr in self.pseudo_ops:
                        if instr == 'li':
                            # li可能展开为1条（低16位）或2条（高16位+低16位）
                            if len(args) >= 2:
                                try:
                                    imm = self._parse_immediate(args[1])
                                    imm_high = (imm >> 16) & 0xFFFF
                                    if imm_high != 0:
                                        instr_count += 2
                                    else:
                                        instr_count += 1
                                except:
                                    # 伪指令参数错误，按1条计数（后续处理时会捕获错误）
                                    instr_count += 1
                            else:
                                instr_count += 1
                        else:
                            # 其他伪指令均展开为1条
                            instr_count += 1
                    else:
                        instr_count += 1

                except Exception as e:
                    raise Exception(f"第{line_num}行标签收集失败：{str(e)}")

        except FileNotFoundError:
            raise Exception(f"输入文件不存在：{input_file}")

    def _encode_r_type(self, instr, args, line_num):
        """
        编码R类型指令，包含完整合法性校验
        格式：opcode(6) | rs(5) | rt(5) | rd(5) | shamt(5) | func(6)
        """
        instr_info = self.instr_map[instr]
        opcode = instr_info['opcode']
        func = instr_info['func']
        rs = rt = rd = shamt = '00000'

        # 校验操作数个数
        argc = instr_info['argc']
        if isinstance(argc, list):
            if len(args) not in argc:
                raise Exception(f"{instr}指令操作数个数错误，支持{argc}个操作数，实际传入{len(args)}个")
        else:
            if len(args) != argc:
                raise Exception(f"{instr}指令操作数个数错误，要求{argc}个操作数，实际传入{len(args)}个")

        # 处理不同R类型指令
        if instr in ['add', 'sub', 'and', 'or', 'xor', 'nor', 'slt']:
            # 格式：rd, rs, rt
            rd_str, rs_str, rt_str = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rd_str, '目标寄存器rd'), (rs_str, '源寄存器rs'), (rt_str, '源寄存器rt')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"{reg_name}{reg_str}不是合法寄存器")
            # 转换为5位二进制
            rd = bin(self.reg_map[rd_str])[2:].zfill(5)
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)

        elif instr in ['sll', 'srl', 'sra']:
            # 格式：rd, rt, shamt
            rd_str, rt_str, shamt_str = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rd_str, '目标寄存器rd'), (rt_str, '源寄存器rt')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"{reg_name}{reg_str}不是合法寄存器")
            # 解析并校验移位立即数
            shamt_val = self._parse_immediate(shamt_str)
            self._check_immediate_range(shamt_val, is_16bit=False)
            # 转换为二进制
            rd = bin(self.reg_map[rd_str])[2:].zfill(5)
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)
            shamt = bin(shamt_val)[2:].zfill(5)

        elif instr in ['sllv', 'srlv', 'srav']:
            # 格式：rd, rt, rs
            rd_str, rt_str, rs_str = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rd_str, '目标寄存器rd'), (rt_str, '源寄存器rt'), (rs_str, '源寄存器rs')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"{reg_name}{reg_str}不是合法寄存器")
            # 转换为二进制
            rd = bin(self.reg_map[rd_str])[2:].zfill(5)
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)

        elif instr == 'jr':
            # 格式：rs
            rs_str = args[0]
            if not self._is_valid_register(rs_str):
                raise Exception(f"jr指令操作数{rs_str}不是合法寄存器（要求寄存器操作数）")
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)

        elif instr == 'jalr':
            # 格式：[$rd,] $rs
            if len(args) == 1:
                rd_str = '$ra'
                rs_str = args[0]
            else:
                rd_str, rs_str = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rd_str, '目标寄存器rd'), (rs_str, '源寄存器rs')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"jalr指令{reg_name}{reg_str}不是合法寄存器")
            rd = bin(self.reg_map[rd_str])[2:].zfill(5)
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)

        elif instr == 'mult':
            # 格式：rs, rt
            rs_str, rt_str = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rs_str, '源寄存器rs'), (rt_str, '源寄存器rt')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"mult指令{reg_name}{reg_str}不是合法寄存器")
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)

        elif instr in ['mfhi', 'mflo', 'mthi', 'mtlo']:
            # 格式：rd（mfhi/mflo）或 rs（mthi/mtlo）
            reg_str = args[0]
            if not self._is_valid_register(reg_str):
                raise Exception(f"{instr}指令操作数{reg_str}不是合法寄存器")
            if instr in ['mfhi', 'mflo']:
                rd = bin(self.reg_map[reg_str])[2:].zfill(5)
            else:
                rs = bin(self.reg_map[reg_str])[2:].zfill(5)

        # 拼接R类型机器指令（二进制32位）
        bin_code = opcode + rs + rt + rd + shamt + func
        # 转换为十六进制（8位大写，补前导0）
        hex_code = hex(int(bin_code, 2))[2:].upper().zfill(8)
        return hex_code

    def _encode_i_type(self, instr, args, line_num, current_instr_addr):
        """
        编码I类型指令，包含完整合法性校验
        格式：opcode(6) | rs(5) | rt(5) | immediate(16)
        current_instr_addr: 当前指令地址（用于计算分支偏移量）
        """
        instr_info = self.instr_map[instr]
        opcode = instr_info['opcode']
        rs = rt = '00000'
        imm = 0

        # 校验操作数个数
        argc = instr_info['argc']
        if len(args) != argc:
            raise Exception(f"{instr}指令操作数个数错误，要求{argc}个操作数，实际传入{len(args)}个")

        # 处理不同I类型指令
        if instr in ['addi', 'slti', 'andi', 'ori', 'xori']:
            # 格式：rt, rs, immediate
            rt_str, rs_str, imm_str = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rt_str, '目标寄存器rt'), (rs_str, '源寄存器rs')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"{reg_name}{reg_str}不是合法寄存器")
            # 解析并校验立即数
            imm = self._parse_immediate(imm_str)
            self._check_immediate_range(imm, is_16bit=True)
            # 转换为寄存器二进制
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)

        elif instr == 'lui':
            # 格式：rt, immediate
            rt_str, imm_str = args
            # 校验寄存器合法性
            if not self._is_valid_register(rt_str):
                raise Exception(f"lui指令目标寄存器{rt_str}不是合法寄存器")
            # 解析并校验立即数（lui的立即数是高16位，仍需符合16位范围）
            imm = self._parse_immediate(imm_str)
            self._check_immediate_range(imm, is_16bit=True)
            # 转换为寄存器二进制
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)

        elif instr in ['beq', 'bne']:
            # 格式：rs, rt, offset/label
            rs_str, rt_str, target = args
            # 校验寄存器合法性
            for reg_str, reg_name in [(rs_str, '源寄存器rs'), (rt_str, '源寄存器rt')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"{reg_name}{reg_str}不是合法寄存器")
            # 解析目标（数值偏移量或标签）
            try:
                # 尝试解析为数值
                imm = self._parse_immediate(target)
            except:
                # 视为标签，查找标签地址
                if target not in self.labels:
                    raise Exception(f"分支指令目标标签{target}未定义")
                # 计算分支偏移量：(标签地址 - 当前指令地址 - 4) / 4（MIPS分支偏移量是相对于下一条指令的字偏移）
                target_addr = self.labels[target]['address']
                imm = (target_addr - current_instr_addr - 4) // 4
            # 校验偏移量范围（16位补码）
            self._check_immediate_range(imm, is_16bit=True)
            # 转换为寄存器二进制
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)

        elif instr in ['bltz', 'blez']:
            # 格式：rs, offset/label
            rs_str, target = args
            # 校验寄存器合法性
            if not self._is_valid_register(rs_str):
                raise Exception(f"{instr}指令源寄存器{rs_str}不是合法寄存器")
            # 解析目标（数值偏移量或标签）
            try:
                imm = self._parse_immediate(target)
            except:
                if target not in self.labels:
                    raise Exception(f"分支指令目标标签{target}未定义")
                target_addr = self.labels[target]['address']
                imm = (target_addr - current_instr_addr - 4) // 4
            # 校验偏移量范围
            self._check_immediate_range(imm, is_16bit=True)
            # 转换为寄存器二进制
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)
            rt = '00000'  # 固定为$0

        elif instr in ['lb', 'lh', 'lw', 'sb', 'sh', 'sw']:
            # 格式：rt, offset($rs)
            rt_str, mem_str = args
            # 校验寄存器合法性
            if not self._is_valid_register(rt_str):
                raise Exception(f"{instr}指令目标寄存器{rt_str}不是合法寄存器")
            # 解析offset($rs)
            mem_match = re.match(r'^([\w\-0x]+)\((\$[\w]+)\)$', mem_str)
            if not mem_match:
                raise Exception(f"无效的内存寻址格式：{mem_str}（正确格式：offset($rs)，如55($0)、0x47($t1)）")
            imm_str = mem_match.group(1)
            rs_str = mem_match.group(2)
            # 校验rs寄存器合法性
            if not self._is_valid_register(rs_str):
                raise Exception(f"内存寻址寄存器{rs_str}不是合法寄存器")
            # 解析并校验立即数
            imm = self._parse_immediate(imm_str)
            self._check_immediate_range(imm, is_16bit=True)
            # 转换为寄存器二进制
            rt = bin(self.reg_map[rt_str])[2:].zfill(5)
            rs = bin(self.reg_map[rs_str])[2:].zfill(5)

        # 处理16位立即数补码（截断为16位，不足补位）
        imm_16 = imm & 0xFFFF
        bin_imm = bin(imm_16)[2:].zfill(16)
        # 拼接I类型机器指令（二进制32位）
        bin_code = opcode + rs + rt + bin_imm
        # 转换为十六进制（8位大写，补前导0）
        hex_code = hex(int(bin_code, 2))[2:].upper().zfill(8)
        return hex_code

    def _encode_j_type(self, instr, args, line_num):
        """
        编码J类型指令，包含完整合法性校验
        格式：opcode(6) | address(26)
        """
        instr_info = self.instr_map[instr]
        opcode = instr_info['opcode']

        # 校验操作数个数
        argc = instr_info['argc']
        if len(args) != argc:
            raise Exception(f"{instr}指令操作数个数错误，要求{argc}个操作数，实际传入{len(args)}个")

        target = args[0]
        addr = 0

        # 解析目标（数值地址或标签）
        try:
            # 尝试解析为数值
            addr = self._parse_immediate(target)
        except:
            # 视为标签，查找标签地址
            if target not in self.labels:
                raise Exception(f"跳转指令目标标签{target}未定义")
            addr = self.labels[target]['address']
            # 验证标签是否为有效标识符（防止数值伪装成标签）
            if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', target):
                raise Exception(f"跳转指令目标{target}不是有效标签（标签需以字母/下划线开头）")

        # 处理26位地址（MIPS J类指令地址是指令地址右移2位后的低26位）
        addr_26 = (addr // 4) & 0x03FFFFFF
        bin_addr = bin(addr_26)[2:].zfill(26)
        # 拼接J类型机器指令（二进制32位）
        bin_code = opcode + bin_addr
        # 转换为十六进制（8位大写，补前导0）
        hex_code = hex(int(bin_code, 2))[2:].upper().zfill(8)
        return hex_code

    def _handle_pseudo_instr(self, instr, args, line_num):
        """
        处理伪指令，转换为真实指令序列，包含合法性校验
        """
        pseudo_instrs = []
        if instr == 'nop':
            # nop = addi $0, $0, 0
            pseudo_instrs.append(('addi', ['$0', '$0', '0']))
        elif instr == 'mv':
            # mv $a, $b = addi $a, $b, 0
            if len(args) != 2:
                raise Exception("mv伪指令操作数个数错误，格式应为：mv $a, $b")
            a_reg, b_reg = args
            for reg_str, reg_name in [(a_reg, '目标寄存器'), (b_reg, '源寄存器')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"mv伪指令{reg_name}{reg_str}不是合法寄存器")
            pseudo_instrs.append(('addi', [a_reg, b_reg, '0']))
        elif instr == 'not':
            # not $a, $b = xori $a, $b, -1
            if len(args) != 2:
                raise Exception("not伪指令操作数个数错误，格式应为：not $a, $b")
            a_reg, b_reg = args
            for reg_str, reg_name in [(a_reg, '目标寄存器'), (b_reg, '源寄存器')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"not伪指令{reg_name}{reg_str}不是合法寄存器")
            pseudo_instrs.append(('xori', [a_reg, b_reg, '-1']))
        elif instr == 'neg':
            # neg $a, $b = sub $a, $0, $b
            if len(args) != 2:
                raise Exception("neg伪指令操作数个数错误，格式应为：neg $a, $b")
            a_reg, b_reg = args
            for reg_str, reg_name in [(a_reg, '目标寄存器'), (b_reg, '源寄存器')]:
                if not self._is_valid_register(reg_str):
                    raise Exception(f"neg伪指令{reg_name}{reg_str}不是合法寄存器")
            pseudo_instrs.append(('sub', [a_reg, '$0', b_reg]))
        elif instr == 'li':
            # li $x, abcd = 加载32位立即数，使用lui+ori/addi组合
            if len(args) != 2:
                raise Exception("li伪指令操作数个数错误，格式应为：li $x, abcd")
            rd, imm_str = args
            if not self._is_valid_register(rd):
                raise Exception(f"li伪指令目标寄存器{rd}不是合法寄存器")
            imm = self._parse_immediate(imm_str)
            # 拆分高16位和低16位
            imm_high = (imm >> 16) & 0xFFFF
            imm_low = imm & 0xFFFF

            if imm_high == 0:
                # 低16位有效，直接用addi
                pseudo_instrs.append(('addi', [rd, '$0', str(imm_low)]))
            else:
                # 先加载高16位，再合并低16位
                pseudo_instrs.append(('lui', [rd, str(imm_high)]))
                if imm_low != 0:
                    pseudo_instrs.append(('ori', [rd, rd, str(imm_low)]))
        else:
            raise Exception(f"不支持的伪指令：{instr}（支持的伪指令：{', '.join(self.pseudo_ops)}）")

        return pseudo_instrs

    def _assemble_single_instr(self, instr, args, line_num, current_instr_addr):
        """
        汇编单条真实指令，包含操作码合法性校验
        返回：成功返回十六进制指令，失败返回None
        """
        # 校验操作码合法性
        if instr not in self.instr_map:
            raise Exception(f"无效操作码：{instr}（不支持该MIPS指令）")

        instr_info = self.instr_map[instr]
        if instr_info['type'] == 'R':
            hex_code = self._encode_r_type(instr, args, line_num)
        elif instr_info['type'] == 'I':
            hex_code = self._encode_i_type(instr, args, line_num, current_instr_addr)
        elif instr_info['type'] == 'J':
            hex_code = self._encode_j_type(instr, args, line_num)
        else:
            raise Exception(f"未知的指令类型：{instr_info['type']}")

        return hex_code

    def process_file(self, input_file):
        """
        处理输入汇编文件：
        1. 收集标签（全局错误仍终止）
        2. 逐行解析指令，捕获单行错误，记录后跳过，继续处理后续指令
        """
        self.machine_codes.clear()
        self.errors.clear()  # 清空历史错误
        instr_count = 0  # 当前指令计数（用于计算指令地址）

        # 第一步：收集标签（标签错误仍终止，因为影响全局地址计算）
        self._collect_labels(input_file)

        # 第二步：处理指令并汇编（单行错误捕获+跳过）
        for line_info in self.instr_line_info:
            line_num, processed_line = line_info
            if not processed_line:
                continue

            # 拆分指令和参数
            parts = processed_line.split(' ')
            instr = parts[0]
            args = parts[1:] if len(parts) > 1 else []

            # 清洗参数：去除逗号，过滤空字符串
            cleaned_args = []
            for arg in args:
                cleaned_arg = arg.replace(',', '').strip()
                if cleaned_arg:
                    cleaned_args.append(cleaned_arg)
            args = cleaned_args

            # 计算当前指令地址（MIPS指令占4字节）
            current_instr_addr = instr_count * 4

            try:
                # 处理伪指令
                if instr in self.pseudo_ops:
                    real_instrs = self._handle_pseudo_instr(instr, args, line_num)
                    for real_instr, real_args in real_instrs:
                        # 汇编单条真实指令
                        hex_code = self._assemble_single_instr(real_instr, real_args, line_num, current_instr_addr)
                        self.machine_codes.append(hex_code)
                        instr_count += 1
                        # 更新当前指令地址（伪指令展开后多条指令）
                        current_instr_addr = instr_count * 4
                else:
                    # 处理真实指令
                    hex_code = self._assemble_single_instr(instr, args, line_num, current_instr_addr)
                    self.machine_codes.append(hex_code)
                    instr_count += 1

            except Exception as e:
                # 捕获单行错误，记录到错误列表，跳过该指令
                error_msg = f"第{line_num}行：{str(e)}"
                self.errors.append(error_msg)
                # 打印实时错误提示
                print(f"❌ 编译错误：{error_msg} → 跳过该指令")
                continue  # 跳过当前错误指令，处理下一行

        # 汇总错误信息
        if self.errors:
            print(f"\n📋 编译完成，共检测到{len(self.errors)}个错误：")
            for idx, err in enumerate(self.errors, 1):
                print(f"   {idx}. {err}")
        else:
            print("\n✅ 编译完成，无错误！")

    def generate_coe_file(self, output_file):
        """
        生成Xilinx Vivado COE格式文件（即使有错误，仍生成合法指令的COE文件）
        """
        depth = len(self.machine_codes)
        if depth == 0:
            raise Exception("无有效机器指令，无法生成COE文件（请检查输入汇编文件是否包含有效指令）")

        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                # 写入COE文件头部
                f.write(f'; This .COE file specifies the contents for a block memory of depth={depth}, and width=32.\n')
                f.write('; 注意：编译过程中存在错误指令（已跳过），错误信息见编译日志\n')
                f.write('memory_initialization_radix=16;\n')
                f.write('memory_initialization_vector=\n')

                # 写入机器指令序列
                for i, hex_code in enumerate(self.machine_codes):
                    if i == depth - 1:
                        # 最后一行加分号
                        f.write(f'{hex_code};\n')
                    else:
                        f.write(f'{hex_code},\n')

            print(f"\n✅ COE文件生成成功：{output_file}")
            print(f"📊 指令统计：共生成{depth}条32位机器指令（跳过{len(self.errors)}条错误指令）")

        except Exception as e:
            raise Exception(f"生成COE文件失败：{str(e)}")

def main():
    """
    主函数：接收用户输入，执行汇编流程
    """
    assembler = MIPSAssembler()

    # 输入输出文件路径
    try:
        input_assembly = input("请输入MIPS汇编文件路径（如：input.asm）：").strip()
        output_coe = input("请输入输出COE文件路径（如：output.coe）：").strip()

        # 处理汇编文件（捕获单行错误，跳过继续）
        assembler.process_file(input_assembly)
        
        # 生成COE文件（仅包含合法指令）
        if assembler.machine_codes:
            assembler.generate_coe_file(output_coe)
        else:
            print("❌ 无合法指令可生成COE文件！")

    except Exception as e:
        # 仅捕获标签收集/文件操作等全局错误
        print(f"❌ 全局错误（无法继续编译）：{str(e)}")

if __name__ == "__main__":
    main()