from datetime import datetime, timedelta

# --- CONFIGURATION ---
START_DATE = datetime(2025, 12, 30)
NUM_WORKOUTS = 100
WEEKDAY_TIME = "19:00"
WEEKEND_TIME = "13:00"
DURATION_MINUTES = 90

ROUTINES = [
    "Day A: Upper Push + Core",
    "Day B: Lower Body",
    "Day C: Upper Pull + Arms",
    "Day D: HIIT + Mobility / Light Core",
]

def generate_ics():
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Gym Routine Generator//EN",
        "CALSCALE:GREGORIAN"
    ]

    current_date = START_DATE
    
    for i in range(NUM_WORKOUTS):
        # Determine the routine
        routine_name = ROUTINES[i % len(ROUTINES)]
        
        # Check if weekend (5 = Saturday, 6 = Sunday)
        if current_date.weekday() >= 5:
            time_str = WEEKEND_TIME
        else:
            time_str = WEEKDAY_TIME
            
        # Create start and end datetimes
        hour, minute = map(int, time_str.split(':'))
        start_dt = current_date.replace(hour=hour, minute=minute)
        end_dt = start_dt + timedelta(minutes=DURATION_MINUTES)
        
        # Format for ICS: YYYYMMDDTHHMMSS
        dtstart = start_dt.strftime("%Y%m%dT%H%M%S")
        dtend = end_dt.strftime("%Y%m%dT%H%M%S")
        
        # Add event to list
        lines.append("BEGIN:VEVENT")
        lines.append(f"SUMMARY:🏋️ {routine_name}")
        lines.append(f"DTSTART:{dtstart}")
        lines.append(f"DTEND:{dtend}")
        lines.append(f"DESCRIPTION:Workout {i+1} in rotation")
        lines.append("END:VEVENT")
        
        # Move to the next gym day (Every other day = +2 days)
        current_date += timedelta(days=2)

    lines.append("END:VCALENDAR")

    with open("my_gym_schedule.ics", "w") as f:
        f.write("\n".join(lines))
    
    print(f"Success! 'my_gym_schedule.ics' created with {NUM_WORKOUTS} workouts.")

if __name__ == "__main__":
    generate_ics()
