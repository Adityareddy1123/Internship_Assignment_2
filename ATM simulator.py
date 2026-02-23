#creating a ATM simulator
initial_balance=10000

#choosing the menu of the ATM simulator
num=int(input("enter the value from the menu:"))
minimum_balance=500
sufficient_balance=minimum_balance
if num==1 and minimum_balance:
          balance=initial_balance
          print("balance:",balance)

if num==2:
          deposit_money=int(input("enter the money to deposit:"))
          after_deposit=initial_balance+deposit_money
          print("money after the deposit:",after_deposit)


if num==3 and sufficient_balance:
          withdraw_money=int(input("enter the money to withdraw:"))
          money_after_withdraw=initial_balance-withdraw_money
          print("balance money after withdraw:",money_after_withdraw)

if num==4:
          print("exit from the simulator")


