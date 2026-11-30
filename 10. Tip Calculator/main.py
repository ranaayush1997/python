# Here We are creating Tipping Calculator As Per the Members
Total_Amount = float(input("PLEASE ENTER YOUR TOTAL BILL AMOUNT(Rs):-\n"))
Percentage = float(input("What Percentage of Tip You are willing to Give:-\n"))
People = float(input("How Many People are their in which Final Bill will be divided ?\n"))

Tip_Percentage = float((Total_Amount*Percentage)/100)
Final_Bill = float(Tip_Percentage + Total_Amount)
Split_Amount = float(Final_Bill/People)

print(f"Your Old Amount was :- Rs {round(Total_Amount,2)}\n"
      f"Your New Amount after Tipping is :- Rs {round(Final_Bill,2)}\n"
      f"Each Member Need to Pay :- Rs{round(Split_Amount,2)}")
