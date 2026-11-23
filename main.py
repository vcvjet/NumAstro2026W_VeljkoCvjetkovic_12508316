
#############################################################################

### from stars import Star
import stars

############################################################################



print("\n ################## \n")
sirius = stars.Star("Sirius", 2.06, 1.71, 9940)

sirius.print_info()

siriusA = stars.Star("Sirius A", 2.06, 1.71, 7000)

siriusA.print_info()

siriusB = stars.Star("Sirius B", 2.06, 1.71, 7300)

siriusB.print_info()

print("\n ################## \n")

# Testing siriusA
print(f"Checking {siriusA.name}:")
siriusA.is_FGKM()  # Prints True

print("\n ################## \n")

# Testing siriusB
print(f"Checking {siriusB.name}:")
siriusB.is_FGKM()  # Prints False
print("\n ################## \n")

# Print original sirius
print(sirius)
print("\n ################## \n")

