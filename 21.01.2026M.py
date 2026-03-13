# # print("Hello worlds");
# a = 5;
# a =7;
# a="hell";
# print(a.replace("h","H"));
# print(a.upper());
# print(a.count("l"));

# print(len(a));

# url = "https://site.com/search?q=python&sort=latest"
# print(url.replace("//","2").replace("&","2"));

# arr = [1,2,3,4]; // type(4)-> str
# arr.append('2');
# print(arr);
# arr[-1]//reverse iteratee
#slicing important

# a = [1,2,3,4,5,6,7,8,9];
#ask for constraints in interviews - do accorinly 
#2<k<1000, 10<n<10*8
# arr = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
# k = 4

# ans = []
# for i in range(0, len(arr), k):
#     ans.append(arr[i:i+k])

# print(ans)


#array functions 
#extends vs append 
# c = arr.append(arr2); // returns none - > apped or extend return nothing they just update the list
# arr = [2,3,4,5,0];
# arr.sort();
# print(arr);
#sort vs sorted -> sort - return nothing update value but sorted return a new list 


# a =[1,2,3,4,5];
# # b= "ratnesg";
# # a =list(b);


# # res= []
# # for i in range(len(a)-1,-1,-1):
# #     res.append(a[i]);

# # print(res);
# start = 0;
# end = len(a)-1;
# while(end>start):
#     temp = a[start];
#     a[start] = a[end];
#     a[end] = temp;  
#     start=start+1;
#     end=end-1;


# print(a);

# #String revrse - bad way this vecasue strings are imbuable nad tis creating each loop times of new string in storage
#     # best way will be we will create alist usogn that srring a perform teh normal array operation - 
# st = '12345';--> convert tgisto list
# new_st =''
# for i in range(len(st)-1,-1,-1):
#     new_st +=st[i]

# print(new_st);
#while loop - where control indexes and dont know the exact index use. 
#loops- try to yse while loop

# low=0
# high=10

# while(low<high):
#     print(low,high)
#     low +=1;
#     high -=1;




a = [2,3,5,6,8];
# target = 8;
# for i in range(0,len(a)):
#     for j in range(0,len(a)):
#         if(a[i]+a[j]==target)
#             return true;
        # // go upto 9 from 0

# for i in range(10):  #range(3,8)-->3,4,5,6,7
#     print(i)


# # enumerate - function which return index and value /
# #we do not prefer using it becvauae we can access the valu eusign normal indexing. we  can mpt ,amanipulate array this way
# for i,v in enumerate(a):  
#     print(i,v)

# #witbout enumerate we can update values easily . 
# for i in range(len(a)):
#     print(i)

#contunyue adn break
b= [1,2,30,4,6];
# for i in range(len(b)):
#     if b[i]==30:
#         print(b[i]);
#         break;
#     print(b[i]);

for i in range(len(b)):
    b[i]=b[i]*10;
    print(b[i]);

print(b);


def hello():
    print("HEllo");

hello(); 
#List comprehension
