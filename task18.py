record = ("BSCS-07", "Bilal", (78, 85, 90))
roll, name, marks = record
marks_list = list(marks)
marks_list.append(88)
marks_list.sort(reverse=True)
print(roll, name, marks_list, marks_list[0], len(marks_list))
