#List
nums=[0,1,2,0,15,0,256]
li=[]
count=0

for num in nums:     #Iterating the list
  if num==0:         #checking the zeros
    count+=1         #inicrementing the count
  else:
    li.append(num)   #adding the nn-zero element to lis(li)
for i in range(count):
  li.append(0)       #adding the zeros at end of the list(li)
print(li)