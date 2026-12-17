# Safe Radiation Dose Calculator for Cancer Treatment
# Mahmoud Sayed Hussein

print("="*55)
print("   SAFE RADIATION DOSE CALCULATOR")
print("   For Cancer Treatment - Physics + Medicine")
print("="*55)

weight = 70
tumor_size = 3.5
sessions = 10

print(f"Patient Weight: {weight} kg")
print(f"Tumor Size: {tumor_size} cm")
print(f"Total Sessions: {sessions}")
print("-"*55)

total_dose = weight * 0.8
dose_per_session = total_dose / sessions

print(f"Total Safe Dose: {total_dose:.1f} Gray")
print(f"Dose Per Session: {dose_per_session:.1f} Gray")
print("-"*55)

if dose_per_session <= 6:
    print("Result: SAFE - Dose is within safe medical limit")
    print("Treatment can continue safely")
else:
    print("Result: WARNING - Dose is too high")
    print("Doctor must reduce dose")

print("="*55)
