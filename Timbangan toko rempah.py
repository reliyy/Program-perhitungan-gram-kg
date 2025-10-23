
# r1 = float(input("Masukkan berat rempah1: "))
# r2 = float(input("Masukkan berat rempah2: "))
# r3 = float(input("Masukkan berat rempah3: "))
# totalg = round( r1 + r2 + r3) % 1000
# rata2g = round(totalg / 3) % 1000
# rkg = round(rata2g // 1000)
# kg = (totalg  // 1000)



# print(f"total= {totalg}g = {kg}kg; Rata-Rata = {rata2g}g = {rkg}kg ")






r1, r2, r3 = map(int, input("Masukkan 3 berat rempah (gram): ").split())


total = r1 + r2 + r3
rata = total // 3  


total_kg = total // 1000
total_g = total 
rata_kg = rata // 1000
rata_g = rata 


print(f"Total ={total_g}g = Total = {total_kg}kg; Rata-Rata = {rata_g}g = {rata_kg}kg")
