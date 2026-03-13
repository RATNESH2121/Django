import time

class RequestTimeMiddleware:
    def __init__(self, get_response):  # get_response is wrapper
        self.get_response = get_response
        print('RequestTimeMiddleware constructor called')

    def __call__(self, request):
        start_time = time.time()
        print('before mw1')

        response = self.get_response(request)

        print('after mw1')
        end_time = time.time()
        print(f"Request took {end_time - start_time} seconds")

        return response



# class RequestTimeMiddleware2:
#     def __init__(self,get_response):#get response is wrapper 
#         self.get_response=get_response
#         print('RequestTimeMiddleware constructur called')

#     def __call__(self,request):
#         start_time = time.time()
#         print('before mw2')
#         response = self.get_response(request)

#         print('after mw2')
#         end_time=time.time()
#         print(f"Request took {end_time - start_time} seconds")
#         return response
