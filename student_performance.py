print("<<STUDENT PERFORMANCE EVALUATOR>>")
percent=float(input("Enter your percentile: "))
if percent >= 90 :
    print("excellent performance"),
elif percent >= 80:
    print("very good performance"),
elif percent >= 70:
    print("good performance"),
elif percent >= 60:
    print("average performance"),
else:
    print("poor performance")