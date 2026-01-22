import matplotlib.pyplot as plt
from matplotlib_venn import venn3

rock_fans = {101, 102, 103, 105, 107, 109, 110, 112, 115, 118}
pop_fans  = {102, 104, 105, 106, 108, 110, 111, 113, 115, 117}
jazz_fans = {103, 105, 108, 110, 112, 114, 115, 116, 119, 120}

# 1) Загальне охоплення (union)
all_unique = rock_fans | pop_fans | jazz_fans
print("1) Унікальні користувачі (хоча б 1 жанр):", len(all_unique))
print("ID:", sorted(all_unique))

# 2) Слухали всі три (intersection)
all_three = rock_fans & pop_fans & jazz_fans
print("\n2) 'Меломани' (всі 3 жанри):", len(all_three))
print("ID:", sorted(all_three))

# 3) 'Чисті рокери' (тільки rock)
pure_rock = rock_fans - (pop_fans | jazz_fans)
print("\n3) 'Рокери' (rock і не pop, не jazz):", len(pure_rock))
print("ID:", sorted(pure_rock))

# 4) Рівно два жанри
exactly_two = ((rock_fans & pop_fans) | (rock_fans & jazz_fans) | (pop_fans & jazz_fans)) - all_three
print("\n4) Два жанри:", len(exactly_two))
print("ID:", sorted(exactly_two))
# 5) Лише один жанр
only_one = (rock_fans ^ pop_fans ^ jazz_fans) - exactly_two
print("\n5) Лише один жанр:", len(only_one))
print("ID:", sorted(only_one))# Дані множини користувачів, які слухають різні жанри музики


rock_fans = {101, 102, 103, 105, 107, 109, 110, 112, 115, 118}
pop_fans  = {102, 104, 105, 106, 108, 110, 111, 113, 115, 117}
jazz_fans = {103, 105, 108, 110, 112, 114, 115, 116, 119, 120}

plt.figure(figsize=(6, 6))
venn3([rock_fans, pop_fans, jazz_fans], set_labels=("Rock", "Pop", "Jazz"))
plt.title("Перетин аудиторій за жанрами")
plt.show()
