# f = open("demo.txt","r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

# f = open("demo.txt","a")
# f.write("\nThen i am about to do some crazy stuff")
# f.close()

# f = open("sample.txt","w")
# f.close()

# f = open("demo.txt","r+")
# f.write("soltitude")
# f.close()

# with open ("demo.txt","r") as f:
#     data = f.read()
#     print(data)

# with open("demo.txt","w") as f:
#     f.write("new data")

# import os
# os.remove("sample.txt")



# with open("pratice.txt","w") as f:
#     f.write("hi everyone\nwe are learning file I/O\n")
#     f.write("using Java.\nI like programing in Java.")

# with open("pratice.txt","r") as f:
    # data = f.read()

#     new_data = data.replace("Java","Python")
#     print(new_data)

#     with open("pratice.txt","w") as f:
#            f.write(new_data)  

# word = "learning"
# with open("pratice.txt","r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print("Found")
#     else:
#         print("not found")

# def check_for_line():
#     word = "learning"
#     data = True
#     line_no = 1
#     with open("pratice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no +=1
#     return -1
# check_for_line()


        