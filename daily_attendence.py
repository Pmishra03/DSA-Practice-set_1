def daily_attendence():
    print('Enter ur name')
    name = input()
    print('Enter ur Password')
    password = input()
    if password != name + "@1":
        print('Excess denied!')
        return
    total_days = 30
    present_days = 0
    print('Hi {}, Good to see u!'.format(name))
    print('enter ur attendence for today!')
    for day in range(1, total_days +1):
        
        attendence = input(f"Day {day} - Enter your attendance (P/A): ")
        if attendence == 'P':  
            present_days += 1
            print("Marked Present")
            print("Thank you!\n")
        else:
            print("Marked Absent")
            print("Thank you!\n")

    
    
    print(f'total attendence = {present_days}/{total_days}days')
    if present_days >= 25:
        print('Exelent')
    else:
        print("Many more days to attende")
        
daily_attendence()