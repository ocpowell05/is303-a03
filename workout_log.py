'''
Owen Powell
IS 303 - A03

Workout Log
This program tracks workouts and produces workout statistics.

Inputs:
- Number of workouts (int)
- For each workout: type of workout (string), length of workout (int), calories burned(int)

Processes:
- Collect workout data into a list of dictionaries
- Accumulator: calculate total calories burned and average workout length
- Min/Max: find the longest workout
- Filter: filter by exercise type

Outputs:
- Print each workout, length, and calories burned
- Print total length, average workout length, longest workout, and filtered list of exercise types
'''
#Intro Message
intro_message = ("This is your workout tracker! Enter in your workouts by exercise type (Running, Weights, Yoga, Cross-fit)")
print(intro_message)
workouts = []
add_more = "yes"
while add_more == "yes":
    #inputting workout info
    workout_type = input("Type of workout: ").title()
    workout_length = int(input("Workout Length (in minutes): "))
    calories_burned = int(input("Calories burned: "))

    #storing info in a list of dictionaries
    workouts_dict = {"type":workout_type, "length":workout_length, "calories":calories_burned}
    workouts.append(workouts_dict)

    #user can keep going or end their inputs
    add_more = input("Add another workout? (yes/no) ").lower()

#Accumulator
total_calories_burned = 0
for i in workouts:
    total_calories_burned = total_calories_burned + i["calories"]

#Finding average workout length
total_workout_length = 0
for i in workouts:
    total_workout_length = total_workout_length + i["length"]
average_workout_length = total_workout_length/len(workouts)


#Find the longest workout
longest_workout = workouts[0]
for i in workouts:
    if i["length"] > longest_workout["length"]:
        longest_workout = i

#Filter By Exercise Type
type_dict = {}
for i in workouts:
    if i["type"] in type_dict:
        type_dict[i["type"]] = type_dict[i["type"]] + 1
    else:
        type_dict[i["type"]] = 1

#OUTPUTS
print(f"---Workouts Summary---")
for i in workouts:
    print(f"Type: {i["type"]} - {i["length"]} minutes - Calories Burned: {i["calories"]}")

print(f"Total Calories Burned: {total_calories_burned}")
print(f"Average Workout Length: {average_workout_length} minutes")
print(f"Longest Workout: {longest_workout["type"]} - {longest_workout["length"]} minutes - Calories Burned: {longest_workout["calories"]}")

for type, count in type_dict.items():
    print(f"Number of {type} workouts: {count}")
