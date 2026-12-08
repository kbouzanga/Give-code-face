# Trotro Fare Estimator (GH₵)

# Distance bands: (upper limit in km, base fare)
# Edit these values to match real fares.
DISTANCE_BANDS = [
    (5, 2.00),      # Short trip
    (15, 4.00),     # Medium trip
]
LONG_TRIP_FARE = 7.00     # Long trip (above the last band)

PEAK_RATE = 0.20          # Peak time adds 20% to the fare
STUDENT_DISCOUNT = 0.25   # Students get 25% off


def ask_yes_no(question):
    """Keep asking until the user answers yes or no."""
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer yes or no.")


def get_base_fare(distance):
    """Find the distance band and return its base fare."""
    for limit, fare in DISTANCE_BANDS:
        if distance <= limit:
            return fare
    return LONG_TRIP_FARE


def main():
    while True:
        text = input("Enter the distance in km: ")

        # Reject anything that is not a number
        try:
            distance = float(text)
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        # Reject zero or negative distances
        if distance <= 0:
            print("Distance must be greater than zero.\n")
            continue

        is_peak = ask_yes_no("Is it peak time?")
        is_student = ask_yes_no("Are you a student?")

        fare = get_base_fare(distance)

        if is_peak:
            fare = fare + fare * PEAK_RATE
        if is_student:
            fare = fare - fare * STUDENT_DISCOUNT

        fare = round(fare, 2)

        print(f"\nDistance         : {distance:g} km")
        print(f"Peak time        : {'Yes' if is_peak else 'No'}")
        print(f"Student discount : {'Applied' if is_student else 'Not applied'}")
        print(f"Estimated fare   : GH₵{fare:.2f}\n")

        if not ask_yes_no("Estimate another fare?"):
            break

    print("Safe travels!")


main()

