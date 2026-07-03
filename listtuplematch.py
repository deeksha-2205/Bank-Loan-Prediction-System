#loop

i=1
for i in range(1,9):
   print(i)

#while

#while 
i=0
print("while loop")
while i<=9:
    print(i)
    i+=3

#list

items=["fan", "AC", "televison"]
print(items)

items[2]="TV"
 
print(items)

#tuple

sports=("Cricket","Tennis","Football")
print(sports)


#Set

hobby={"Dancing", "Drawing", "cooking", "Dancing", "painting"}
print(hobby)


#match

weather = "sunny"

match weather:
    case "sunny":
        print("Hot day")
    case "rainy":
        print("Take umbrella")
    case _:
        print("Unknown weather")