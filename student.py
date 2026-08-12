# 1. 准备一份学生成绩数据（列表套字典）
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78},
    {"name": "赵六", "score": 92},
    {"name": "孙七", "score": 88}
]

# 2. 使用 sorted() 函数进行排序
# key=lambda x: x['score'] 表示按照字典中 'score' 键的值进行排序
# reverse=True 表示降序排列（从高分到低分），如果不加则默认为升序
sorted_students = sorted(students, key=lambda x: x['score'], reverse=True)

# 3. 打印排序后的结果
print("🏆 班级成绩排行榜（从高到低）：")
print("-" * 30)
for rank, student in enumerate(
