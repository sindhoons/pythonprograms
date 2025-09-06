def Outer(arg):
    def Inner():
        ob=arg()
        return ob
    return Inner
@Outer
class Sample():
    def __init__(self):
        print('Constructor is executing')
    def M1():
        print('M1 of class Sample')
obj1=Sample()
obj2=Sample()

