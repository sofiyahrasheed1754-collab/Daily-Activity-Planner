#Ask for temperature
temperature=int(input("What's todays temperature in celcius?"))

#Choose an activity
if temperature > 20:
    activity="outdoor playing"
else:
    activity="indoor reading"
    print("Your today's activity is-", activity)

#Ask whether it's raining
raining=input("Is it raining today(yes/no)?")
if raining=="yes":
    print("Involve in an indoor activity or use an umbrella.")

#Check homework time
homeworktime=int(input("How long is your homework gonna take(min)?"))
if homeworktime > 90:
    break_1="yes"
    print("A short break for 20 minutes.")
else:
    break_1="no"
    print("No  break needed.")

#Ask about free time
freetime=input("Do you have free time(yes/no)?")
if freetime=="no":
    task="Planning "
    print("You should involve in-", task, ".")
else:
    task="hobby"
    print("You should engage in a-", task, ".")

#Final Summary
print("=====Activity Planner=====")
print("Temperature-", temperature)
print("Activity chose-", activity)
print("Rainig-", raining)
print("Study Break-", break_1)
print("Final Task-", task)
print("==========================")