'''M4 Range, Ammo allocation calculator'''

print("Hello and welcome to your M4 range, ammo calculator and allocation tool")

print()
print("Before we begin, I will be asking you questions, so I can make the right calculations")

print("")
name_oic = input("What is the rank, last name, and first name of the range OIC: ")
name_rso = input("What is the rank, last name, and first name of the range RSO: ")
range_name = input("What is the name of the range?: ")
total_pax_count = input("What is the total PAX count, that will be on the range?: ")
total_m4_quial = input("What is the total amount of M4 qulifications being fired today: ")
total_ammo = input("What is you total amount of loose 5.56 ammo at your ammo point?: ")
total_ammo_str = int(total_ammo)


'''This section is the calculation section'''

group_zero = 20
total_rds_for_GZ = int(int(total_m4_quial) * int(group_zero))

qual = 40
total_qual_rds = int(int(total_m4_quial) * int(qual))

total_rds_needed = int(int(total_rds_for_GZ) + int(total_qual_rds))
total_rds_needed_str = int(total_rds_needed)

total_ammo_qual = int(int(total_ammo) / int(60))
 

print()
print("======================================================================================")


'''This section will be the summery section'''
print()
print("SUMMERY")

print()
print("Admin information section")
print(f"Name of OIC:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{name_oic}")
print(f"Name of RSO:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{name_rso}")
print(f"Range Name:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{range_name}")
print(f"Total PAX count:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{total_pax_count}")
print(f"Total M4 qualifications:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{total_m4_quial}")
print(f"Total loose 5.56 ammo at ammo point:>>>>>>>>>>>>>>>>>>>>>>>>>{total_ammo}")

print()
print("ammo allocation")
print(f"Total rounds needed for group and zero:>>>>>>>>>>>>>>>>>>>>>>{total_rds_for_GZ}")
print(f"Total rounds needed for M4 qualification:>>>>>>>>>>>>>>>>>>>>{total_qual_rds}")
print(f"Total M4 quals that can be done with your ammo allocation:>>>{total_ammo_qual}")
print(f"Overall total rounds needed for this range:>>>>>>>>>>>>>>>>>>{total_rds_needed}")

if total_rds_needed_str >= total_ammo_str:
  print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>You do not have enough ammo to qualify all PAX")
else:
 print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>You have enough ammo to qualify all PAX")

