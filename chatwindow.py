
class chatwindow:
    def __init__(self):
        self.chats=[]
        self.position=-1

    
    def type_message(self,message):
        self.chats.append(message)
        self.position=self.position+1

    def undo_message(self):
        self.position -=1

    def redo_message(self):
        self.position +=1

    def chat(self):
        for i in range(self.position):
            print(self.chat[i])
        
chat = chatwindow()
chat.type_message("Hello")
chat.type_message("How are you!")
chat.type_message("Goodbye")

chat.chat()

