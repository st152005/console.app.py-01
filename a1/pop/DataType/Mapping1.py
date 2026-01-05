'''
example for mapping datatype like dict
'''

subjects={}

print (subjects)

print(type(subjects))

examresult={"rno": 1001, "sname": "xx", "mark1": 56.5, "mark2": 45}

print(examresult)

examresult["total"]=examresult["mark1"] + examresult["mark2"]
examresult["avg"]=examresult["total"] / 2
examresult["result"]="Pass" if examresult["mark1"] > 34.4 and examresult["mark2"] else "Fail"
print(examresult)

'''
output:
{}
<class 'dict'>
{'rno': 1001, 'sname': 'xx', 'mark1': 56.5, 'mark2': 45}
{'rno': 1001, 'sname': 'xx', 'mark1': 56.5, 'mark2': 45, 'total': 101.5, 'avg': 50.75, 'result': 'Pass'}
'''
