import random


random.seed(100)    # 固定随机种子（保证每次生成的数据一致，可删除）
amount = 100        # 需要生成的卫星数量

# 生成txt文件
with open("卫星信息.txt", "w", encoding="utf-8") as f:
    for satellite_id in range(1, amount+1):  # 卫星id从1到10
        # 1. 生成通信时延列表（长度10，自身时延为0，其他为5~30之间的一位小数）
        delay_list = []
        for other_id in range(1, amount+1):
            if satellite_id == other_id:
                delay_list.append(0.0)  # 自身通信时延为0
            else:
                # 生成5~30之间的随机一位小数
                delay = round(random.uniform(5, 30), 1)
                delay_list.append(delay)
        
        # 2. 转换时延列表为字符串格式（保持格式要求）
        delay_str = ", ".join(map(str, delay_list))
        
        # 3. 生成卫星负载（0~100之间的整数）
        load = random.randint(0, 100)
        
        # 4. 生成卫星丢包率（0.01~0.1之间的两位小数，模拟实际场景）
        loss_rate = round(random.uniform(0.01, 0.1), 2)
        
        # 5. 按照指定格式拼接一行数据并写入文件
        line = f"{{{satellite_id}, {{{delay_str}}},  {load},  {loss_rate}}}\n"
        f.write(line)

print("卫星信息.txt文件生成成功！")