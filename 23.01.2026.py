# data = [
#     {'id':'2','name': 'ratnesh_2'},
#     {'id':'1','name': 'ratnesh_1'},
#     {'id':'3','name': 'ratnesh_3'},

# ]
# id = [];
# for i in data:
#     id.append(i["id"]);

# id.sort();


# sorted=[];

# for i in id:
#     for j in data:
#         if(j["id"]==i):
#             sorted.append(j);

# print(sorted);



# Collision , hashing


# Set
#union returns new set 
# not update the main 
# a = {1,2,3};
# b = {3,4,5};

# print(a);
# print(b);
# c = a.union(b);
# d = a.intersection(b);
# e = c-d
# f=a-b;
# print (c);
# print (d);
# print (e);
# print (f);

#syntax ,basic
#fibonaci less 
#prime no . good 
#gate open adn close  100 gate  question 
#find the unique elments
#find the first repeating elemtn in a list using a set

# a=[3,5,3,1,4,5,2];
# b=set(a);
# for i in range len(a):
#     if i == b[i]:
#         print b[i];


#they not expect optimziation o- just solve it , do th equestion with what they asked wof 
#brute force is enough - 10lpa for



# a = [3, 5, 3, 1, 4, 5, 2]

# b= set()

# for x in a:
#     if x in b:
#         print(x);
#         break
#     b.add(x)


# print(b);



#function - try not to use print or something on functin use return thingsn 

# def get(a=0,b=1):
#     c= a+b;
#     return c;

# print(get(5,));

# def max(a,b):
#     if(a>b):
#         return a;
#     return b;

# # print(max(5,9));
# #LEN NOT INCLUDES last value 
# a=[12,2,3,4,5];
# r=a[0];
# for i in range(len(a)): 
#     # l=max(r,a[i+1]);
#     r=max(r,a[len(a)-1]);

# print(r);


# x=[];
#second largestr - heap can ve yserd 
# for i in range(len(a)): 
#     # l=max(r,a[i+1]);
#     r=max(r,a[len(a)-1]);
#     x.append(r);

# print(x);

# def larger(a,b):
#     if a>b:
#         return a;
#     return b;

# def findgt(arr):
#     mx=arr[0];
#     for i in range(1,len(arr)):
#         mx =larger(mx,arr[i]);
#     return mx;


# def seclargest(nums):
#pyuthon return none if not wirten tto return anythibng . 

# def f1():
#     print("Hello");
# def f2():
#     return f1();

# print(f2()); //HEllo and adn non eprinted

# python tutor visulaize
#auto maticaly function returns non ein python ]
#other language null = pyton is none
# def f1():
#     return 10;
# def f2():
#     print(f1());

# print(f2());


# def f1():
#     return 5;
# def f2():
#     return f1;
# # print(f2()());  //f2 is just actins as simplef2 it will execute direct f2() work as 
# print(f2());


# function can return multiple valeus and it will return tuple by default - 
# def calculate(a,b):
#     sum=a+b;
#     diff = a-b;
#     mul=a*b;
#     return sum,diff;
#     # return [sum,diff]; '''// will retrurn list and esle tuple '''
#     # return [sum,diff];
# # print(calculate(3,4));
# # print(type(calculate(3,4)));
# # ans1 = calculate(3,4);
# sum,mul = calculate(3,3,2)
# print(sum);

# def test():
#     return 10;
#     return 20;

# print(test);

# make interview interactive keep expaoling things one ach line . we can ask questions as well to interact make thing work 
#  

