#Decorators )IMPORANT- A function tha tmodified teh begavour of another function wthout changini the souce code. 

# *args - take multiple values 
# # **kwargs - take multiple key value pairs 
# def f1(*args):
#     print(args); '''tuple return'''

# f1(1,2,3,4,5);

# def f2(**kwargs):
#     print(kwargs);  ''' return dictinoart'''
# #we can take any name inplasce of args adn kwargs;
# f2(name="Ratnesh",roll= 21);

# decorator templeat--
# #def decorator(fun):
#     def wrapper();
#     #Before
#     func();
# #after
#     return wrapper
#structure need to remeber
##wxwduring line - 24 30 25 26 27 28 29 30 ; 
# result will be return ing ito wraper and wrapper to to actula decorate things

# decorateor - > authnetication -> API call

# def decorator_1(func):
#     def wrapper(*args,**kwargs):
#         print('before',*args,**kwargs);  #function call before any lofic can be here 
#         result = func(*args,**kwargs);
#         print('After',*args,**kwargs);
#         return result;
#     return wrapper;

# @decorator_1
# def add(a,b):
#     return a+b;

# print(add(2,3));

# print(mul(2,3))
#         ↓
#     wrapper(2,3)
#         ↓
#    original mul(2,3)
#         ↓
#       sleep(5)
#         ↓
#       return 6
#         ↓
#     wrapper prints time
#         ↓
#       return 6
#         ↓
# #      print(6)

# import time;
# def decorator_2(func):
#     def wrapper(*args,**kwargs):
#         b = time.time();
#         print("before",b);
#         result = func(*args,**kwargs); #it will call orginal funciton
#         a = time.time();
#         print("After",a);
#         print(a-b);
#         return result;
#     return wrapper

# @decorator_2
# def mul(a,b):
#     time.sleep(0.000002)
#     return a*b

# print(mul(2,3));

# def decor1(func):
#     def wrapper():
#         print("decor 1");
#         func();
#     return wrapper;

# def decor2(func):
#     def wrapper():
#         print("decor 2");
#         func();
#     return wrapper;

# @decor1
# @decor2
# def show():
#     print("hello")

# show();

#it will go to decor1 . wraper return decor2(show) then -work like it  decor1(decor2(show));//
#work as top to bottom

# Decoration happens bottom → top

# Execution happens outer → inner

# https://chatgpt.com/c/69784567-f240-839e-ad60-a659fb09b7e9
# def decor_a(func):
#     def wrapper():
#         print("Start A")
#         func()  #performnig b wrapper
#         print("End A");
#     return wrapper

# def decor_b(func):
#     def wrapper():
#         print("start B")
#         func()
#         print("End b")
#     return wrapper

# @decor_a
# @decor_b 
# def show():
#     print("Hello")

# show();

#Generator - A specila type of function that returns values one at a time u9sing yield instead of return. 
#yield remebrs the last step 
# def my_generate():
    
#     yield 1
#     yield 2
#     yield 3

# a = my_generate()

# print(next(a))
# print(next(a))
# print(next(a))
# # print(next(a)) it is gernatin gfvalue thats why we get the error its not storing anything its only loading theyiels
# #used to get the output from large data so once no need to upload full datat to single fil e. 

# b= my_generate()
# print(next(b))

# #
# def numvers():
#     return [1,2,3,4]; #store teh data at this file 

# # def number usign range --its generating th enumber from i to n not loaded to fioel or made storage of thsi 

# def numbers():
#     for i in range(1,6):
#         yield i

# print(numvers())
# for i in numbers:
#     print(i)


# def gen(): #[1,2,3]
#     print("start")
#     yield [1,2]
#     print("mid")
#     yield (2,5)
#     print("end")
#     yield "ok"

# g = gen()
# print(next(g))
# print(next(g))
# print(next(g))
#this is called lazy loading - when needed it will load only . 
# exact asnwer needed , certifcation ask

# def file_reader(file_name):
#     with open(file_name,"r") as file: # r mean read mode
#         for line in file:
#             yield line.strip()
# a = file_reader('data.txt')
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))

arr= [3,4,5,6,7,-4,-3,-2]

# tg=0
# res=[]
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         for k in range(j+1,len(arr)):
#             if(arr[i]+arr[j]+arr[k]==0):
#                 res.append([arr[i],arr[j],arr[k]])

# print(res)

result =[]
for i in range(len(arr)):
    



