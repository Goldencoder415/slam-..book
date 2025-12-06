import sys
def initial_slambook():
    rows, cols = int(input("please enter number of yours")),5
    slam_book = []
    print(slam_book)
    for i in range (rows):
        print("\nEnter contact %d details in the following order (ONLY):" % (i+1))
        print("NOTE: * indicates mandotary feilds")
        print("..............................................................................")
        temp=[]
        for j in range (cols):
            if j == 0:
                temp.append(str(input("Enter a name*: ")))
        if temp[j] =='' or temp[j] == '':
            sys.exit(
                "Name is a mandotary feild. Process exiting due to blank feild..."
            )
            if j == 1:
                temp.append(str(input("Enter a number*: ")))
            if j == 2:
                temp.append(str(input("Enter something about your freind: ")))
                if temp[j] =='' or temp[j] == '':
                    temp[j] = None
            if j == 3:
                temp.append(str(input("Enter date of birth(dd/mm/yy): ")))
                if temp[j] =='' or temp[j] == '':
                    temp[j] = None
            if j == 4:
                temp.append(str(input("Enter category(Family/Freind/Work/Other): ")))
                if temp[j] =="" or temp[j] == '':
                    temp[j] = None
        slam_book.append(temp)
        print(slam_book)
        return slam_book
    def menu():
                   print("************************************************************************************")
                   print("\t\t\t SMARTPHONE DIRECTORY",flush=False)
                   print("************************************************************************************")
    print("1. Add a new contact")
    print("6. Exit phonebook")
    
def add_contact(pb):
     dip = []
     for i in range (len(pb[0])):
          if i == 0:
                dip.append(str(input("Enter a name*: ")))
          if i == 1:
                dip.append(str(input("Enter a number*: ")))
          if i == 2:
                dip.append(str(input("Enter email adress: ")))
          if i == 3:
                dip.append(str(input("Enter date of birth(dd/mm/yy): ")))
          if i == 4:
                dip.append(str(input("Enter category(Family/Freind/Work/Other): ")))
     pb.append(dip)
     return pb
def thanks():
     print
     ("*************************************************************************************")
     print("Thanks you for using our Slam book.")
     print("PLease visit again.")
     print("*************************************************************************************")
     sys.exit("have a nice day ahead!")
     print("************************************************************************************"
          )
     print("Hello dear freinds,welcome to our slam book") 
     print("you may now proceed to explore this slam book and fill your details about your freinds")
     print(".........................................................................."
          )
     
     ch = 1
     pb= initial_slambook()
     while ch in (1,2,3,4,5):
          ch  = menu()
          if ch == 1:
               pb - add_contact(pb)
     else:
               thanks()

