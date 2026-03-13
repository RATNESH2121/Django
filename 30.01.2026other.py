

#abstract method 
#abstract class 
from abc import ABC , abstractmethod
class Shape(ABC):



    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self,width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width*self.height
    def perimeter(self):
        return 2*(self.height+self.width)

class DataBase(ABC):
    @abstractmethod
    def connect(self):
        pass
    @abstractmethod
    def disconnect(self):
        pass
    @abstractmethod
    def execute_query(self,query):
        pass
    @abstractmethod
    def fetch_data(self):
        pass
class MySQLdataBase(DataBase):
    
    def __init__(self,host,port):
        self.host = host
        self.port = port
        self.connected = False

    def connect(self):
        self.connected = True
        return f'Connected to mysql at {self.host}: {self.port}'
    def disconnect(self):
        self.connected = False
        return f'Disconnected from mysql'
    def execute_query(self, query):
        if not self.connected:
            return f'Error: Not Connected'
        return f'{query} is executing'
    def fetch_data(self):
        if not self.connected:
            return f'Error: Not Connected'
        return ["Data from row1", "Data from row2"]

class MongoDataBase(DataBase):
    
    def __init__(self,host,port):
        self.host = host
        self.port = port
        self.connected = False

    def connect(self):
        self.connected = True
        return f'Connected to mongoDB at {self.host}: {self.port}'
    def disconnect(self):
        self.connected = False
        return f'Disconnected from mongoDB'
    def execute_query(self, query):
        if not self.connected:
            return f'Error: Not Connected'
        return f'{query} is executing'
    def fetch_data(self):
        if not self.connected:
            return f'Error: Not Connected'
        return ["Data from row1", "Data from row2"]
    


from pathlib import Path
class FileHandler(ABC):
    @abstractmethod
    def read(self,file_name):
        pass
    @abstractmethod
    def write(self,file_name,data):
        pass
    @abstractmethod
    def get_format(self,file_name):
        pass

class TextFileHandler(FileHandler):
    def read(self,filename):
        f = open(filename)
        return f.read()
    def write(self,filename,data):
        with open(filename, "w") as f:
            f.write(data)
        with open(filename) as f:
            return(f.read())
    def get_format(self, filename):
        return "Text File"
    
class JSON_FileHandler(FileHandler):
    def read(self,filename):
        f = open(filename)
        return f.read()
    def write(self,filename,data):
        with open(filename, "w") as f:
            f.write(data)
        with open(filename) as f:
            return(f.read())
    def get_format(self, filename):
        return "JSON File"
    
class XML_FileHandler(FileHandler):
    def read(self,filename):
        f = open(filename)
        return f.read()
    def write(self,filename,data):
        with open(filename, "w") as f:
            f.write(data)
        with open(filename) as f:
            return(f.read())
    def get_format(self, filename):
        return "XML File"




'''JSON'''
import json
 

# json_string = '{"name":"Krish" , "age":"21"}'

# dict1 = json.loads(json_string)

# # loads = json "string" to dict
# # dumps = dict to json "string"

# json_file = 'first.json'

# with open(json_file, 'r') as j:
#     data = json.load(j)

# print(data)

# load for file and loads for string or text
# dump for file and dumps for string or text
with open('/Users/krish/Downloads/input.json', 'r') as f:
    data = json.load(f)

output = {}
output["student id"] = data['student']['id']
output["fullname"] = data["student"]["name"]["first"]+data["student"]["name"]["last"]
output["email"] = data['student']['contact']['email']
output["city"] = data['student']['contact']['city']
total_courses = len(data['courses'])
output["total_courses"] = total_courses
sum1 = 0
no = 0
for x in data['courses']:
    sum1 = sum1+x['marks']
    no = no+1
average = sum1/no
output["average_marks"] = average
courses = [x['course_name'] for x in data['courses']]
output["course_names"] = courses

with open("output1.json", "w") as f:
    json.dump(output,f,indent = 4)

students = [
    {"id": 1, "name": "Amit",   "marks": 85, "city": "Delhi"},
    {"id": 2, "name": "Neha",   "marks": 72, "city": "Mumbai"},
    {"id": 3, "name": "Rahul",  "marks": 90, "city": "Bengaluru"},
    {"id": 4, "name": "Pooja",  "marks": 65, "city": "Chennai"},
    {"id": 5, "name": "Rohan",  "marks": 78, "city": "Pune"},
    {"id": 6, "name": "Simran", "marks": 88, "city": "Delhi"},
    {"id": 7, "name": "Karan",  "marks": 55, "city": "Jaipur"},
    {"id": 8, "name": "Anita",  "marks": 95, "city": "Bengaluru"},
    {"id": 9, "name": "Vikas",  "marks": 60, "city": "Chandigarh"},
    {"id": 10,"name": "Meena",  "marks": 82, "city": "Indore"}
]
# for x in students:
    # print(x['name'])
# for x in students:
#     if x['marks'] >= 80:
#         print(x['name'])
sum1 = 0
no = 0
for x in students:
    sum1 = sum1 + x["marks"]
    no = no+1
average = sum1/no

for x in students:
    x['marks'] = x['marks']+5
    
    if x['marks']>100:
        x['marks'] == 100
print(students)

#valid parentghises
#merge sorted areary
#Flattent eh array qiestion 