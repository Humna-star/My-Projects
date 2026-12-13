import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
scores = [850, 370, 520, 940, 680, 270, 450]

plt.plot(days, scores)
plt.show()

plt.plot(days, scores, color='red')
plt.title('My Savings Progress Chart.')
plt.xlabel('Day of the week')
plt.ylabel('Savings')
plt.grid(False)
plt.show()

plt.bar(days, scores, color='pink')
plt.title('My Savings Progress Chart.')
plt.xlabel('Day of the week')
plt.ylabel('Savings')
plt.grid(True)
plt.show()

plt.barh(days, scores, color='purple')
plt.title('How much I spent in a week.')
plt.xlabel('Day of the week')
plt.ylabel('Savings')
plt.show()