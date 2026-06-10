s1={1,2,3}
s2={4,5,6}
s3=list(zip(s1,s2))
print("zipped pairs from two sets")
print(s3, "\n")
list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
print("paired elements(list2 reversed):")
for x,y in zip(list1, list2[::1]):
    print(x,y)
stocks=["apple", "google", "tesla", "amazon"]
prices=[189.5,175.3,245.8,192.4]
new_dict={stock: price for stock, price in zip(stocks,prices)}
print("final dictionary:",new_dict)
