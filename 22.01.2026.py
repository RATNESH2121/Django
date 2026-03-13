#Conditional Statement 

#fizzbizz question

# # n = input("Enter the numner");
# n=16;

# for i in range(1,n+1):
#     if(i%3==0 and i%5==0):
#         print("Fizz Buzz");
#     elif(i%3==0):
#         print("Fizz");
#     elif(i%5==0):
#         print("Buzz");
#     else:
#         print(i)
#     i=i+1;


# n=100;
# sumEven =0;
# sumOdd=0;
# # l =  [1,2,3,4,"r"];//if we given list of mixed datatype wie will use instance to identify the datatype nad then only use 

# for i in range(101):
#     if(i%2==0): 
#         sumEven=sumEven+i;
#     else:
#         sumOdd=sumOdd+i;
#     i=i+1;

# print(sumEven);
# print(sumOdd);


    
# n=100;
# sumEven =0;
# sumOdd=0;
# # l =  [1,2,3,4,"r"];//if we given list of mixed datatype wie will use instance to identify the datatype nad then only use 
# #BE good with basics
# l=[1,2,3,4,"r","l","d",3];

# for x in l:
#     # if isinstance(x,(int,float)):
#     if isinstance(x,(int)):
#         if(x%2==0): 
#           sumEven=sumEven+x;
#         else:
#           sumOdd=sumOdd+x;
#         x=x+1;
# #fstring imppropatntl

# print(f'EVEN SUM:{sumEven}');
# print(f"ODD SUM:{sumOdd}");

# #Operator in python 
# #ceil and floor -> floow given by (int(20/3)=6.66 also).

# print(4/2);

#Arithmetic operator 
#assingnment operator 
#a +=1, a=5+1
#a<=x vs a>=x -> a<=x<=b

#2D array - array of array 
# arr = [[0,1,2],[4,5,6]];

#Check travversel HW 
#0 is even
# arr=[[1,3,4],[1,2,4],[6,2,3],[2],[14,15,16,17,2]];
# kkp
# for i in range(len(arr)):
#    for j in range(len(arr[i])):
#       if(j%2==0):
#          arr[i][j]=arr[i][j]*10;

# print(arr);



#mn = min(a);

# print(max(2,5));

# a= [-1,-0,20,90,12];
# mn = float('inf');
# mx = float('-inf');

# for i in a:
#     mn = min(mn,i);
#     mx=max(mx,i);

# print(f"THE max is {mx} and the min is {mn}");

# #DICT - what are type of data trype in keys - vvi

# students = {
#     1: {
#         "name": "Ratnesh",
#         "Reg No": "1221",
#         "Subjects": {
#             "001": "CSE101",
#             "002": "CSE32"
#         }
#     }
# }


# print(students[1]["Subjects"]["001"]);

# arr = [1,2,3,4,5,5,6,7,7,8,8];
# count =0;
# d={};
# for i in len(arr):
#     if i in 

                                                               
# arr = [1,2,3,4,5,5,6,6,7,7,7,8,8,8,9,9,9];

# freq = {}

# for x in arr:
#     if x in freq: 
#         freq[x] += 1
#     else:
#         freq[x] = 1

# oc = max(d.values());
# for i in d: 
#     if
# # print(freq) //[romt the max frequentcy elemtns with 8:3, 9:3]

# Defualt dictionary //used in industyr
# import defaultdict; // use this to solve the freq question keys valid for dictinoary

# invert a dictionary

# d = {'a':1, 'b':2,'c':3,'d':1,'e':2};
# # inverteed_d={1:['a','d'],2:['b','e'],3:['c']}; //output


# d = {'a':1, 'b':2, 'c':3, 'd':1, 'e':2}

# inverted_d = {}

# for k, v in d.items():
#     if v not in inverted_d:
#         inverted_d[v] = [];
#     inverted_d[v].append(k);



# for k, v in d.items():
#     if v in inverted_d:
#         inverted_d[v].append(k);
#     else:
#         inverted_id[v]=[k];
    
# for i,j in inverted_d():
#     new[j].append(i)';'
    
# print(new);
    

# print(inverted_d
#DEFAULT DICT
from collections import defaultdict
new2 = defaultdict(int);
new2[9];
new2[10];
print(new2);#{9:0,10:0};//value will be intiated with 0 //jo bhi dict me vallue denge wo key as a use hoga


