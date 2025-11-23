# Initialize variables to None to handle potential errors later
age = None
years_since_license = None
years_as_customer = None
number_of_accidents = None

# --- Get Age ---
age_str = input("Please enter your age: ")
try:
    age = int(age_str)
except ValueError:
    print("Invalid input. Age must be a valid integer.")
    exit()  # Exit if conversion fails

# --- Get License Years ---
year_since_license_str = input("How many years ago did you get your driving license? ")
try:
    years_since_license = int(year_since_license_str)
except ValueError:
    print("Invalid input. License years must be a valid integer.")
    exit()

# --- Get Customer Years ---
years_as_customer_str = input(
    "How many years have you been a customer of our insurance company? "
)
try:
    years_as_customer = int(years_as_customer_str)
except ValueError:
    print("Invalid input. Customer years must be a valid integer.")
    exit()

# --- Get Number of Accidents ---
number_of_accidents_str = input("How many accidents have you had ? ")
try:
    number_of_accidents = int(number_of_accidents_str)
except ValueError:
    print("Invalid input. Number of accidents must be a valid integer.")
    exit()

# --- Validate Inputs (Now that we know they are integers) ---
if (
    age <= 0
    or years_since_license < 0
    or years_as_customer < 0
    or number_of_accidents < 0
):
    print("Error: Age must be positive, and other values cannot be negative.")
    exit()

# --- Your existing logic for assigning the offer ---
offer_levels = ["Green", "Blue", "Orange", "Red", "No offer"]
assigned_offer = ""

# Determine Initial Offer using Corrected Conditions and elif
if age < 25 and years_since_license <= 2:  # Condition 1: Young, New License
    if number_of_accidents != 0:
        assigned_offer = offer_levels[4]  # No offer
    else:
        assigned_offer = offer_levels[3]  # Red

elif (age < 25 and years_since_license > 2) or (
    age >= 25 and years_since_license <= 2
):  # Condition 2: Young+Experienced OR Older+New
    if number_of_accidents != 0:
        assigned_offer = offer_levels[4]  # No offer
    else:
        assigned_offer = offer_levels[2]  # Orange

elif age >= 25 and years_since_license > 2:  # Condition 3: Older, Experienced License
    if number_of_accidents == 0:
        assigned_offer = offer_levels[1]  # Blue
    elif number_of_accidents == 1:
        assigned_offer = offer_levels[2]  # Orange
    elif number_of_accidents == 2:
        assigned_offer = offer_levels[3]  # Red
    else:  # 3 or more accidents
        assigned_offer = offer_levels[4]  # No offer

# --- Apply Loyalty Discount ---
final_offer = assigned_offer

if years_as_customer >= 5 and assigned_offer in ["Blue", "Orange", "Red"]:
    if assigned_offer == offer_levels[1]:  # Blue -> Green
        final_offer = offer_levels[0]
    elif assigned_offer == offer_levels[2]:  # Orange -> Blue
        final_offer = offer_levels[1]
    elif assigned_offer == offer_levels[3]:  # Red -> Orange
        final_offer = offer_levels[2]  # Corrected typo: = instead of ==

# --- Print Final Result ---
if not final_offer:
    print(
        "Error: Could not determine offer based on inputs."
    )  # Handle cases where no condition was met
else:
    print(f"You are eligible for the {final_offer} offer.")
