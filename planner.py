def generate_schedule(subjects, hours_list):
    schedule = []
    time = 9  # Start time (9 AM)

    for i in range(len(subjects)):
        start_time = time
        end_time = time + hours_list[i]

        schedule.append(
            f"{subjects[i]}: {start_time}:00 - {round(end_time,2)}:00"
        )

        time = end_time + 0.5  # 30 min break

    return schedule