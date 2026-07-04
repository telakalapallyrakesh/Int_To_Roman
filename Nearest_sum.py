#closest sum

def closest_sum(nums,Target):
    closest=nums[0]+nums[1]+nums[2]     # we are assuming intial 3 indicies values are our required output.
    n=len(nums)
    for i in range(n):              
        for j in range(i+1,n):
            for k in range(j+1,n):
                sum=nums[i]+nums[j]+nums[k]

                if abs(closest-Target ) >  abs(sum-Target):  # we are checking the closest differene or not.
                    closest=sum    # we are modifying the closest variable with sum variable, if closest is greater than sum
    return closest
nums=[-1,2,1,-4]
Target=1
print(closest_sum(nums,Target))