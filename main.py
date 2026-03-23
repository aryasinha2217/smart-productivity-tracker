import matplotlib.pyplot as plt
plt.style.use('ggplot')
plt.figure(figsize=(6,4))
import json
from datetime import datetime

# File to store data
FILE_NAME = "logs.json"

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def log_activity():
    name = input("Enter activity name: ")
    while True:
        category = input("Enter category (study/distraction): ").lower()
        if category == "study" or category == "distraction":
            break  # This exits the loop if input is valid
        else:
            print("Invalid category. Enter 'study' or 'distraction'")

    start = input("Start time (HH:MM): ")
    end = input("End time (HH:MM): ")

    activity = {
        "name": name,
        "category": category,
        "start": start,
        "end": end,
        "date": str(datetime.now().date())
    }

    data = load_data()
    data.append(activity)
    save_data(data)

    print("Activity logged successfully!")

def main():
    while True:
        print("\n1. Log Activity")
        print("2. Show Summary")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            log_activity()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

def calculate_minutes(start, end):
    start_hour, start_min = map(int, start.split(":"))
    end_hour, end_min = map(int, end.split(":"))

    start_total = start_hour * 60 + start_min
    end_total = end_hour * 60 + end_min

    # Handle crossing midnight
    if end_total < start_total:
        end_total += 24 * 60

    return end_total - start_total

def show_summary():
    data = load_data()

    total_study = 0
    total_distraction = 0

    for activity in data:
        minutes = calculate_minutes(activity["start"], activity["end"])

        if activity["category"] == "study":
            total_study += minutes
        else:
            total_distraction += minutes

    total_time = total_study + total_distraction

    if total_time == 0:
        print("No data available")
        return

    score = (total_study / total_time) * 100

    print("\n--- DAILY SUMMARY ---")
    print(f"Study Time: {total_study} minutes")
    print(f"Distraction Time: {total_distraction} minutes")
    print(f"Productivity Score: {round(score, 2)}%")
    show_insights(total_study, total_distraction)
    show_graph(total_study, total_distraction)

def show_insights(total_study, total_distraction):
    print("\n--- INSIGHTS ---")

    if total_study > total_distraction:
        print("Good job! You are spending more time studying.")
    elif total_study < total_distraction:
        print("You are spending too much time on distractions.")
    else:
        print("Study and distraction time are equal. Try to improve.")

    if total_distraction > 180:
        print("Warning: High distraction time. Reduce it.")

    if total_study >= 240:
        print("Excellent! You studied for more than 4 hours.")

def show_graph(total_study, total_distraction):
    import matplotlib.pyplot as plt

    labels = ["Study", "Distraction"]
    values = [total_study, total_distraction]
    colors = ["#4CAF50", "#F44336"]  # Green & Red

    plt.figure()

    bars = plt.bar(labels, values, color=colors, edgecolor='black', alpha=0.85)

    plt.title("Productivity Analysis", fontsize=16)
    plt.xlabel("Category")
    plt.ylabel("Time (minutes)")

    # Add values on top of bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, height,
                 f"{int(height)}",
                 ha='center', va='bottom')

    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.show()

if __name__ == "__main__":
    main()