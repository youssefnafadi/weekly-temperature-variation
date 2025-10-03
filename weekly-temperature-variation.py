import matplotlib.pyplot as plt

days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
temperature = [28, 30, 27, 26, 29, 31, 32]

plt.plot(days, temperature , marker='o', linestyle='-', linewidth=2)
plt.title("Temperature Variation Over a Week")
plt.xlabel("Days of the Week")
plt.ylabel("Temperature (°C)")
plt.show()