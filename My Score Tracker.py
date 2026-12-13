import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
scores = [178, 975, 478, 675, 578, 875, 778]

plt.plot(days, scores)
plt.show()

plt.barh(days, scores)
plt.title('My Quiz score Tracker.')
plt.xlabel('Day of the week')
plt.ylabel('Score')
plt.grid(True)
plt.show()

plt.barh(days, scores, color='purple')
plt.title('My Quiz score Tracker.')
plt.xlabel('Day of the week')
plt.ylabel('Score')
plt.grid(True)
plt.show()

plt.barh(days, scores, color='red')
plt.title('My Quiz score Bar Chart.')
plt.xlabel('Day of the week')
plt.ylabel('Score')
plt.show()