annual_sal=float(input("enter the salary"))
portion_saved=float(input("Enter the percent of your salary to save, as a decimal:"))
total_cost=float(input("Enter the cost of your dream home:"))

down_pay=0.25*total_cost

monthly_sal=annual_sal/12

net_savings=0
r=0.04
months=0

while net_savings<down_pay:
    net_savings+=net_savings*(r/12)
    net_savings+= monthly_sal*portion_saved
    months+=1

print(f"the no.of for to achevie the dream house is {months}")