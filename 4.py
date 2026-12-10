temperatures = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

max_t = max(temperatures)
min_t = min(temperatures)
avg_t = sum(temperatures) / len(temperatures)

above_avg = 0                    
for t in temperatures:
    if t > avg_t:
        above_avg += 1

sorted_temps = sorted(temperatures)

fahrenheit = []                 
for t in temperatures:
    f = t * 9 / 5 + 32
    fahrenheit.append(round(f, 1))

print(f"Температуры: {temperatures}")
print(f"Максимальная: {max_t}°C")
print(f"Минимальная: {min_t}°C")
print(f"Средняя: {round(avg_t, 1)}°C")
print(f"Дней выше средней: {above_avg}")
print(f"Отсортированные: {sorted_temps}")
print(f"В Фаренгейтах: {fahrenheit}")
