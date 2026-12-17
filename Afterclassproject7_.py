print("_"*7,"Student App Access Manager","_"*7)and ("\n")
print("#"*4,"Identity Operator Checker","#"*4)

student_age = 15


app_name = "Coding App"


approved_apps = ["coding app", "learning app", "drawing app"]
restricted_apps = ["gaming app", "social media app"]


permission_bits = 0b011

# Identity Operator Check
print("--- Identity Operator Check ---")

if type(student_age) is int:
    print("The student age is stored as a number.")

if type(student_age) is not str:
    print("The student age is not stored as text.")


print("\n--- Membership Operator Check ---")

if app_name.lower() in approved_apps:
    print(app_name.lower() + " is an approved student app.")

if app_name.lower() not in restricted_apps:
    print("The app is not in the restricted list.")


print("\n--- App Permission Settings ---")

print("Permission bits:", bin(permission_bits))

camera_permission = permission_bits & 0b001
microphone_permission = permission_bits & 0b010
storage_permission = permission_bits & 0b100

print("Camera permission:", "Enabled" if camera_permission else "Disabled")
print("Microphone permission:", "Enabled" if microphone_permission else "Disabled")
print("Storage permission:", "Enabled" if storage_permission else "Disabled")


print("\n--- Bit Shift Demonstration ---")

camera_bit = 0b001
storage_bit = 0b100

print("Camera bit:", bin(camera_bit))
print("After left shift:", bin(camera_bit << 1))

print("Storage bit:", bin(storage_bit))
print("After right shift:", bin(storage_bit >> 1))


print("\n--- Final Access Result ---")

if app_name.lower() in approved_apps and app_name.lower() not in restricted_apps:
    print("Access granted to " + app_name.lower())
else:
    if app_name.lower() in restricted_apps:
        print("Access denied because the app is restricted.")
    print("Access denied to " + app_name.lower())

