Theatre_capacity = 0
while Theatre_capacity < 350:
  print("Welcome to Movie Theatre Booking System")
  No_of_tickets = int(input("please enter the no of tickets needed"))

  if No_of_tickets < 0:
    print("You must select alteast one ticket")
    break
  if No_of_tickets > 15:
    print("For each booking we allow to book only 15 tickets or less ")
    break
  if Theatre_capacity + No_of_tickets > 350:
    print("Housefull")
    break

  valid = True
  Ages = []

  for i in range(No_of_tickets):
        age = int(input(f"Enter age of person {i+1}: "))
        Ages.append(age)

        if age < 12:
            valid = False

  if valid:
        Theatre_capacity += No_of_tickets
        print(f"Booking Confirmed for {No_of_tickets} tickets")
        print(f"Total seats booked: {Theatre_capacity}")
  else:
        print("Booking rejected. All persons must be 12 or above.")

print("Theatre booking closed.")
