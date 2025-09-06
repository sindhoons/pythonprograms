def SingleTon(arg):
    D={}
    def Inner():
        if len(D)==0:
            ob=arg()
            D['a']=ob
            return D['a']
    return Inner
@SingleTon
class Movie1():
    def __init__(self):
        self.maxtic=200
    def Booking(self):
        print(f'Available seats are={self.maxtic}')
        seats=int(input('Enter the tickets'))
        if 1<=seats<=self.maxtic:
            self.maxtic-=seats
            print('Booked Successfully')
        else:
            print('Enter valid number')
@SingleTon
class Movie2():
    def __init__(self):
        self.maxtic=150
    def Booking(self):
        print(f'Available seats are={self.maxtic}')
        seats=int(input('Enter the tickets'))
        if 1<=seats<=self.maxtic:
            self.maxtic-=seats
            print('Booked Successfully')
        else:
            print('Enter valid number')            
@SingleTon
class Movie3():
    def __init__(self):
        self.maxtic=100
    def Booking(self):
        print(f'Available seats are={self.maxtic}')
        seats=int(input('Enter the tickets'))
        if 1<=seats<=self.maxtic:
            self.maxtic-=seats
            print('Booked Successfully')
        else:
            print('Enter valid number')
def BMyS():
    print('1.Movie1\n 2.Movie2\n 3.Movie3')
    selection=int(input('select the movie:'))
    if selection==1:
        obj=Movie1()
        obj.Booking()
    elif selection==2:
        obj=Movie2()
        obj.Booking()
    elif selection==3:
        obj=Movie3()
        obj.Booking()
    else:
        print('No movie available')
def PayTM():
    print('1.Movie1\n 2.Movie2\n 3.Movie3')
    selection=int(input('select the movie:'))
    if selection==1:
        obj=Movie1()
        obj.Booking()
    elif selection==2:
        obj=Movie2()
        obj.Booking()
    elif selection==3:
        obj=Movie3()
        obj.Booking()
    else:
        print('No movie available')
user1=BMyS()
print('-------')
user2=PayTM()
print('-------')
user3=BMyS()
print('-------')
user4=PayTM()
print('-------')
            
