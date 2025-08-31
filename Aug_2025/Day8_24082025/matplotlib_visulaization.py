import  matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[6,7,8,9,10]


# plt.scatter(x,y,color='green',label ="Sample Visualization")
# plt.xlabel("X Input")
# plt.ylabel("Y Input")
#plt.legend()
# plt.show()


#SCATTER
#-------

# plt.scatter(x,y,c=x,label ="Sample Visualization",cmap="magma")
# plt.xlabel("X Input")
# plt.ylabel("Y Input")
# plt.colorbar()
# plt.legend()
# plt.show()


'''differnt visualization with different marker '''

#PLOT
#----

# plt.plot(x,y,label ="Sample Visualization",marker="*")
# plt.xlabel("X Input")
# plt.ylabel("Y Input")
# plt.legend()
# plt.show()

#BAR CHART
#________


plt.bar(x,y,label ="Sample Visualization")
plt.xlabel("X Input")
plt.ylabel("Y Input")
plt.legend()
plt.show()

# plt.hist(x,color="green",align="left",bins=10)
# plt.show()


